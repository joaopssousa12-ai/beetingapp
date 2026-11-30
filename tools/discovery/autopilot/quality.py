"""REAL source quality (Ronda 7): not just the nominal resolution. Uses ffprobe + ffmpeg blurdetect/blockdetect on samples.
Verdict:
  APROVADO               height >= 1080 (or >= 720 and sharp), horizontal, low blur/blocking
  APROVADO COM RESERVAS  720p with acceptable sharpness, or 1080 with some blur
  REJEITADO              < 720p (360p is reserve only — never up-scaled and sold as quality), or heavy blur/blocking
Vertical sources are flagged (official Shorts usually carry burned-in captions/graphics)."""
import subprocess, json, re

def probe(f):
    o = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,codec_name,width,height,r_frame_rate,bit_rate,sample_rate,channels:format=duration,size,bit_rate',
                                   '-of', 'json', f], capture_output=True, text=True).stdout or '{}')
    v = next((s for s in o.get('streams', []) if s['codec_type'] == 'video'), None)
    a = next((s for s in o.get('streams', []) if s['codec_type'] == 'audio'), None)
    fmt = o.get('format', {})
    if not v: return None
    num, den = (v.get('r_frame_rate') or '0/1').split('/')
    return {'w': v['width'], 'h': v['height'], 'fps': round(int(num) / max(1, int(den)), 2), 'vcodec': v.get('codec_name'),
            'duration': float(fmt.get('duration', 0)), 'size_mb': round(int(fmt.get('size', 0)) / 1e6, 1),
            'bitrate_kbps': round(int(fmt.get('bit_rate', 0)) / 1000), 'audio': bool(a),
            'audio_desc': f"{a.get('codec_name')} {a.get('sample_rate')}Hz {a.get('channels')}ch" if a else None}

def _filter_avg(f, flt, key, start, dur=12):
    r = subprocess.run(['ffmpeg', '-nostdin', '-ss', str(start), '-t', str(dur), '-i', f, '-vf', f'{flt},metadata=print', '-an', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    vals = [float(x) for x in re.findall(rf'{key}=([\d.]+)', r)]
    return round(sum(vals) / len(vals), 3) if vals else None

def assess(f, start=None, dur=12):
    p = probe(f)
    if not p: return {'verdict': 'REJEITADO', 'reason': 'sem vídeo legível'}
    s = start if start is not None else max(0, p['duration'] * 0.4)
    blur = _filter_avg(f, 'blurdetect', 'lavfi.blur', s, dur)          # higher = blurrier (0..~10)
    block = _filter_avg(f, 'blockdetect', 'lavfi.block', s, dur)       # higher = more blocking
    vertical = p['h'] > p['w']
    short_side = min(p['w'], p['h']) if vertical else min(p['h'], int(p['w'] * 9 / 16))   # effective 16:9-equivalent height
    reasons = []
    if short_side >= 1080: verdict = 'APROVADO'
    elif short_side >= 720: verdict = 'APROVADO COM RESERVAS'; reasons.append('720p')
    else: verdict = 'REJEITADO'; reasons.append(f'{short_side}p efetivos: só reserva (nunca ampliar e apresentar como qualidade)')
    if blur is not None and blur > 6.5:
        reasons.append(f'desfocado (blur {blur})')
        verdict = 'APROVADO COM RESERVAS' if verdict == 'APROVADO' else 'REJEITADO' if blur > 7.2 else verdict
    if block is not None and block > 8: reasons.append(f'blocos de compressão ({block})'); verdict = 'APROVADO COM RESERVAS' if verdict == 'APROVADO' else verdict
    if vertical: reasons.append('fonte vertical (verificar legendas/grafismos embutidos)')
    if not p['audio']: verdict = 'REJEITADO'; reasons.append('sem áudio')
    return dict(p, blur=blur, block=block, vertical=vertical, verdict=verdict, reason='; '.join(reasons) or 'ok',
                quality=f"{p['w']}x{p['h']} {p['bitrate_kbps']}kbps blur={blur} block={block}")
