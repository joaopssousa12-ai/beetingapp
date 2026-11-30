"""Mic Drop Originals (Ronda 8): a small, repeatable builder for our own videos (TOP 5, RANKED, THE MIC DROP LIST,
WHO WINS?, YOU WON'T BELIEVE THIS STORY, MIC DROP REACTS). Reuses the approved pieces: render_letterbox.py for the
real moments (same captions/look), brand.py (chip + yellow bar), cover2.py (cover style A), addcover.sh.
New here: AI-voice segments (local Kokoro TTS, free, Apache-2.0 model, no account) with word-by-word captions on a
blurred still of the next moment, so every Original keeps the Mic Drop identity.

SPEC (JSON):
 {"id": "orig01", "series": "THE MIC DROP LIST", "voice": "bm_george", "speed": 1.1,
  "chip": "MIC DROP ORIGINALS", "cover": {"src_beat": 1, "t": 12.0, "name": "...", "title": "LINE1|LINE2"},
  "beats": [ {"vo": "text the voice says", "bg": {"cand": "m_...", "t": 10}, "label": "#3"},
             {"clip": "m_...", "start": 12.0, "end": 40.0, "label": "#3 · VINNIE JONES"} ],
  "caption": "...", "sources": ["https://www.youtube.com/watch?v=..."]}
Rules (Master Brief 5.3/5.5): the voice narrates and comments, never imitates a real person, never fabricates quotes;
claims are framed as what the guest SAID. The script is ours; the moments are short and are the evidence.
Usage: originals.py SPEC.json"""
import sys, os, json, re, subprocess, sqlite3
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import engine_db as E
ROOT = os.environ.get('MD_ROOT', '/tmp/claude-0/-home-user-beetingapp/70e893ff-3144-5897-a3c6-07e8b23226b1/scratchpad')
TTS_MODEL = os.path.join(ROOT, 'tts', 'kokoro.onnx'); TTS_VOICES = os.path.join(ROOT, 'tts', 'voices-v1.0.bin')
W, H, FPS = 1080, 1920, 24

def run(cmd):
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    if r.returncode: raise RuntimeError(' '.join(map(str, cmd[:3])) + ': ' + r.stderr[-500:])
    return r.stdout

def tts(text, voice, speed, out):
    import soundfile as sf
    from kokoro_onnx import Kokoro
    k = getattr(tts, '_k', None) or Kokoro(TTS_MODEL, TTS_VOICES); tts._k = k
    s, sr = k.create(text, voice=voice, speed=speed, lang='en-gb' if voice[:1] == 'b' else 'en-us')
    sf.write(out, s, sr); return len(s) / sr

def ts(x):
    x = max(0, x); return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"

def vo_segment(text, label, bg_src, bg_t, voice, speed, out):
    """AI-voice beat: blurred still (next moment) + dim + label + word-timed captions (timing ~ characters)."""
    wav = out + '.wav'; dur = tts(text, voice, speed, wav) + 0.35
    words = text.split(); tot = sum(len(w) + 1 for w in words); t, timed = 0.15, []
    for w in words:
        d = (dur - 0.4) * (len(w) + 1) / tot; timed.append((t, t + d, w.upper())); t += d
    chunks, cur = [], []
    for w in timed:
        if cur and (len(cur) >= 3 or cur[-1][2][-1:] in '.?!,:'): chunks.append(cur); cur = []
        cur.append(w)
    if cur: chunks.append(cur)
    ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Lab,Inter Display Black,120,&H000AD6FF,&H000AD6FF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,6,0,8,60,60,420,1
Style: Cap,Inter Display Black,86,&H00FFFFFF,&H0000FFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,6,0,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    if label: ass += f"Dialogue: 0,0:00:00.00,{ts(dur)},Lab,,0,0,0,,{label}\n"
    for i, c in enumerate(chunks):
        en = chunks[i + 1][0][0] if i + 1 < len(chunks) else dur
        for j, w in enumerate(c):
            we = c[j + 1][0] if j + 1 < len(c) else en
            line = ' '.join(('{\\c&H0AD6FF&}' + x[2] + '{\\c&HFFFFFF&}') if k == j else x[2] for k, x in enumerate(c))
            ass += f"Dialogue: 1,{ts(w[0])},{ts(we)},Cap,,0,0,0,,{{\\pos({W // 2},{H // 2 + 120})}}{line}\n"
    af = out + '.ass'; open(af, 'w').write(ass)
    fc = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:3,eq=brightness=-0.28,"
          f"fps={FPS},setsar=1,format=yuv420p,ass={af}[v];[1:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-17:TP=-2,apad[a]")
    run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-loop', '1', '-framerate', str(FPS), '-ss', str(bg_t), '-i', bg_src, '-i', wav,
         '-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-t', f'{dur:.2f}', '-c:v', 'libx264', '-preset', 'slow', '-crf', '17',
         '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', out])
    return dur

def still(src, t, out):
    run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(t), '-i', src, '-frames:v', '1', out]); return out

def build(spec):
    c = E.conn(); od = os.path.join(ROOT, 'engine', 'originals', spec['id']); os.makedirs(od, exist_ok=True)
    src = lambda cid: c.execute("SELECT local_file FROM candidates WHERE id=?", (cid,)).fetchone()[0]
    parts, beats = [], spec['beats']
    for i, b in enumerate(beats):
        p = os.path.join(od, f'b{i:02d}.mp4')
        if 'vo' in b:
            bg = b.get('bg') or next(({'cand': x['clip'], 't': x['start'] + 2} for x in beats[i + 1:] if 'clip' in x), None)
            img = still(src(bg['cand']), bg['t'], os.path.join(od, f'bg{i:02d}.png'))
            vo_segment(b['vo'], b.get('label', ''), img, 0, spec.get('voice', 'bm_george'), spec.get('speed', 1.1), p)
        else:
            s = src(b['clip']); wj = s.rsplit('.', 1)[0] + '.words.json'
            run(['python3', 'tools/render_letterbox.py', s, wj, str(b['start']), str(b['end']), p, b.get('label', ''), ''])
        parts.append(p)
    lst = os.path.join(od, 'list.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    joined = os.path.join(od, 'joined.mp4')
    run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c:v', 'libx264', '-preset', 'slow', '-crf', '17',
         '-r', str(FPS), '-pix_fmt', 'yuv420p', '-af', 'aresample=48000,loudnorm=I=-17:TP=-2', '-c:a', 'aac', '-b:a', '192k', joined])
    branded = os.path.join(od, 'branded.mp4'); run(['python3', 'tools/brand.py', joined, branded, spec.get('chip', 'MIC DROP ORIGINALS')])
    cv = spec['cover']; cb = beats[cv['src_beat']]
    cover = os.path.join(od, 'cover.jpg')
    run(['python3', 'tools/cover2.py', src(cb['clip']), str(cv['t']), str(cv.get('xs', 0)), cover, cv['name'], cv['title'],
         json.dumps({"name": "PermanentMarker.ttf", "tf": "Anton.ttf", "ts": 190})])
    final = os.path.join(od, spec['id'] + '.mp4'); run(['bash', 'tools/addcover.sh', branded, cover, final])
    for f in (joined, branded): os.remove(f)
    dur = float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', final]))
    rec = dict(spec, final=final, cover_file=cover, duration=round(dur, 1)); json.dump(rec, open(os.path.join(od, spec['id'] + '.json'), 'w'), indent=1)
    return rec

if __name__ == '__main__':
    r = build(json.load(open(sys.argv[1]))); print(r['final'], r['duration'], 's')
