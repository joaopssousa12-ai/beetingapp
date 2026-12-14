"""Design tests R29, round 2 (user gave full freedom, 14-12). Does not touch the pipeline.
usage: design2.py CID D|E OUT.mp4 CX NAME SHOW [CHAPTERS_JSON]
D = Dinamico: punch-in zoom cuts at speech pauses + captions that build word by word (karaoke build).
E = Capitulos: story chapter titles that change at each beat + clean two-line captions.
"""
import sys, json, subprocess, re
P = '/home/user/beetingapp/tools/pipeline'
HERE = P + '/prod'
cid, kind, out, cx, name, show = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), sys.argv[5], sys.argv[6]
chapters = json.loads(sys.argv[7]) if len(sys.argv) > 7 else []
c = json.load(open(HERE + '/clips.json'))[cid]
seg0 = c['segs'][0][0]
cut = f'{HERE}/work/{cid}_cut.mkv'
final = f'{HERE}/final/{c["file"]}'
cover = f'{HERE}/work/img/{cid}_cover.jpg'
W, H, FPS = 1080, 1920, 30
YEL = '&H0AD6FF&'
total = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', cut],
                             capture_output=True, text=True).stdout)
words = []
for ln in open(f'{HERE}/caps/{cid}.tsv'):
    a, b, t = ln.rstrip('\n').split('\t')
    a, b = float(a) - seg0, float(b) - seg0
    if 0 <= a <= total:
        words.append([a, min(b, a + 2), t])


def ts(x):
    x = max(0, x); return f'{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}'


def chunks(maxw, maxgap):
    out, cur = [], []
    for w in words:
        if cur and (len(cur) >= maxw or w[0] - cur[-1][1] > maxgap or cur[-1][2][-1:] in '.?!,'):
            out.append(cur); cur = []
        cur.append(w)
    if cur: out.append(cur)
    return out


def sentence(t, first):
    t = re.sub(r"^i(\b|')", lambda m: 'I' + m.group(1), t)
    return t[:1].upper() + t[1:] if first else t


head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
"""
ev = "\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
sw, sh = 1920, 1080
BH = 1440; by = (H - BH) // 2

if kind == 'D':
    head += ("Style: K,Montserrat,84,&H00FFFFFF,&H00FFFFFF,&H00000000,&HA0000000,-1,0,0,0,100,100,0,0,1,6,0,5,70,70,0,1\n"
             "Style: Nm,Montserrat,40,&H00111111,&H00111111,&H000AD6FF,&H00000000,-1,0,0,0,100,100,1,0,3,14,0,8,0,0,0,1\n")
    ass = head + ev
    ass += f"Dialogue: 2,0:00:00.00,9:00:00.00,Nm,,0,0,0,,{{\\pos({W // 2},{by - 110})}}{name.upper()} · {show.upper()}\n"
    CH = chunks(4, 0.45)
    for ci, ch in enumerate(CH):
        en = ch[-1][1] + 0.2 if ci == len(CH) - 1 else min(ch[-1][1] + 0.2, CH[ci + 1][0][0])
        for j, w in enumerate(ch):
            ws = w[0]; we = ch[j + 1][0] if j + 1 < len(ch) else en
            if we <= ws: continue
            # words already said in white, current word yellow + pop, future words hidden (builds the line)
            parts = []
            for k, x in enumerate(ch[:j + 1]):
                t = x[2].upper()
                parts.append('{\\c' + YEL + '\\fscx112\\fscy112\\t(0,120,\\fscx100\\fscy100)}' + t + '{\\c&HFFFFFF&}' if k == j else t)
            ass += f"Dialogue: 1,{ts(ws)},{ts(we)},K,,0,0,0,,{{\\pos({W // 2},{by + int(BH * 0.74)})}}{' '.join(parts)}\n"
    # punch-in zoom: toggle 1.00 <-> 1.12 at speech pauses roughly every 4-7 s
    cuts, last = [0.0], 0.0
    for a, b in zip(words, words[1:]):
        if b[0] - a[1] > 0.25 and b[0] - last > 4.0:
            cuts.append(b[0]); last = b[0]
    cuts.append(total + 1)
    zexpr = '+'.join(f'between(t,{cuts[i]:.2f},{cuts[i + 1]:.2f})' for i in range(1, len(cuts) - 1, 2)) or '0'
    cw = int(sh * W / BH) // 2 * 2
    x0 = max(0, min(sw - cw, int(cx * sw - cw / 2)))
    vf = (f"[0:v]split[a][b];[a]scale=-2:{H},crop={W}:{H},boxblur=30:3,eq=brightness=-0.25[bg];"
          f"[b]crop={cw}:{sh}:{x0}:0,scale={W}:{BH}:flags=lanczos,"
          f"scale=w='{W}*(1+0.12*({zexpr}))':h='{BH}*(1+0.12*({zexpr}))':eval=frame:flags=lanczos,"
          f"crop={W}:{BH}:'(iw-{W})/2':'(ih-{BH})*0.35',unsharp=5:5:0.5:5:5:0[fg];"
          f"[bg][fg]overlay=0:{by}[v0];[v0]ass=ASS:fontsdir={P}/brand/fonts[v1];"
          f"color=c=0xFFD60A:s={W}x10:r={FPS}:d={total + 1:.3f}[bar];[v1][bar]overlay=x='-{W}+{W}*t/{total:.3f}':y={by + BH}:shortest=1[m]")
else:
    head += ("Style: Cap,Inter Display,58,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,3,2,8,90,90,0,1\n"
             "Style: Num,Inter Display Black,34,&H000AD6FF,&H000AD6FF,&H00000000,&H00000000,-1,0,0,0,100,100,6,0,1,0,0,7,0,0,0,1\n"
             "Style: Chap,Anton,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,0,0,7,0,0,0,1\n"
             "Style: Nm,Inter Display,30,&H00C8C8C8,&H00C8C8C8,&H00000000,&H00000000,-1,0,0,0,100,100,3,0,1,0,0,9,0,0,0,1\n")
    ass = head + ev
    ass += f"Dialogue: 2,0:00:00.00,9:00:00.00,Nm,,0,0,0,,{{\\pos({W - 60},60)}}{name.upper()} · {show.upper()}\n"
    for i, ch in enumerate(chapters):
        st = ch['t']; en = chapters[i + 1]['t'] if i + 1 < len(chapters) else total
        num = f'CHAPTER {i + 1}'
        ass += f"Dialogue: 2,{ts(st)},{ts(en)},Num,,0,0,0,,{{\\pos(60,{by - 190})\\fad(200,0)}}{num}\n"
        ass += (f"Dialogue: 2,{ts(st)},{ts(en)},Chap,,0,0,0,,{{\\pos(56,{by - 145})\\clip(0,{by - 160},{W},{by})"
                f"\\move(56,{by - 40},56,{by - 145},0,260)}}{ch['title'].upper()}\n")
    CH = chunks(6, 0.6)
    for ci, ch in enumerate(CH):
        en = ch[-1][1] + 0.2 if ci == len(CH) - 1 else min(ch[-1][1] + 0.2, CH[ci + 1][0][0])
        ch = [[x[0], x[1], sentence(x[2], k == 0)] for k, x in enumerate(ch)]
        for j, w in enumerate(ch):
            ws = w[0]; we = ch[j + 1][0] if j + 1 < len(ch) else en
            if we <= ws: continue
            line = ' '.join(('{\\c' + YEL + '}' + x[2] + '{\\c&HFFFFFF&}') if k == j else x[2] for k, x in enumerate(ch))
            ass += f"Dialogue: 1,{ts(ws)},{ts(we)},Cap,,0,0,0,,{{\\pos({W // 2},{by + BH + 40})}}{line}\n"
    cw = int(sh * W / BH) // 2 * 2
    x0 = max(0, min(sw - cw, int(cx * sw - cw / 2)))
    vf = (f"color=c=0x0A0A0A:s={W}x{H}:r={FPS}:d={total:.3f}[bg];"
          f"[0:v]crop={cw}:{sh}:{x0}:0,scale={W}:{BH}:flags=lanczos,unsharp=5:5:0.4:5:5:0[fg];"
          f"[bg][fg]overlay=0:{by - 60}[v0];[v0]ass=ASS:fontsdir={P}/brand/fonts[v1];"
          f"color=c=0xFFD60A:s={W}x6:r={FPS}:d={total + 1:.3f}[bar];[v1][bar]overlay=x='-{W}+{W}*t/{total:.3f}':y={by - 66}:shortest=1[m]")
    by = by - 60

assf = f'{HERE}/work/{cid}_{kind}.ass'
open(assf, 'w').write(ass)
vf = vf.replace('ass=ASS', f'ass={assf}')
fc = (vf + ";[m]format=yuv420p,setsar=1[main];"
      f"[2:v]scale={W}:{H},setsar=1,fps={FPS},format=yuv420p[cov];"
      f"anullsrc=r=48000:cl=stereo,atrim=duration={1 / FPS:.4f}[sil];[1:a]aformat=channel_layouts=stereo[a];"
      "[cov][sil][main][a]concat=n=2:v=1:a=1[ov][oa]")
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', cut, '-ss', f'{1 / FPS:.4f}', '-i', final,
                '-loop', '1', '-framerate', str(FPS), '-t', f'{1 / FPS:.4f}', '-i', cover,
                '-filter_complex', fc, '-map', '[ov]', '-map', '[oa]', '-t', f'{total + 1 / FPS:.3f}',
                '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', str(FPS),
                '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], check=True)
print('ok', out)
