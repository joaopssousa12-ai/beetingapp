"""Design tests (R29): build alternative layouts from prod's work files without touching the pipeline.
usage: design.py CID B|C OUT.mp4 CX(0-1 subject centre) NAME SHOW
"""
import sys, json, subprocess, re
P = '/home/user/beetingapp/tools/pipeline'
HERE = P + '/prod'
cid, kind, out, cx, name, show = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), sys.argv[5], sys.argv[6]
c = json.load(open(HERE + '/clips.json'))[cid]
seg0 = c['segs'][0][0]
cut = f'{HERE}/work/{cid}_cut.mkv'
final = f'{HERE}/final/{c["file"]}'
cover = f'{HERE}/work/img/{cid}_cover.jpg'
W, H, FPS = 1080, 1920, 30
total = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', cut], capture_output=True, text=True).stdout)
words = []
for ln in open(f'{HERE}/caps/{cid}.tsv'):
    a, b, t = ln.rstrip('\n').split('\t')
    a, b = float(a) - seg0, float(b) - seg0
    if a < 0 or a > total: continue
    words.append([a, min(b, a + 2), t])

def ts(x):
    x = max(0, x); return f'{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}'

def chunks(maxw, maxgap=0.5):
    out, cur = [], []
    for w in words:
        if cur and (len(cur) >= maxw or w[0] - cur[-1][1] > maxgap or cur[-1][2][-1:] in '.?!,'):
            out.append(cur); cur = []
        cur.append(w)
    if cur: out.append(cur)
    for i in range(len(out) - 1):
        out[i][-1] = out[i][-1][:1] + [min(out[i][-1][1], out[i + 1][0][0] - 0.16)] + out[i][-1][2:]
    return out

YEL = '&H0AD6FF&'
head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
"""
ev = "\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"

if kind == 'B':
    # Full-screen 9:16, big punchy word-by-word captions with pop, name label top-left.
    head += ("Style: Pop,Inter Display Black,112,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,-1,0,0,0,100,100,1,0,1,7,4,5,40,40,0,1\n"
             "Style: Nm,Inter Display Black,46,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,2,0,1,3,2,7,0,0,0,1\n"
             "Style: Sh,Inter Display,34,&H0AD6FF,&H0AD6FF,&H00000000,&H80000000,-1,0,0,0,100,100,3,0,1,2,2,7,0,0,0,1\n")
    ass = head + ev
    ass += f"Dialogue: 2,0:00:00.00,9:00:00.00,Nm,,0,0,0,,{{\\pos(92,150)}}{name.upper()}\n"
    ass += f"Dialogue: 2,0:00:00.00,9:00:00.00,Sh,,0,0,0,,{{\\pos(94,210)}}{show.upper()}\n"
    CH = chunks(2)
    for ci, ch in enumerate(CH):
        en = ch[-1][1] + 0.15 if ci == len(CH) - 1 else min(ch[-1][1] + 0.15, CH[ci + 1][0][0])
        for j, w in enumerate(ch):
            ws = w[0]; we = ch[j + 1][0] if j + 1 < len(ch) else en
            if we <= ws: continue
            pop = '{\\fscx78\\fscy78\\t(0,90,\\fscx106\\fscy106)\\t(90,150,\\fscx100\\fscy100)}' if j == 0 else ''
            line = ' '.join((f'{{\\c{YEL}}}' + x[2].upper() + '{\\c&HFFFFFF&}') if k == j else x[2].upper() for k, x in enumerate(ch))
            ass += f"Dialogue: 1,{ts(ws)},{ts(we)},Pop,,0,0,0,,{{\\pos({W // 2},1330)}}{pop}{line}\n"
    sw, sh = 1920, 1080
    BH = 1440; by = (H - BH) // 2
    cw = int(sh * W / BH) // 2 * 2
    x0 = max(0, min(sw - cw, int(cx * sw - cw / 2)))
    vf = (f"[0:v]split[a][b];[a]scale=-2:{H},crop={W}:{H},boxblur=30:3,eq=brightness=-0.2[bg];"
          f"[b]crop={cw}:{sh}:{x0}:0,scale={W}:{BH}:flags=lanczos,unsharp=5:5:0.5:5:5:0[fg];"
          f"[bg][fg]overlay=0:{by},drawbox=x=58:y=148:w=12:h=106:color=0xFFD60A:t=fill[v0];"
          f"[v0]ass=ASS:fontsdir={P}/brand/fonts[v1];"
          f"color=c=0xFFD60A:s={W}x12:r={FPS}:d={total + 1:.3f}[bar];[v1][bar]overlay=x='-{W}+{W}*t/{total:.3f}':y={by + BH}:shortest=1[m]")
else:
    # C: editorial 4:5 frame on top, dark caption panel below, lower-third name card.
    VH = 1350
    head += ("Style: Cap,Lora MD Bold,64,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,8,90,90,0,1\n"
             "Style: Nm,Inter Display Black,40,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,4,0,1,0,0,7,0,0,0,1\n"
             "Style: Sh,Inter Display,32,&H00B4B4B4,&H00B4B4B4,&H00000000,&H00000000,0,0,0,0,100,100,2,0,1,0,0,7,0,0,0,1\n")
    ass = head + ev
    ass += f"Dialogue: 2,0:00:00.00,9:00:00.00,Nm,,0,0,0,,{{\\pos(96,{VH + 52})}}{name.upper()}\n"
    ass += f"Dialogue: 2,0:00:00.00,9:00:00.00,Sh,,0,0,0,,{{\\pos(96,{VH + 102})}}{show}\n"
    CH = chunks(7, 0.7)
    for ci, ch in enumerate(CH):
        ch = [[x[0], x[1], re.sub(r'^i\b', 'I', x[2])] for x in ch]; ch[0][2] = ch[0][2][:1].upper() + ch[0][2][1:]
        en = ch[-1][1] + 0.2 if ci == len(CH) - 1 else min(ch[-1][1] + 0.2, CH[ci + 1][0][0])
        for j, w in enumerate(ch):
            ws = w[0]; we = ch[j + 1][0] if j + 1 < len(ch) else en
            if we <= ws: continue
            line = ' '.join((f'{{\\c{YEL}}}' + x[2] + '{\\c&HFFFFFF&}') if k == j else x[2] for k, x in enumerate(ch))
            ass += f"Dialogue: 1,{ts(ws)},{ts(we)},Cap,,0,0,0,,{{\\pos({W // 2},{VH + 210})}}{line}\n"
    sw, sh = 1920, 1080
    cw = int(sh * W / VH) // 2 * 2
    x0 = max(0, min(sw - cw, int(cx * sw - cw / 2)))
    vf = (f"color=c=0x0B0B0B:s={W}x{H}:r={FPS}:d={total:.3f}[bg];"
          f"[0:v]crop={cw}:{sh}:{x0}:0,scale={W}:{VH}:flags=lanczos,unsharp=5:5:0.4:5:5:0,vignette=PI/6[fg];"
          f"[bg][fg]overlay=0:0,drawbox=x=60:y={VH + 50}:w=10:h=86:color=0xFFD60A:t=fill[v0];"
          f"[v0]ass=ASS:fontsdir={P}/brand/fonts[v1];"
          f"color=c=0xFFD60A:s={W}x6:r={FPS}:d={total + 1:.3f}[bar];[v1][bar]overlay=x='-{W}+{W}*t/{total:.3f}':y={VH}:shortest=1[m]")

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
