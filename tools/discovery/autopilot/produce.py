"""Production wrapper (Ronda 6). Reuses the approved Mic Drop scripts unchanged (scratchpad/tools: render_comedy.py,
render_letterbox.py, brand.py, cover2.py, addcover.sh) and adds what was missing: subtitle cleaning (name fixes, drop
LAUGHTER/APPLAUSE tags and uncertain words), automatic QC and a production record.
Usage: produce.py SPEC.json   — SPEC = {id, src, words, start, end, mode: comedy|letterbox, cropw?, hook, chip, part?,
        cover: {t, xs, name, title, style?}, fix: {wrong: right}, drop: [[a,b],...], out_dir, meta: {...}}"""
import sys, os, json, re, subprocess
TOOLS_ROOT = os.environ.get('MD_ROOT', '/tmp/claude-0/-home-user-beetingapp/70e893ff-3144-5897-a3c6-07e8b23226b1/scratchpad')
TAGS = re.compile(r'^\W*(laughter|applause|cheering|music|laughs?|inaudible)\W*$', re.I)
DEFAULT_STYLE = {"name": "PermanentMarker.ttf", "tf": "Anton.ttf", "ts": 190}

def run(cmd, **kw):
    r = subprocess.run(cmd, cwd=TOOLS_ROOT, capture_output=True, text=True, **kw)
    if r.returncode: raise RuntimeError(' '.join(map(str, cmd[:3])) + ' failed: ' + r.stderr[-600:])
    return r.stdout

def clean_words(words, fix, drop, a, b):
    out = []
    for s, e, t in words:
        if s < a - 0.05 or s >= b - 0.05 or TAGS.match(t): continue
        if any(x <= s <= y for x, y in drop): continue
        k = re.sub(r"[^\w']", '', t).lower()
        if k in fix: t = re.sub(re.escape(re.sub(r"[^\w']", '', t)), fix[k], t)
        out.append([s, e, t])
    return out

def probe(f):
    o = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,width,height,r_frame_rate:format=duration',
                                   '-of', 'json', f], capture_output=True, text=True).stdout)
    v = next(s for s in o['streams'] if s['codec_type'] == 'video')
    return {'w': v['width'], 'h': v['height'], 'fps': v['r_frame_rate'], 'dur': float(o['format']['duration']),
            'audio': any(s['codec_type'] == 'audio' for s in o['streams'])}

def loudness(f):
    r = subprocess.run(['ffmpeg', '-nostdin', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = re.findall(r'I:\s+(-?[\d.]+) LUFS', r); return float(m[-1]) if m else None

def extra_qc(final, words, a, b, meta, max_gap=8.0):
    """Ronda 7 QC additions: caption coverage (catches an incomplete transcript), black frames, long silences and the
    REAL source resolution recorded at ingest (never an upscale presented as quality)."""
    gaps, prev = [], a
    for s, e, t in words + [[b, b, '']]:
        if s - prev > max_gap: gaps.append([round(prev - a, 1), round(s - a, 1)])
        prev = max(prev, e)
    r = subprocess.run(['ffmpeg', '-nostdin', '-ss', '0.2', '-i', final, '-vf', 'blackdetect=d=0.4:pix_th=0.06', '-af', 'silencedetect=n=-45dB:d=4',
                        '-f', 'null', '-'], capture_output=True, text=True).stderr
    blacks = re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', r); sil = re.findall(r'silence_start: ([\d.]+)', r)
    m = re.search(r'(\d+)x(\d+)', meta.get('source_quality') or ''); w, h = (int(m[1]), int(m[2])) if m else (0, 0)
    eff = min(h, w * 9 / 16) if w >= h else w
    return {'caption_gaps': gaps, 'captions_ok': not gaps, 'black_segments': blacks, 'black_ok': not blacks, 'long_silences': sil,
            'src_effective_h': round(eff) if m else None, 'src_ok': (eff >= 720) if m else True}

def produce(spec):
    od = spec['out_dir']; os.makedirs(od, exist_ok=True); i = spec['id']
    a, b = float(spec['start']), float(spec['end'])
    words = clean_words(json.load(open(spec['words'])), {k.lower(): v for k, v in spec.get('fix', {}).items()}, spec.get('drop', []), a, b)
    wj = os.path.join(od, i + '.clean.words.json'); json.dump(words, open(wj, 'w'))
    base = os.path.join(od, i + '_base.mp4'); branded = os.path.join(od, i + '_brand.mp4'); final = os.path.join(od, i + '.mp4')
    cover = os.path.join(od, i + '_cover.jpg')
    if spec.get('mode', 'comedy') == 'letterbox':
        run(['python3', 'tools/render_letterbox.py', spec['src'], wj, str(a), str(b), base, spec['hook'], ''])
    else:
        run(['python3', 'tools/render_comedy.py', spec['src'], wj, str(a), str(b), base, spec['hook']] + ([str(spec['cropw'])] if spec.get('cropw') else []))
    run(['python3', 'tools/brand.py', base, branded, spec['chip']] + ([spec['part']] if spec.get('part') else []))
    c = spec['cover']
    run(['python3', 'tools/cover2.py', spec['src'], str(c['t']), str(c.get('xs', 0)), cover, c['name'], c['title'], json.dumps(c.get('style', DEFAULT_STYLE))])
    run(['bash', 'tools/addcover.sh', branded, cover, final])
    lu0 = loudness(final)
    if lu0 is not None and not -19.5 <= lu0 <= -16.5:      # letterbox renders have no loudnorm: fix audio only, video copied
        tmp = final + '.ln.mp4'
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', final, '-c:v', 'copy', '-af', 'loudnorm=I=-18:TP=-2:LRA=9,aresample=48000',
                        '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', tmp], check=True); os.replace(tmp, final)
    # ---- QC ----
    p = probe(final); lu = loudness(final)
    sheet = os.path.join(od, i + '_sheet.jpg')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', final, '-vf', f"fps={min(1, 12 / max(p['dur'], 1)):.3f},scale=270:-1,tile=6x2", '-frames:v', '1', sheet])
    qc = {'res_ok': (p['w'], p['h']) == (1080, 1920), 'dur_expected': round(b - a + 0.1, 1), 'dur': round(p['dur'], 1),
          'dur_ok': abs(p['dur'] - (b - a + 0.1)) < 0.6, 'audio': p['audio'], 'lufs': lu, 'lufs_ok': lu is not None and -21 <= lu <= -15,
          'n_caption_words': len(words), 'first_words': ' '.join(w[2] for w in words[:10]), 'last_words': ' '.join(w[2] for w in words[-12:])}
    qc.update(extra_qc(final, words, a, b, spec.get('meta', {})))
    qc['pass'] = all(qc[k] for k in ('res_ok', 'dur_ok', 'audio', 'lufs_ok', 'captions_ok', 'black_ok', 'src_ok')) and qc['n_caption_words'] > 0
    for f in (base, branded): os.remove(f)          # intermediates only (never sources)
    rec = dict(spec, final=final, cover_file=cover, sheet=sheet, qc=qc)
    json.dump(rec, open(os.path.join(od, i + '.json'), 'w'), ensure_ascii=False, indent=1)
    return rec

if __name__ == '__main__':
    r = produce(json.load(open(sys.argv[1])))
    print(json.dumps(r['qc'], ensure_ascii=False)); print('final', r['final'])
