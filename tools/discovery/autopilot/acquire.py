"""Acquisition router (Ronda 7). Chooses the best LEGITIMATE route per candidate, predicts size/resolution limits BEFORE
trying, never repeats a route that already failed, logs every attempt (acq_log) and only sets FICHEIRO OBTIDO after the
file exists locally and its REAL quality was measured (quality.assess).

Empirical model of the free vidIQ YouTube import (25 real imports, 26/11–30/11):
  source <= 8 min   -> 1080p (if the source has it)      | 8–15 min -> 720p (KAT/Jordyn 11.5 min: 720p)
  15+ min           -> 360p                               | ~0.064 MB/s at 360p -> fails above 299 MB (~78 min)
Routes, in order of preference:
  R1 official_segment  official clip of the same moment (horizontal, <= 8 min) found in the channel uploads -> vidIQ import
  R2 vidiq_source      the candidate's own video, when its duration predicts >= 720p
  R3 drive             a file already in Drive (campaign / owner-provided) -> Drive connector or vidIQ Drive import (<= 4000 MB)
  R4 rss_video         video enclosure in the podcast RSS (official distribution)
  R5 vidiq_clips_paid  vidiq_generate_clips on a time range (9 credits/min; returns re-framed VERTICAL clips) — needs credits+approval
  R6 reserve           keep the candidate (editorially intact) as RESERVA: 360p-only or nothing found
MCP tools (vidIQ, Drive) can only be called inside a Claude session: plan() writes a queue; the session executes it and
calls ingest() with the downloaded file."""
import os, re, json, subprocess, urllib.request
import engine_db as E, quality as Q

LIMIT_MB = 299; MB_PER_S_360 = 0.064

def predict_vidiq(duration_s):
    if duration_s is None: return {'res': None, 'ok': None, 'size_mb': None}
    if duration_s <= 480: res = 1080
    elif duration_s <= 900: res = 720
    else: res = 360
    size = duration_s * (0.33 if res == 1080 else 0.087 if res == 720 else MB_PER_S_360)
    return {'res': res, 'ok': size <= LIMIT_MB, 'size_mb': round(size)}

def failed_before(c, cid, route):
    return c.execute("SELECT 1 FROM acq_log WHERE cand_id=? AND route=? AND result IN ('FALHOU','RECUSADO','DEMASIADO GRANDE')", (cid, route)).fetchone() is not None

def plan(c, cand, official_clips=(), drive_files=(), rss_video_url=None):
    """official_clips: [{'video','title','dur','horizontal'}] from the same official channel (discover/uploads cache).
    drive_files: [{'id','title','size_mb'}]. Returns the ordered list of route actions (first = next to execute)."""
    cid = cand['id']; acts = []
    words = [w for w in re.findall(r"[a-z]{4,}", ((cand['person'] or '') + ' ' + (cand['title'] or '')).lower())][:6]
    for oc in official_clips:
        if oc.get('horizontal') and oc['dur'] <= 480 and sum(w in oc['title'].lower() for w in words) >= 2 and not failed_before(c, cid, 'R1:' + oc['video']):
            acts.append({'route': 'R1:' + oc['video'], 'tool': 'vidiq_video_upload', 'url': 'https://www.youtube.com/watch?v=' + oc['video'],
                         'expect': predict_vidiq(oc['dur']), 'why': 'clip oficial isolado do mesmo momento'})
    if cand['video_id']:
        p = predict_vidiq(cand['orig_duration'])
        if p['ok'] is False:
            E.log_acq(c, cand_id=cid, source=cand['channel'], url=cand['url'], route='R2', result='DEMASIADO GRANDE (previsto)',
                      duration=cand['orig_duration'], size_mb=p['size_mb'], error=f"previsto {p['size_mb']} MB > {LIMIT_MB} MB", next_action='R1/R3/R5 ou reserva')
        elif p['res'] and p['res'] >= 720 and not failed_before(c, cid, 'R2'):
            acts.append({'route': 'R2', 'tool': 'vidiq_video_upload', 'url': cand['url'], 'expect': p, 'why': 'vídeo do próprio candidato'})
        elif p['res'] == 360:
            acts.append({'route': 'R2-360', 'tool': 'vidiq_video_upload', 'url': cand['url'], 'expect': p, 'why': 'só 360p: reserva técnica, não produção'})
    for df in drive_files:
        acts.append({'route': 'R3:' + df['id'], 'tool': 'Google_Drive.download_file_content', 'url': df['id'], 'expect': {'res': 'original', 'size_mb': df.get('size_mb')}, 'why': 'ficheiro no Drive'})
    if rss_video_url: acts.append({'route': 'R4', 'tool': 'http', 'url': rss_video_url, 'expect': {'res': 'original'}, 'why': 'enclosure de vídeo RSS'})
    if cand['video_id'] and cand['orig_duration'] and cand['orig_duration'] > 900:
        mins = max(1, int(((cand['seg_end'] or 0) - (cand['seg_start'] or 0) + 59) // 60))
        acts.append({'route': 'R5', 'tool': 'vidiq_generate_clips', 'url': cand['url'], 'expect': {'res': 'vertical reenquadrado', 'credits': 9 * mins},
                     'why': 'segmento de episódio longo — PAGO em créditos, exige aprovação', 'requires_approval': True})
    rank = {'R1': 0, 'R3': 1, 'R4': 2, 'R2': 3, 'R2-360': 4, 'R5': 5}
    acts.sort(key=lambda a: rank.get(a['route'].split(':')[0], 9))
    state = 'AQUISIÇÃO PENDENTE' if any(not a.get('requires_approval') and a['route'] != 'R2-360' for a in acts) else 'ALTERNATIVA NECESSÁRIA'
    E.set_state(c, cid, acquisition_state=state)
    return acts

def ingest(c, cid, route, url_or_path, dest_dir, source=None, match=None):
    """Download (if URL) -> probe REAL quality -> log -> states. Any failure is logged and the candidate kept."""
    os.makedirs(dest_dir, exist_ok=True); dest = os.path.join(dest_dir, cid + '.mp4')
    try:
        if re.match(r'https?://', url_or_path):
            urllib.request.urlretrieve(url_or_path, dest)
        else: dest = url_or_path
        qa = Q.assess(dest)
        if qa['verdict'] == 'REJEITADO' and 'sem vídeo' in qa['reason']: raise RuntimeError(qa['reason'])
        tech = qa['verdict']
        E.log_acq(c, cand_id=cid, source=source, url=url_or_path[:200], route=route, result='OBTIDO', width=qa['w'], height=qa['h'],
                  duration=qa['duration'], size_mb=qa['size_mb'], fmt=qa['vcodec'], audio=qa['audio_desc'], quality=qa['quality'], match=match,
                  local_file=dest, next_action='produzir' if tech != 'REJEITADO' else 'reserva: procurar fonte melhor (' + qa['reason'] + ')')
        c.execute("UPDATE candidates SET local_file=?, src_width=?, src_height=?, src_quality=? WHERE id=?", (dest, qa['w'], qa['h'], qa['quality'] + ' | ' + qa['reason'], cid))
        E.set_state(c, cid, acquisition_state='FICHEIRO OBTIDO', technical_state=tech)
        return qa
    except Exception as e:
        E.log_acq(c, cand_id=cid, source=source, url=url_or_path[:200], route=route, result='FALHOU', error=str(e)[:300], next_action='próxima rota')
        E.set_state(c, cid, acquisition_state='FALHOU'); return None

def record_refusal(c, cid, route, url, error):
    """Import refused / too large reported by the tool: logged so the route is never retried."""
    E.log_acq(c, cand_id=cid, url=url, route=route, result='RECUSADO' if 'permission' in error.lower() else 'DEMASIADO GRANDE' if 'limit' in error.lower() or 'MB' in error else 'FALHOU',
              error=error[:300], next_action='próxima rota')
    E.set_state(c, cid, acquisition_state='ALTERNATIVA NECESSÁRIA')
