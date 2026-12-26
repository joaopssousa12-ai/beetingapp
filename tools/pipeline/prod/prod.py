#!/usr/bin/env python3
"""Mic Drop production pipeline (template unchanged: hook on top, word captions w/ yellow active word,
yellow chip y=1445, yellow progress bar y=1532, FOLLOW FOR PART N end card, style-A cover in first 0.1 s).

usage: prod.py ID stage   (stage: cut | frame | final | all)
config: clips.json[ID] = {src, segs:[[a,b],..], mode: crop|letterbox, hook, chip, part (0|1|2..),
        caps: caps/ID.tsv, bleep:[regex..], cover:{t, xs, name, title, z?, y0?}, overrides:[[t0,t1,xnorm],..]}
"""
import sys, os, json, re, subprocess, math
HERE = os.path.dirname(os.path.abspath(__file__))
SCR = os.path.dirname(HERE)
CFG = json.load(open(os.path.join(HERE, 'clips.json')))
W, H, FPS = 1080, 1920, 30
Y = '#FFD60A'
FONT_B = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'

def run(cmd, **kw):
    return subprocess.run(cmd, check=True, **kw)

def probe(f):
    o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                        '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip().split(',')
    return int(o[0]), int(o[1])

def dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))

def segmap(segs):
    """source time -> output time, for times inside a kept segment"""
    out, off = [], 0.0
    for sg in segs:
        a, b = sg[0], sg[1]
        out.append((a, b, off)); off += b - a
    return out, off

def to_out(t, sm):
    for a, b, off in sm:
        if a - 1e-6 <= t < b + 1e-6:
            return off + (t - a)
    return None

# ---------------------------------------------------------------- cut
def stage_cut(cid, c):
    src = os.path.join(SCR, c['src']); segs = c['segs']
    out = f'{HERE}/work/{cid}_cut.mkv'
    parts, fc, inputs = [], '', []
    n = len(segs)
    for i, sg in enumerate(segs):
        a, b = sg[0], sg[1]; fo = sg[2] if len(sg) > 2 else 0.03
        d = b - a
        pre = max(0.0, a - 2.0)   # input seek a little before, then exact trim (frame/sample accurate)
        inputs += ['-ss', f'{pre:.3f}', '-t', f'{d + 3:.3f}', '-i', src]
        ra = a - pre
        af = []
        if i > 0: af.append('afade=t=in:d=0.03')
        if i < n - 1: af.append(f'afade=t=out:st={d-fo:.3f}:d={fo}')
        fc += f'[{i}:v]trim=start={ra:.4f}:duration={d:.4f},setpts=PTS-STARTPTS[v{i}];'
        fc += f'[{i}:a:0]atrim=start={ra:.4f}:duration={d:.4f},asetpts=PTS-STARTPTS,aresample=48000' + (',' + ','.join(af) if af else '') + f'[a{i}];'
        parts.append(f'[v{i}][a{i}]')
    fc += ''.join(parts) + f'concat=n={n}:v=1:a=1[cv][ca];[cv]fps={FPS},setsar=1[ov]'
    run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *inputs, '-filter_complex', fc, '-map', '[ov]', '-map', '[ca]',
         '-c:v', 'libx264', '-preset', 'medium', '-crf', '10', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', '-ar', '48000', out])
    print('cut', out, f'{dur(out):.2f}s')

# ---------------------------------------------------------------- framing (crop mode)
def stage_frame(cid, c):
    import cv2, numpy as np
    cut = f'{HERE}/work/{cid}_cut.mkv'
    sw, sh = probe(cut)
    cap = cv2.VideoCapture(cut)
    det = cv2.FaceDetectorYN.create(f'{HERE}/models/yunet.onnx', '', (960, 540), 0.6, 0.3, 50)
    sm, total = segmap(c['segs'])
    joins = set(round(off * FPS) for a, b, off in sm[1:])
    prev, i, cuts, faces = None, 0, [0], {}
    while True:
        ok, fr = cap.read()
        if not ok: break
        small = cv2.resize(fr, (960, 540))
        sm64 = cv2.resize(fr, (64, 36), interpolation=cv2.INTER_AREA)
        g = cv2.cvtColor(sm64, cv2.COLOR_BGR2HSV); gray = cv2.cvtColor(sm64, cv2.COLOR_BGR2GRAY).astype(np.float32)
        hist = cv2.calcHist([g], [0, 1], None, [16, 8], [0, 180, 0, 256]); cv2.normalize(hist, hist)
        if prev is not None:
            corr = cv2.compareHist(prev[0], hist, cv2.HISTCMP_CORREL); mad = float(np.mean(np.abs(gray - prev[1])))
            if ((corr < 0.55 or mad > 12) and i - cuts[-1] > 3) or i in joins: cuts.append(i)
        prev = (hist, gray)
        if i % 3 == 0:
            _, f = det.detect(small)
            if f is not None and len(f):
                # primary face: largest area, prefer higher in frame (performer standing / speaker in close-up)
                best = max(f, key=lambda r: r[2] * r[3] * (1.3 if r[1] < 270 else 1.0) * r[14])
                faces[i] = (float((best[0] + best[2] / 2) / 960), float(best[2] * best[3] / (960 * 540)))
        i += 1
    nfr = i; cuts.append(nfr)
    cw = int(round(c.get('cropw', 1100) * sw / 1920 / 2) * 2)
    half = cw / 2 / sw
    xs = [0.5] * nfr; shots = []
    for s, e in zip(cuts[:-1], cuts[1:]):
        pts = [(k, faces[k][0]) for k in range(s, e) if k in faces]
        if not pts:
            val = None; track = None
        else:
            vals = sorted(v for _, v in pts); val = vals[len(vals) // 2]
            track = (max(vals) - min(vals)) > 0.08 and len(pts) >= 4 and not c.get('notrack')  # notrack: enquadramento fixo por plano (12-12)
        for o in c.get('overrides', []):
            if o[0] <= s / FPS < o[1]: val = o[2]; track = False
        if val is None:
            val = shots[-1][2] if shots and c.get('hold_prev', False) else 0.5
        shots.append((s, e, val, bool(track), len(pts)))
        if track:
            ks = [k for k, _ in pts]; vs = [v for _, v in pts]
            # moving median (5) then linear interp + EMA, to follow a walking performer smoothly
            med = [sorted(vs[max(0, j - 2):j + 3])[len(vs[max(0, j - 2):j + 3]) // 2] for j in range(len(vs))]
            cur = med[0]
            for k in range(s, e):
                tgt = float(np.interp(k, ks, med))
                cur += (tgt - cur) * 0.12
                xs[k] = cur
        else:
            for k in range(s, e): xs[k] = val
    lefts = [int(round(min(max(x - half, 0), 1 - 2 * half) * sw / 2) * 2) for x in xs]
    lines, last = [], None
    for k, L in enumerate(lefts):
        if last is None or abs(L - last) >= 2 or (k in cuts and L != last):
            lines.append(f'{k / FPS:.4f} crop@fg x {L};'); last = L
    open(f'{HERE}/work/{cid}_crop.cmd', 'w').write('\n'.join(lines) + '\n')
    json.dump({'cw': cw, 'sw': sw, 'sh': sh, 'first': lefts[0],
               'shots': [[s / FPS, e / FPS, round(float(v), 3), bool(t), int(n)] for s, e, v, t, n in shots]},
              open(f'{HERE}/work/{cid}_frame.json', 'w'), indent=0)
    print('frame', cid, len(shots), 'shots', sum(1 for x in shots if x[3]), 'tracked')

# ---------------------------------------------------------------- captions
def load_caps(cid, c):
    rows = []
    for ln in open(f'{HERE}/caps/{cid}.tsv'):
        ln = ln.rstrip('\n')
        if not ln or ln.startswith('#'): continue
        a, b, t = ln.split('\t')
        rows.append([float(a), float(b), t])
    return rows

def mask(t):
    return re.sub(r'(?i)^([^aeiou]*)[aeiou]', lambda m: m.group(1) + '*', t, count=1)

def build_ass(cid, c, words_out, capY, fy, total):
    def ts(x):
        x = max(0, x); return f'{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}'
    from PIL import ImageFont
    ui = c.get('ui', {})
    capsz = ui.get('cap', 78 if c['mode'] == 'crop' else 70); hooksz = ui.get('hook', 64)
    cf = ui.get('capfont')  # opcional (teste 12-12): {'name': família, 'file': caminho relativo a tools/pipeline, 'sp': espaçamento}
    capfont = ImageFont.truetype(os.path.join(SCR, cf['file']) if cf else '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf', int(capsz * cf.get('pilk', 1)) if cf else capsz)
    def wide(ws):
        t = ' '.join(x[2] for x in ws); t = t.upper() if cf else t
        return capfont.getlength(t) + (len(t) * cf.get('sp', 0) if cf else 0) > 930
    chunks, cur = [], []
    for w in words_out:
        if cur and (len(cur) >= 3 or w[0] - cur[-1][1] > 0.6 or cur[-1][2][-1:] in '.?!' or w[3] or wide(cur + [w])):
            chunks.append(cur); cur = []
        cur.append(w)
    if cur: chunks.append(cur)
    hook = c['hook'].replace('\n', '\\N')
    if ui.get('hookfit'):  # hooks longos ficam com letra mais pequena (12-12)
        n = len(c['hook']); hooksz = max(36, min(hooksz, int(hooksz * 55 / n))) if n > 55 else hooksz
    top_style = (f'Style: Top,Inter Display Black,{hooksz},&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,5,3,2,70,70,{H - fy + 40},1'
                 if c['mode'] == 'crop' else
                 f'Style: Top,Inter Display Black,{hooksz},&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,4,0,2,70,70,{H - fy + 50},1')
    if 'hooky' in ui:  # optional: hook anchored from the top (design tests 12-12)
        top_style = f'Style: Top,Inter Display Black,{hooksz},&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,4,2,8,70,70,{ui["hooky"]},1'
    it = '-1' if ui.get('italic') else '0'
    cfn, cbold, csp = (cf['name'], cf.get('bold', '0'), cf.get('sp', 0)) if cf else ('Inter Display Black', '-1', 0)
    cap_style = ((f'Style: Cap,{cfn},{capsz},&H00FFFFFF,&H0000FFFF,&H00000000,&H96000000,{cbold},{it},0,0,100,100,{csp},0,1,{cf.get("bord", 1.2)},{cf.get("shad", 2)},8,50,50,0,1' if cf else f'Style: Cap,Inter Display Black,{capsz},&H00FFFFFF,&H0000FFFF,&H00000000,&H80000000,-1,{it},0,0,100,100,0,0,1,{max(3, round(capsz * 6 / 78))},3,8,50,50,0,1')
                 if c['mode'] == 'crop' else
                 f'Style: Cap,Inter Display Black,{capsz},&H00FFFFFF,&H0000FFFF,&H00000000,&H80000000,-1,{it},0,0,100,100,0,0,1,{max(3, round(capsz * 5 / 70))},0,8,50,50,0,1')
    ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
{top_style}
{cap_style}

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,9:00:00.00,Top,,0,0,0,,{hook}
"""
    for i, ch in enumerate(chunks):
        st = ch[0][0]; en = max(ch[-1][1], st + 0.4)
        if i + 1 < len(chunks): en = min(en + 0.3, chunks[i + 1][0][0])
        en = min(en, total)
        for j, w in enumerate(ch):
            ws = w[0]; we = ch[j + 1][0] if j + 1 < len(ch) else en
            if we <= ws: continue
            kw = set(ui.get('kw', []))  # opt-in test (12-12): selected keywords always yellow
            line = ' '.join(('{\\c&H00E5FF&}' + x[2] + '{\\c&HFFFFFF&}') if ((k == j and ui.get('hl', True)) or re.sub(r'[^a-z0-9]', '', x[2].lower()) in kw) else x[2] for k, x in enumerate(ch))
            ass += f'Dialogue: 1,{ts(ws)},{ts(we)},Cap,,0,0,0,,{{\\pos({W // 2},{capY})}}{line}\n'
    f = f'{HERE}/work/{cid}.ass'; open(f, 'w').write(ass); return f, chunks

# ---------------------------------------------------------------- final render
def stage_final(cid, c):
    from PIL import Image, ImageDraw, ImageFont
    cut = f'{HERE}/work/{cid}_cut.mkv'
    sw, sh = probe(cut); total = dur(cut)
    sm, _ = segmap(c['segs'])
    # captions -> output timeline
    pat = [re.compile(p, re.I) for p in c.get('bleep', [])]
    words, bleeps, newblock = [], [], False
    for a, b, t in load_caps(cid, c):
        if t == '//':
            newblock = True; continue
        oa, ob = to_out(a, sm), to_out(min(b, a + 3), sm)
        if oa is None:
            for sa, sb, soff in sm:
                if sa - 0.3 <= a < sa and b > sa: oa = soff; ob = to_out(min(b, sb - 0.01), sm); break
        if oa is None: continue
        if ob is None: ob = oa + 0.3
        show = t if c.get('ui', {}).get('case') == 'sentence' else t.upper()
        if any(p.search(t) for p in pat):
            bleeps.append((max(0, oa - 0.03), ob + 0.03)); show = mask(show)
        if t.startswith('~'):  # hidden (not confirmed) word: no caption
            newblock = True; continue
        words.append([oa, ob, show, newblock]); newblock = False
    if c['mode'] == 'crop':
        fr = json.load(open(f'{HERE}/work/{cid}_frame.json'))
        cw = fr['cw']; fh = int(round(W * sh / cw / 2) * 2); fy = (H - fh) // 2 + c.get('ui', {}).get('fyoff', 40)
        capY = fy + int(fh * c.get('ui', {}).get('capy', 0.80))
    else:
        fh = int(round(W * sh / sw / 2) * 2); fy = (H - fh) // 2
        capY = fy + fh + 60
    assf, chunks = build_ass(cid, c, words, capY, fy, total)
    # chip / end card / cover images
    os.makedirs(f'{HERE}/work/img', exist_ok=True)
    cs = c.get('ui', {}).get('chip', 1.0); chh = int(70 * cs)
    txt = c['chip'].upper(); f = ImageFont.truetype(FONT_B, int(34 * cs)); w = int(f.getlength(txt)) + int(64 * cs)
    chip = Image.new('RGBA', (w, chh), (0, 0, 0, 0)); d = ImageDraw.Draw(chip)
    d.rounded_rectangle((0, 0, w - 1, chh - 1), radius=chh // 2, fill=Y); d.text((w // 2, chh // 2), txt, font=f, fill='#111', anchor='mm')
    chipf = f'{HERE}/work/img/{cid}_chip.png'; chip.save(chipf)
    part = c.get('part', 0); END = 2.2 if part else 0.0
    if part:
        end = Image.new('RGBA', (W, H), (0, 0, 0, 215)); d = ImageDraw.Draw(end)
        d.text((540, 860), 'FOLLOW FOR', font=ImageFont.truetype(FONT_B, 96), fill='white', anchor='mm')
        d.text((540, 990), f'PART {part + 1}', font=ImageFont.truetype(FONT_B, 150), fill=Y, anchor='mm')
        d.text((540, 1120), '@themicdrop.tv', font=ImageFont.truetype(FONT_B, 52), fill='white', anchor='mm')
        endf = f'{HERE}/work/img/{cid}_end.png'; end.save(endf)
    cv = c['cover']; coverf = f'{HERE}/work/img/{cid}_cover.jpg'
    style = {'name': 'PermanentMarker.ttf', 'tf': 'Anton.ttf', 'ts': 190}
    for k in ('z', 'y0', 'y', 'ns', 'ts', 'zoom', 'fx', 'fy', 'ac', 'cool', 'sat', 'series', 'exact'):
        if k in cv: style[k] = cv[k]
    style['v'] = cv.get('v', 2)   # v2 = capa refinada (R13); clips antigos têm v=1 no clips.json
    run([sys.executable, '-I', f'{SCR}/tools/cover2.py', os.path.join(SCR, c['src']), str(cv['t']), str(cv['xs']), coverf,
         cv['name'], cv['title'], json.dumps(style)], cwd=SCR)
    D = total + END
    # ---- video graph
    if c['mode'] == 'crop':
        cmdf = f'{HERE}/work/{cid}_crop.cmd'
        v = (f"[0:v]split[a][b];[a]scale=-2:{H}:flags=bicubic,crop={W}:{H},boxblur=30:3,eq=brightness=-0.15[bg];"
             f"[b]sendcmd=f='{cmdf}',crop@fg=w={cw}:h={sh}:x={fr['first']}:y=0,scale={W}:{fh}:flags=lanczos,unsharp=5:5:0.6:5:5:0[fg];"
             f"[bg][fg]overlay=0:{fy},setsar=1,ass={assf}:fontsdir={SCR}/brand/fonts[m0];")
    else:
        v = f"[0:v]scale={W}:{fh}:flags=lanczos,pad={W}:{H}:0:{fy}:black,setsar=1,ass={assf}:fontsdir={SCR}/brand/fonts[m0];"
    v += (f"[m0]tpad=stop_mode=clone:stop_duration={END}[m1];" if END else "[m0]null[m1];")
    v += (f"[m1][1:v]overlay=(W-w)/2:1445[m2];[2:v]trim=duration={D:.3f}[bar];"
          f"[m2][bar]overlay=x='-1080+1080*t/{D:.3f}':y=1532:shortest=1[m3];")
    inputs = ['-i', cut, '-i', chipf, '-f', 'lavfi', '-i', f'color=c=0xFFD60A:s=1080x10:r={FPS}:d={D + 1:.3f}',
              '-loop', '1', '-framerate', str(FPS), '-t', f"{c.get('covdur', 1 / FPS):.4f}", '-i', coverf,
              '-f', 'lavfi', '-t', f'{total:.3f}', '-i', 'sine=frequency=1000:sample_rate=48000']
    if END:
        inputs += ['-i', endf]
        v += f"[m3][5:v]overlay=0:0:enable='gte(t,{total:.3f})'[m4];"
    else:
        v += "[m3]null[m4];"
    v += "[3:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p[cov];[m4]format=yuv420p[main];"
    # ---- audio graph
    gate = '+'.join(f'between(t,{a:.3f},{b:.3f})' for a, b in bleeps) or '0'
    pre = (f"[0:a]volume=volume='if({gate},0,1)':eval=frame[ma];[4:a]volume=volume='if({gate},0.5,0)':eval=frame[bp];"
           f"[ma][bp]amix=inputs=2:duration=first:normalize=0,highpass=f=60,"
           f"acompressor=threshold=-20dB:ratio=2.5:attack=10:release=150")
    # loudnorm pass 1 (measure)
    meas = subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', '-i', cut, '-f', 'lavfi', '-t', f'{total:.3f}', '-i',
                           'sine=frequency=1000:sample_rate=48000', '-filter_complex',
                           pre.replace('[4:a]', '[1:a]') + ',loudnorm=I=-18:TP=-2:LRA=11:print_format=json[o]', '-map', '[o]',
                           '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = json.loads(meas[meas.rfind('{'):meas.rfind('}') + 1])
    ln = (f"loudnorm=I=-18:TP=-2:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    a = pre + f",{ln},aresample=48000,afade=t=in:d=0.08,afade=t=out:st={total - c.get('fadeout', 0.4):.3f}:d={c.get('fadeout', 0.4)}"
    a += (f",apad=pad_dur={END}" if END else '') + "[ma2];"
    a += f"anullsrc=r=48000:cl=stereo,atrim=duration={c.get('covdur', 1 / FPS):.4f}[sil];[ma2]aformat=channel_layouts=stereo[mst];"
    fc = v + a + "[cov][sil][main][mst]concat=n=2:v=1:a=1[ov][oa]"
    out = f'{HERE}/final/{c["file"]}'
    run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *inputs, '-filter_complex', fc, '-map', '[ov]', '-map', '[oa]',
         '-c:v', 'libx264', '-preset', 'slow', '-crf', str(c.get('crf', 17)), '-maxrate', '14M', '-bufsize', '20M',
         '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
         '-movflags', '+faststart', out])
    json.dump({'bleeps': bleeps, 'loud_in': m, 'chunks': [' '.join(x[2] for x in ch) for ch in chunks], 'content_dur': total,
               'end_card': END}, open(f'{HERE}/work/{cid}_final.json', 'w'), indent=0)
    print('final', out, f'{dur(out):.2f}s', 'bleeps', len(bleeps))

if __name__ == '__main__':
    cid, stage = sys.argv[1], sys.argv[2]
    c = CFG[cid]
    os.makedirs(f'{HERE}/work', exist_ok=True); os.makedirs(f'{HERE}/final', exist_ok=True)
    stages = ['cut', 'frame', 'final'] if stage == 'all' else [stage]
    for s in stages:
        if s == 'frame' and c['mode'] != 'crop': continue
        globals()['stage_' + s](cid, c)
