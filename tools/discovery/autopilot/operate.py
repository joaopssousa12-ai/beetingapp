"""Mic Drop operator (Ronda 7) — one integrated, resumable flow over the catalog. Stages (per item, recorded in ops_jobs):
  discover  official channels -> candidates (yt clips; aspect known before import)            [code: YouTube API]
  queue     acquisition plan per candidate -> mcp_queue.json for the Claude session             [code]
  ingest    downloaded file -> REAL quality -> FICHEIRO OBTIDO / technical state               [code, after MCP import]
  analyse   word transcript + laughter/applause curve -> best moment window + pre-score         [code: Whisper/AST local]
  verdict   operator's editorial verdict on the Playbook grid (APROVADO/RESERVA/REJEITADO)      [Claude operator]
  plan      batch of up to 6 from READY candidates (planner rules)                              [code]
  produce   approved scripts (render/brand/cover/addcover) + QC                                 [code]
Failures are isolated per item: retried (max 3), logged, never lose the candidate; a failing source never stops the others."""
import sys, os, json, argparse, traceback, subprocess, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import engine_db as E
ROOT = os.environ.get('MD_ROOT', '/tmp/claude-0/-home-user-beetingapp/70e893ff-3144-5897-a3c6-07e8b23226b1/scratchpad')
WORK = os.path.join(ROOT, 'engine'); os.makedirs(WORK, exist_ok=True)
MAX_ATTEMPTS = 3
FAIL = set(os.environ.get('MD_INJECT_FAIL', '').split(',')) - {''}     # test hook: stage names to fail on purpose

def job(c, jobname, item, stage, fn):
    r = c.execute("SELECT status, attempts FROM ops_jobs WHERE job=? AND item=? AND stage=?", (jobname, item, stage)).fetchone()
    if r and r['status'] == 'done': return 'skip'
    if r and r['attempts'] >= MAX_ATTEMPTS: return 'gave-up'
    try:
        if stage in FAIL: raise RuntimeError(f'falha injetada ({stage})')
        out = fn()
        c.execute("INSERT OR REPLACE INTO ops_jobs VALUES (?,?,?,?,?,?,?)", (jobname, item, stage, 'done', (r['attempts'] if r else 0) + 1, None, E.now())); c.commit()
        return out
    except Exception as e:
        c.execute("INSERT OR REPLACE INTO ops_jobs VALUES (?,?,?,?,?,?,?)", (jobname, item, stage, 'failed', (r['attempts'] if r else 0) + 1,
                  (str(e) + ' | ' + traceback.format_exc(limit=1))[:500], E.now())); c.commit()
        return 'failed'

def cmd_discover(c, a):
    import discover as D
    hist = os.path.join(WORK, 'used_ids.txt')       # everything already in the catalog of candidates counts as seen
    open(hist, 'w').write('\n'.join(r[0] for r in c.execute("SELECT video_id FROM candidates WHERE video_id IS NOT NULL")))
    picked, log, q = D.discover(a.top, history=[os.path.join(ROOT, p) for p in ('md/growth_posted.txt', 'md/growth/usados.txt')] + [hist])
    n_new = 0
    for r in picked:
        rec = {'source_kind': 'yt_clip', 'source_ref': 'yt:' + r['video'], 'video_id': r['video'], 'channel': r['channel'], 'programme': r['channel'],
               'country': r['country'], 'source_category': r['series_hint'], 'pillar': r['pillar_hint'], 'title': r['title'],
               'url': 'https://www.youtube.com/watch?v=' + r['video'], 'orig_duration': r['dur'], 'seg_start': 0.0, 'seg_end': float(r['dur']),
               'signals': {'outlier': r['outlier'], 'views': r['views'], 'age_days': r['age_days'], 'aspect': r['aspect']},
               'acquisition_state': 'VÍDEO IDENTIFICADO', 'notes': 'vertical: provável legenda embutida' if not r['horizontal'] else None}
        cid, new = E.upsert(c, rec); n_new += new
        if not r['horizontal']: E.set_state(c, cid, editorial_state='RESERVA')
    print(f'descoberta: {len(picked)} candidatos ({n_new} novos), quota {q}'); [print(' ', *l) for l in log if 'ERR' in str(l) or 'not found' in str(l)]
    if not a.no_catalog:                             # Ronda 8: the RSS/podcast catalog is part of every discovery run
        import catalog_bridge as B
        short, st = B.triage(c, a.per_show); linked, ns, q = B.link(c, short, a.max_search)
        print(f"catálogo: {st['episodes_scanned']} episódios triados em {st['shows']} programas, shortlist {len(short)}, "
              f"com vídeo oficial {sum(1 for r in linked if r['video'])}, novos {B.promote(c, linked, a.promote)}, quota {q}")

def cmd_queue(c, a):
    import acquire as A
    rows = c.execute("SELECT * FROM candidates WHERE acquisition_state IN ('VÍDEO IDENTIFICADO','AQUISIÇÃO PENDENTE','FALHOU','ALTERNATIVA NECESSÁRIA') AND editorial_state NOT IN ('REJEITADO','RESERVA') ORDER BY json_extract(signals,'$.outlier') DESC LIMIT ?", (a.limit,)).fetchall()
    q = []
    for r in rows:
        acts = job(c, 'acq', r['id'], 'plan', lambda r=r: A.plan(c, r))
        if isinstance(acts, list) and acts: q.append({'cand': r['id'], 'title': r['title'], 'next': acts[0], 'alternatives': acts[1:]})
    json.dump(q, open(os.path.join(WORK, 'mcp_queue.json'), 'w'), ensure_ascii=False, indent=1)
    print(f'fila MCP: {len(q)} ações -> {WORK}/mcp_queue.json')

def cmd_ingest(c, a):
    import acquire as A
    out = job(c, 'acq', a.cand, 'ingest:' + a.route, lambda: A.ingest(c, a.cand, a.route, a.url, os.path.join(WORK, 'src')) or (_ for _ in ()).throw(RuntimeError('ingest falhou')))
    print(a.cand, 'ingest ->', out if out in ('skip', 'failed', 'gave-up') else out['verdict'] + ' ' + out['quality'])

def analyse_one(c, r):
    import numpy as np, scoring as SC
    sys.path.insert(0, os.path.join(HERE, '..', '..', '..')); from tools.discovery.mdcat import moments as MO
    f = r['local_file']; wj = f.rsplit('.', 1)[0] + '.words.json'
    if not os.path.exists(wj): subprocess.run(['python3', '-E', '-s', os.path.join(HERE, 'words.py'), f], check=True, capture_output=True)
    words = json.load(open(wj))
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True, check=True).stdout
    curve = MO.audio_curve(np.frombuffer(raw, np.int16).astype(np.float32) / 32768, hop=5.0)
    segs, cur = [], []                      # words -> sentence segments
    for s, e, t in words:
        cur.append((s, e, t))
        if t.endswith(('.', '?', '!')) or len(cur) > 18: segs.append([cur[0][0], cur[-1][1], None, ' '.join(x[2] for x in cur)]); cur = []
    if cur: segs.append([cur[0][0], cur[-1][1], None, ' '.join(x[2] for x in cur)])
    dur = r['orig_duration'] or (segs[-1][1] if segs else 0)
    whole = SC.score_window(segs, curve, 0, dur)
    ms = SC.find_moments(segs, curve, top=3, min_len=25, max_len=min(150, dur))
    best = max([dict(whole, start=0.0, end=dur)] + ms, key=lambda m: m['editorial_27'] - (0 if m['start'] == 0 else 0.5))
    c.execute("UPDATE candidates SET transcript=?, seg_start=?, seg_end=?, score_27=?, score_detail=?, signals=json_patch(coalesce(signals,'{}'),?), editorial_state='EM ANÁLISE' WHERE id=?",
              (' '.join(w[2] for w in words), best['start'], best['end'], best['editorial_27'], json.dumps(best, ensure_ascii=False),
               json.dumps(best['signals']), r['id'])); c.commit()
    return best

def cmd_analyse(c, a):
    rows = c.execute("SELECT * FROM candidates WHERE acquisition_state='FICHEIRO OBTIDO' AND editorial_state IN ('NOVO','EM ANÁLISE') AND technical_state!='REJEITADO'").fetchall()
    for r in rows:
        out = job(c, 'ana', r['id'], 'analyse', lambda r=r: analyse_one(c, r))
        print(r['id'], r['title'][:50], '->', out if isinstance(out, str) else f"pré-nota {out['editorial_27']}/27 [{out['start']}-{out['end']}] {out['flags']}")

def cmd_verdict(c, a):
    E.set_state(c, a.cand, editorial_state=a.state)
    sets = {k: v for k, v in (('score_27', a.score), ('series', a.series), ('hook', a.hook), ('payoff', a.payoff), ('person', a.person), ('pillar', a.pillar),
                              ('seg_start', a.start), ('seg_end', a.end), ('notes', a.notes), ('programme', a.programme)) if v is not None}
    if sets: c.execute(f"UPDATE candidates SET {', '.join(k + '=?' for k in sets)} WHERE id=?", list(sets.values()) + [a.cand]); c.commit()
    print(a.cand, '->', a.state, sets)

def cmd_plan(c, a):
    import planner as P
    rows = [dict(r) for r in c.execute("SELECT * FROM candidates").fetchall() if E.ready_for_production(r) and r['production_state'] == 'NÃO PRODUZIDO']
    cands = [{'id': r['id'], 'score_27': r['score_27'] or 0, 'pillar': r['pillar'], 'country': r['country'] or '', 'programme': r['programme'] or r['channel'],
              'person': r['person'], 'series': r['series'], 'duration': (r['seg_end'] or 0) - (r['seg_start'] or 0), 'red_chair': 'red chair' in (r['title'] or '').lower(),
              'source_ref': r['source_ref']} for r in rows]
    recent = [{'pillar': p, 'duration': d, 'programme': pr} for p, d, pr in c.execute("SELECT pillar, duration_s, programme FROM production").fetchall()]
    order, trace = P.plan_batch(cands, n=a.n, recent=recent)
    for t in trace: print('  ', *t)
    json.dump([o['id'] for o in order], open(os.path.join(WORK, 'batch_plan.json'), 'w'))
    print('batch:', [(o['id'], o['programme'][:25], o['pillar'], round(o['duration'])) for o in order])

def chip(person, programme, maxlen=40):
    """'PERSON × PROGRAMME' cut at a word boundary (never 'COMEDY' -> 'COME'); programme dropped if it cannot fit."""
    p, g = (person or '').upper(), (programme or '').upper()
    if not g or len(p) + 3 + len(g) <= maxlen: return p + (' × ' + g if g else '')
    words, out = g.split(), ''
    for w in words:
        if len(p) + 3 + len(out + ' ' + w) > maxlen: break
        out = (out + ' ' + w).strip()
    return p + (' × ' + out if out else '')

def cmd_produce(c, a):
    import produce as PR, registry as RG
    ids = json.load(open(os.path.join(WORK, 'batch_plan.json')))
    for i, cid in enumerate(ids, 1):
        r = c.execute("SELECT * FROM candidates WHERE id=?", (cid,)).fetchone()
        spec = {'id': f'{i:02d}_{cid}', 'src': r['local_file'], 'words': r['local_file'].rsplit('.', 1)[0] + '.words.json', 'start': r['seg_start'], 'end': r['seg_end'],
                'mode': 'letterbox' if (r['notes'] or '').find('letterbox') >= 0 else 'comedy', 'hook': r['hook'] or '', 'chip': chip(r['person'] or r['channel'], r['programme']),
                'cover': {'t': (r['seg_start'] + r['seg_end']) / 2, 'xs': 0, 'name': r['person'] or r['programme'], 'title': (r['payoff'] or 'MIC DROP|MOMENTS')},
                'out_dir': os.path.join(WORK, 'out'), 'meta': {'programme': r['programme'], 'person': r['person'], 'country': r['country'], 'pillar': r['pillar'],
                'series': r['series'], 'source_video': r['video_id'], 'source_quality': r['src_quality'], 'format': 'completo', 'score': r['score_27'], 'rights': r['rights_state']}}
        if a.cropw: spec['cropw'] = a.cropw
        out = job(c, 'prod', cid, 'produce', lambda spec=spec: PR.produce(spec))
        if isinstance(out, dict):
            RG.add(out); E.set_state(c, cid, production_state='PRODUZIDO' if out['qc']['pass'] else 'QC FALHOU')
            c.execute("UPDATE candidates SET used_before=? WHERE id=?", (out['final'], cid)); c.commit()
        print(cid, '->', out if isinstance(out, str) else ('QC OK' if out['qc']['pass'] else 'QC FALHOU ' + json.dumps(out['qc'])))

def cmd_status(c, a):
    for k in ('editorial_state', 'acquisition_state', 'technical_state', 'production_state'):
        print(k, dict(c.execute(f"SELECT {k}, count(*) FROM candidates GROUP BY 1").fetchall()))
    print('jobs', dict(c.execute("SELECT status, count(*) FROM ops_jobs GROUP BY 1").fetchall()))
    for r in c.execute("SELECT job, item, stage, attempts, last_error FROM ops_jobs WHERE status='failed'"): print('  falha:', dict(r))

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('discover'); p.add_argument('--top', type=int, default=48); p.add_argument('--no-catalog', action='store_true')
    p.add_argument('--per-show', type=int, default=12); p.add_argument('--max-search', type=int, default=10); p.add_argument('--promote', type=int, default=60)
    p = sp.add_parser('queue'); p.add_argument('--limit', type=int, default=12)
    p = sp.add_parser('ingest'); p.add_argument('cand'); p.add_argument('route'); p.add_argument('url')
    sp.add_parser('analyse')
    p = sp.add_parser('verdict'); p.add_argument('cand'); p.add_argument('state')
    for k in ('--series', '--hook', '--payoff', '--person', '--pillar', '--notes', '--programme'): p.add_argument(k)
    for k in ('--score', '--start', '--end'): p.add_argument(k, type=float)
    p = sp.add_parser('plan'); p.add_argument('--n', type=int, default=6)
    p = sp.add_parser('produce'); p.add_argument('--cropw', type=int)
    sp.add_parser('status')
    a = ap.parse_args(); c = E.conn()
    globals()['cmd_' + a.cmd](c, a)
