"""Mic Drop Originals v2 (Ronda 9) — NO AI VOICE, NO NARRATION (definitive decision, 01-12-2026).
Originality comes from the concept, the selection and the presentation: short on-screen text, rank badges, a VS
split-screen, a final question, light sound effects and the Mic Drop identity (black / white / #FFD60A, Anton + Inter,
cover style A). The original moment is always the main element.

Reuses the approved pieces: render_letterbox.py (moments + word captions), brand.py (chip + yellow bar),
cover2.py (cover style A), addcover.sh. New here: title/VS/question cards (PIL) and synthesized SFX (ffmpeg, no assets
to license).

SPEC (JSON): {"id", "series": "WHO WINS?|TOP 5|THE MIC DROP LIST|RANKED", "chip", "cover": {"src_beat", "t", "name", "title"},
 "beats": [
   {"card": {"kicker": "TOP 5", "title": "CELEBS WHO\\nMET THE QUEEN", "sub": "...", "bg": {"cand": "m_..", "t": 10}}, "dur": 2.2, "sfx": "whoosh"},
   {"clip": "m_..", "start": 10.0, "end": 31.0, "context": "short line above the picture", "badge": "5", "name": "JACKIE CHAN", "sfx": "hit"},
   {"vs": {"a": {"cand": "m_..", "t": 5, "name": "VINNIE JONES"}, "b": {...}, "question": "WHO HAD THE WORST NIGHT?"}, "dur": 3.0, "sfx": "hit"},
   {"card": {"kicker": "YOUR CALL", "title": "A OR B?", "sub": "COMMENT BELOW 👇"}, "dur": 2.0, "sfx": "ding"} ],
 "caption", "sources", "rights"}
Usage: originals.py SPEC.json   |   originals.py --frame SPEC.json (style frames only: one PNG per card/badge, no video)"""
import sys, os, json, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import engine_db as E
ROOT = os.environ.get('MD_ROOT', '/tmp/claude-0/-home-user-beetingapp/70e893ff-3144-5897-a3c6-07e8b23226b1/scratchpad')
W, H, FPS = 1080, 1920, 24
Y, WH, BK = (255, 214, 10), (255, 255, 255), (0, 0, 0)
ANTON = os.path.join(ROOT, 'brand', 'fonts', 'Anton.ttf'); INTER = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'

def run(cmd):
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    if r.returncode: raise RuntimeError(' '.join(map(str, cmd[:3])) + ': ' + r.stderr[-500:])
    return r.stdout

def font(path, size): return ImageFont.truetype(path, size)

def fit(d, text, path, maxw, size):
    while size > 40 and max(d.textlength(l, font=font(path, size)) for l in text.split('\n')) > maxw: size -= 6
    return font(path, size)

def frame_at(src, t):
    out = os.path.join(ROOT, 'r8', '_f.png'); run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', src, '-frames:v', '1', out])
    return Image.open(out).convert('RGB')

def blurred_bg(img):
    k = H / img.height; big = img.resize((int(img.width * k), H)); x = (big.width - W) // 2
    bg = big.crop((x, 0, x + W, H)).filter(ImageFilter.GaussianBlur(36)).convert('RGBA')
    bg.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 150))); return bg

def card_png(c, src_of, out):
    """Title / question card: kicker pill (yellow), big Anton title (white, last line yellow), small sub line."""
    bg = blurred_bg(frame_at(*src_of(c['bg']))) if c.get('bg') else Image.new('RGBA', (W, H), BK + (255,))
    d = ImageDraw.Draw(bg)
    if c.get('kicker'):
        f = font(INTER, 54); tw = d.textlength(c['kicker'], font=f)
        d.rounded_rectangle((W / 2 - tw / 2 - 40, 610, W / 2 + tw / 2 + 40, 700), 45, fill=Y); d.text((W / 2, 655), c['kicker'], font=f, fill=BK, anchor='mm')
    lines = c['title'].split('\n'); ft = fit(d, c['title'], ANTON, W - 140, 170); y = 760
    for i, l in enumerate(lines):
        d.text((W / 2, y), l, font=ft, fill=Y if i == len(lines) - 1 and len(lines) > 1 else WH, anchor='ma', stroke_width=6, stroke_fill=BK)
        y += int(ft.size * 1.08)
    if c.get('sub'): d.text((W / 2, y + 40), c['sub'], font=fit(d, c['sub'], INTER, W - 160, 58), fill=WH, anchor='ma', stroke_width=3, stroke_fill=BK)
    bg.convert('RGB').save(out); return out

def vs_png(v, src_of, out):
    """WHO WINS? split: contender A on top, B below, yellow VS disc in the middle, question at the bottom."""
    im = Image.new('RGB', (W, H), BK); d = ImageDraw.Draw(im); half = 760
    for k, (side, y0) in enumerate(((v['a'], 180), (v['b'], 180 + half + 40))):
        fr = frame_at(*src_of(side)); s = max(W / fr.width, half / fr.height); fr = fr.resize((int(fr.width * s), int(fr.height * s)))
        x = (fr.width - W) // 2 + int(side.get('xs', 0) * (fr.width - W) / 2); yy = (fr.height - half) // 2
        im.paste(fr.crop((x, yy, x + W, yy + half)), (0, y0))
        f = font(INTER, 56); tw = d.textlength(side['name'], font=f); lab = ('A  ' if k == 0 else 'B  ') + side['name']; tw = d.textlength(lab, font=f)
        d.rounded_rectangle((40, y0 + half - 110, 40 + tw + 60, y0 + half - 20), 45, fill=Y); d.text((70, y0 + half - 65), lab, font=f, fill=BK, anchor='lm')
    cy = 180 + half + 20; d.ellipse((W / 2 - 95, cy - 95, W / 2 + 95, cy + 95), fill=Y, outline=BK, width=8)
    d.text((W / 2, cy), 'VS', font=font(ANTON, 120), fill=BK, anchor='mm')
    d.text((W / 2, 95), v.get('question', 'WHO WINS?'), font=fit(d, v.get('question', 'WHO WINS?'), ANTON, W - 100, 110), fill=WH, anchor='mm')
    im.save(out); return out

def badge_png(num, name, out):
    """Rank badge drawn over the letterboxed moment (top-left of the picture area) + name pill."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if num:
        d.ellipse((40, 370, 220, 550), fill=Y, outline=BK, width=8); d.text((130, 462), '#' + str(num), font=font(ANTON, 96), fill=BK, anchor='mm')
    if name:
        f = font(INTER, 50); tw = d.textlength(name, font=f); x0 = 250 if num else 40
        d.rounded_rectangle((x0, 420, x0 + tw + 60, 500), 40, fill=BK + (230,), outline=Y, width=4); d.text((x0 + 30, 460), name, font=f, fill=Y, anchor='lm')
    im.save(out); return out

SFX = {   # synthesized, short, quiet: no third-party audio to license
    'whoosh': "anoisesrc=d=0.45:c=pink:a=0.5,highpass=f=300,lowpass=f=5000,afade=t=in:d=0.2,afade=t=out:st=0.2:d=0.25,volume=0.35",
    'hit':    "sine=f=90:d=0.35,afade=t=out:st=0.05:d=0.3,volume=0.9",
    'ding':   "sine=f=1320:d=0.6,afade=t=out:st=0.05:d=0.55,volume=0.35",
}

def still_segment(png, dur, sfx, out):
    a = SFX.get(sfx); inp = ['-loop', '1', '-framerate', str(FPS), '-t', f'{dur:.2f}', '-i', png]
    inp += ['-f', 'lavfi', '-i', a] if a else []
    inp += ['-f', 'lavfi', '-t', f'{dur:.2f}', '-i', 'anullsrc=r=48000:cl=stereo']
    na = 2 if a else 1
    fc = (f"[0:v]scale={W}:{H},setsar=1,fps={FPS},format=yuv420p,fade=t=in:d=0.12[v];" +
          (f"[1:a]aresample=48000,aformat=channel_layouts=stereo[s];[s][{na}:a]amix=inputs=2:duration=longest:normalize=0[a]" if a
           else f"[{na}:a]anull[a]"))
    run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *inp, '-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-t', f'{dur:.2f}',
         '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', out])

def clip_segment(b, src, out):
    s = src(b['clip']); wj = s.rsplit('.', 1)[0] + '.words.json'; base = out + '.base.mp4'
    run(['python3', 'tools/render_letterbox.py', s, wj, str(b['start']), str(b['end']), base, b.get('context', ''), ''])
    if not (b.get('badge') or b.get('name')): os.replace(base, out); return
    bp = badge_png(b.get('badge'), b.get('name'), out + '.badge.png')
    a = SFX.get(b.get('sfx', 'hit'))
    fc = "[0:v][1:v]overlay=0:0[v]" + (f";[2:a]aresample=48000,aformat=channel_layouts=stereo[s];[0:a][s]amix=inputs=2:duration=first:normalize=0[a]" if a else '')
    run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', base, '-i', bp, *(['-f', 'lavfi', '-i', a] if a else []), '-filter_complex', fc,
         '-map', '[v]', '-map', '[a]' if a else '0:a', '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p',
         '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', out])
    os.remove(base)

def build(spec, frames_only=False):
    c = E.conn(); od = os.path.join(ROOT, 'engine', 'originals', spec['id']); os.makedirs(od, exist_ok=True)
    srcf = lambda cid: c.execute("SELECT local_file FROM candidates WHERE id=?", (cid,)).fetchone()[0]
    src_of = lambda ref: (srcf(ref['cand']), ref['t'])
    parts = []
    for i, b in enumerate(spec['beats']):
        p = os.path.join(od, f'b{i:02d}.mp4')
        if 'card' in b:
            png = card_png(b['card'], src_of, os.path.join(od, f'card{i:02d}.png'))
            if not frames_only: still_segment(png, b.get('dur', 2.0), b.get('sfx'), p)
        elif 'vs' in b:
            png = vs_png(b['vs'], src_of, os.path.join(od, f'vs{i:02d}.png'))
            if not frames_only: still_segment(png, b.get('dur', 3.0), b.get('sfx', 'hit'), p)
        else:
            if frames_only:
                fr = frame_at(srcf(b['clip']), b['start'] + 3); bg = Image.new('RGB', (W, H), BK); k = W / fr.width; fr = fr.resize((W, int(fr.height * k)))
                bg.paste(fr, (0, (H - fr.height) // 2)); bg = bg.convert('RGBA'); bg.alpha_composite(Image.open(badge_png(b.get('badge'), b.get('name'), os.path.join(od, f'badge{i:02d}.png'))))
                ImageDraw.Draw(bg).text((W / 2, (H - fr.height) // 2 - 60), b.get('context', ''), font=font(INTER, 46), fill=WH, anchor='mm')
                bg.convert('RGB').save(os.path.join(od, f'frame{i:02d}.png'))
            else: clip_segment(b, srcf, p)
        parts.append(p)
    if frames_only: return {'frames': od}
    lst = os.path.join(od, 'list.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    joined = os.path.join(od, 'joined.mp4')
    run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c:v', 'libx264', '-preset', 'slow', '-crf', '17',
         '-r', str(FPS), '-pix_fmt', 'yuv420p', '-af', 'aresample=48000,loudnorm=I=-17:TP=-2', '-c:a', 'aac', '-b:a', '192k', joined])
    branded = os.path.join(od, 'branded.mp4'); run(['python3', 'tools/brand.py', joined, branded, spec.get('chip', 'MIC DROP ORIGINALS')])
    cv = spec['cover']; cb = spec['beats'][cv['src_beat']]; cover = os.path.join(od, 'cover.jpg')
    run(['python3', 'tools/cover2.py', srcf(cb['clip']), str(cv['t']), str(cv.get('xs', 0)), cover, cv['name'], cv['title'],
         json.dumps({"name": "PermanentMarker.ttf", "tf": "Anton.ttf", "ts": 190})])
    final = os.path.join(od, spec['id'] + '.mp4'); run(['bash', 'tools/addcover.sh', branded, cover, final])
    for f in (joined, branded): os.remove(f)
    dur = float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', final]))
    rec = dict(spec, final=final, cover_file=cover, duration=round(dur, 1)); json.dump(rec, open(os.path.join(od, spec['id'] + '.json'), 'w'), indent=1)
    return rec

if __name__ == '__main__':
    fo = '--frame' in sys.argv; path = [a for a in sys.argv[1:] if not a.startswith('--')][0]
    r = build(json.load(open(path)), frames_only=fo); print(r.get('final') or r['frames'], r.get('duration', ''))
