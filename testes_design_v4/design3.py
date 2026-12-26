"""Design tests R29, round 3 (user request 14-12). Does not touch the pipeline.
usage: design3.py CID C1|C2|E OUT.mp4 CX CW NAME SHOW [CHAPTERS_JSON]
CX = subject centre (0-1 of source width); CW = source crop width in source pixels
(controls zoom: band height = 1080*src_h/CW; full source width = no zoom).
C1 = Editorial: image centred vertically, captions on the image, name card below the image.
C2 = same as C1 with name + show in the top-left corner of the image.
E  = Chapters: chapter titles above the image, captions on the image, name top-right.
"""
import sys, json, subprocess, re, os
L23 = os.environ.get('LAYOUT', 'L23') == 'L23'  # layout aprovado 23-12: selo em cima à direita, pílula do nome ao centro, série e pergunta final
if L23 and sys.argv[2] == 'C3':
    os.environ.setdefault('NOCHIP', '1'); os.environ.setdefault('BADGE_POS', 'tr')
P = '/home/user/beetingapp/tools/pipeline'
HERE = P + '/prod'
cid, kind, out, cx, cwq, name, show = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), sys.argv[5], sys.argv[6], sys.argv[7]
chapters = json.loads(sys.argv[8]) if len(sys.argv) > 8 else []
c = json.load(open(HERE + '/clips.json'))[cid]
seg0 = c['segs'][0][0]
cut = f'{HERE}/work/{cid}_cut.mkv'
final = f'{HERE}/final/{c["file"]}'
cover = f'{HERE}/work/img/{cid}_cover.jpg'
W, H, FPS = 1080, 1920, 30
YEL = '&H0AD6FF&'
pr = lambda a: subprocess.run(['ffprobe', '-v', 'error'] + a + [cut], capture_output=True, text=True).stdout.strip()
total = float(pr(['-show_entries', 'format=duration', '-of', 'csv=p=0']))
sw, sh = map(int, pr(['-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0']).split(','))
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
        if cur and (len(cur) >= maxw or w[0] - cur[-1][1] > maxgap or cur[-1][2].rstrip('"')[-1:] in '.?!,'):
            out.append(cur); cur = []
        cur.append(w)
    if cur: out.append(cur)
    return out


def sentence(t, first):
    t = re.sub(r"^i(\b|')", lambda m: 'I' + m.group(1), t)
    return t[:1].upper() + t[1:] if first else t


# CW: pixels, a fraction of the source width (e.g. 0.52), or 'auto':
# standard (14-12): HD/720p (height >= 720) -> 0.52 of width (Fallon zoom); lower -> full width, no zoom
cwq = (0.52 if sh >= 720 else 1.0) if cwq == 'auto' else float(cwq)
cw = int(min(sw, cwq * sw if cwq <= 1 else cwq)) // 2 * 2
BH = int(round(W * sh / cw / 2)) * 2
by = (H - BH) // 2 + (40 if kind == 'E' else -40)
x0 = max(0, min(sw - cw, int(cx * sw - cw / 2)))
FULL = BH >= H
if FULL:  # full-screen: fill the 9:16 frame, keep text out of TikTok's top/bottom UI
    BH, by = H, 0
    cw = int(round(sh * W / H / 2)) * 2
    x0 = max(0, min(sw - cw, int(cx * sw - cw / 2)))
# "cxk" in clips.json (optional): [[t_cut, cx], ...] = framing per shot, on the cut timeline
XK = [(t, max(0, min(sw - cw, int(k * sw - cw / 2)))) for t, k in c.get('cxk', [])]
XE = str(x0)
if XK:
    XE = str(XK[-1][1])
    for (t0, x_), (t1, _) in reversed(list(zip(XK, XK[1:]))): XE = f"if(lt(t,{t1:.3f}),{x_},{XE})"
    XE = "'" + XE + "'"

head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
"""
head += ("Style: Cap,Lora MD Bold,{CAPSZ},&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,4,2,2,80,80,0,1\n"
         "Style: Nm,Inter Display Black,40,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,4,0,1,2,2,7,0,0,0,1\n"
         "Style: Sg,{SGFONT},{SGSIZE},&H000AD6FF,&H000AD6FF,{SGOUT},&H96000000,{SGB},0,0,0,100,100,2,0,1,2,2,7,0,0,0,1\n"
         "Style: Sh,Inter Display,32,&H000AD6FF,&H000AD6FF,&H00000000,&H96000000,-1,0,0,0,100,100,2,0,1,2,2,7,0,0,0,1\n"
         "Style: Num,Inter Display Black,34,&H000AD6FF,&H000AD6FF,&H00000000,&H00000000,-1,0,0,0,100,100,6,0,1,2,1,7,0,0,0,1\n"
         "Style: Chap,Anton,88,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,3,1,7,0,0,0,1\n"
         "Style: HkW,Anton,86,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,1,0,1,4,2,2,40,40,0,1\n"
         "Style: HkY,Anton,86,&H000AD6FF,&H000AD6FF,&H00000000,&H96000000,0,0,0,0,100,100,1,0,1,4,2,2,40,40,0,1\n"
         "Style: Nr,Inter Display,30,&H00E6E6E6,&H00E6E6E6,&H00000000,&H00000000,-1,0,0,0,100,100,3,0,1,2,1,9,0,0,0,1\n")
ass = head.replace('{SGB}', '-1' if os.environ.get('SG_BOLD', '1' if kind == 'C3' else '0') == '1' else '0').replace('{SGSIZE}', os.environ.get('SG_SIZE', '37' if kind == 'C3' else '32')).replace('{SGFONT}', os.environ.get('SG_FONT', 'Inter Display' if kind == 'C3' else 'Inter Display Medium')).replace('{SGOUT}', '&H00FFFFFF' if os.environ.get('SG_OUT') == 'white' else '&H00000000').replace('{CAPSZ}', '75' if kind == 'C3' else '62') + "\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
bars = ''
if kind == 'C1':
    ny = by + BH + 46
    ass += f"Dialogue: 2,0:00:00.00,9:00:00.00,Nm,,0,0,0,,{{\\pos(96,{ny})}}{name.upper()}\n"
    ass += f"Dialogue: 2,0:00:00.00,9:00:00.00,Sh,,0,0,0,,{{\\pos(96,{ny + 52})}}{show.upper()}\n"
    bars = f",drawbox=x=60:y={ny + 4}:w=10:h=86:color=0xFFD60A:t=fill"
elif kind in ('C2', 'C3'):
    ny = 200 if FULL else by + 44
    if os.environ.get('CHIP_POS') == 'bl': ny = (H - 420) if FULL else by + BH - 150  # teste 23-12: nome/programa em baixo à esquerda
    ass += f"Dialogue: 2,0:00:00.00,9:00:00.00,Nm,,0,0,0,,{{\\pos(86,{ny})}}{name.upper()}\n"
    ass += (f"Dialogue: 2,0:00:00.00,9:00:00.00,Sg,,0,0,0,,{{\\pos(86,{ny + 52})}}on {show}\n" if kind == 'C3' else
            f"Dialogue: 2,0:00:00.00,9:00:00.00,Sh,,0,0,0,,{{\\pos(86,{ny + 52})}}{show.upper()}\n")
    bars = f",drawbox=x=50:y={ny + 4}:w=10:h=86:color=0xFFD60A:t=fill"
    if os.environ.get('NOCHIP') == '1':  # teste 23-12: sem nome/programa (chip antigo sobreposto à parte)
        ass = ass.rsplit('Dialogue: 2,0:00:00.00,9:00:00.00,Nm', 1)[0]; bars = ''
else:
    ass += f"Dialogue: 2,0:00:00.00,9:00:00.00,Nr,,0,0,0,,{{\\pos({W - 60},70)}}{name.upper()} · {show.upper()}\n"
    for i, ch in enumerate(chapters):
        st = ch['t']; en = chapters[i + 1]['t'] if i + 1 < len(chapters) else total
        ass += f"Dialogue: 2,{ts(st)},{ts(en)},Num,,0,0,0,,{{\\pos(60,{by - 186})\\fad(200,0)}}CHAPTER {i + 1}\n"
        ass += (f"Dialogue: 2,{ts(st)},{ts(en)},Chap,,0,0,0,,{{\\pos(56,{by - 142})\\clip(0,{by - 156},{W},{by - 8})"
                f"\\move(56,{by - 40},56,{by - 142},0,260)}}{ch['title'].upper()}\n")
CH = chunks(6, 0.6)
# T12 (15-12, aprovado): promessa da historia escrita no inicio, so com HOOK="LINHA1|LINHA2"
HOOK = os.environ.get('HOOK', '')
if HOOK and not FULL:
    l1, _, l2 = HOOK.partition('|')
    hs = float(os.environ.get('HOOK_SEC', '3.5'))
    ass += (f"Dialogue: 3,{ts(0.1)},{ts(hs)},HkW,,0,0,0,,{{\\an2\\pos({W // 2},{by - (110 if l2 else 40)})\\fad(0,250)}}{l1.upper()}\n")
    if l2:
        ass += (f"Dialogue: 3,{ts(0.1)},{ts(hs)},HkY,,0,0,0,,{{\\an2\\pos({W // 2},{by - 30})\\fad(0,250)}}{l2.upper()}\n")
capy = 1400 if FULL else by + int(BH * 0.80)
for ci, ch in enumerate(CH):
    en = ch[-1][1] + 0.2 if ci == len(CH) - 1 else min(ch[-1][1] + 0.2, CH[ci + 1][0][0])
    ch = [[x[0], x[1], sentence(x[2], k == 0)] for k, x in enumerate(ch)]
    for j, w in enumerate(ch):
        ws = w[0]; we = ch[j + 1][0] if j + 1 < len(ch) else en
        if we <= ws: continue
        hl = os.environ.get('NOHL', '1' if kind == 'C3' else '0') != '1'
        line = ' '.join(('{\\c' + YEL + '}' + x[2] + '{\\c&HFFFFFF&}') if (k == j and hl) else x[2] for k, x in enumerate(ch))
        st_ = os.environ.get('HLSTYLE', '')
        if st_ == 'dim':      # active word white, the rest dimmed grey
            line = ' '.join(x[2] if k == j else '{\\1a&H60&\\3a&H90&}' + x[2] + '{\\1a&H00&\\3a&H00&}' for k, x in enumerate(ch))
        elif st_ == 'scale':  # active word slightly bigger
            line = ' '.join('{\\fscx114\\fscy114}' + x[2] + '{\\fscx100\\fscy100}' if k == j else x[2] for k, x in enumerate(ch))
        elif st_ == 'under':  # active word underlined
            line = ' '.join('{\\u1}' + x[2] + '{\\u0}' if k == j else x[2] for k, x in enumerate(ch))
        elif st_ == 'build':  # words appear as they are said
            line = ' '.join(x[2] if k <= j else '{\\alpha&HFF&}' + x[2] + '{\\alpha&H00&}' for k, x in enumerate(ch))
        ass += f"Dialogue: 1,{ts(ws)},{ts(we)},Cap,,0,0,0,,{{\\pos({W // 2},{capy})}}{line}\n"

pbar_y = by - 6 if kind == 'E' else by + BH
import os
D3 = '1' if kind == 'C3' else '0'  # C3 = approved standard (14-12): no bar, badge below, plain white captions
NOBAR = os.environ.get('NOBAR', D3) == '1'
BADGE = os.environ.get('BADGE', D3) == '1'
assf = f'{HERE}/work/{cid}_{kind}3{os.environ.get("HLSTYLE", "")}{os.getpid()}.ass'
open(assf, 'w').write(ass)
bgf = (f"color=c=0x0A0A0A:s={W}x{H}:r={FPS}:d={total:.3f}[bg];[0:v]null[b];" if kind == 'C3' else
       f"[0:v]split[a][b];[a]scale=-2:{H},crop={W}:{H},boxblur=30:3,eq=brightness=-0.3[bg];")
vf = (bgf +
      f"[b]crop={cw}:{sh}:{XE}:0,scale={W}:{BH}:flags=lanczos,unsharp=5:5:0.4:5:5:0,"
      f"null[fg];"
      f"[bg][fg]overlay=0:{by}{bars}[v0];[v0]ass={assf}:fontsdir={P}/brand/fonts[v1];"
      f"color=c=0xFFD60A:s={W}x6:r={FPS}:d={total + 1:.3f}[bar];[v1][bar]overlay=x='-{W}+{W}*t/{total:.3f}':y={pbar_y}:shortest=1[m]")
if NOBAR: vf = vf.split(';color=c=0xFFD60A')[0].replace('[v1]', '[m]')
if BADGE:  # old MIC DROP badge (0.6x), centred in the black area just below the image
    from PIL import Image
    b = Image.open(P + '/brand/A_badge.png').convert('RGBA'); b = b.resize((int(b.width * 0.6), int(b.height * 0.6)), Image.LANCZOS)
    o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); o.alpha_composite(b, (W - b.width - 44, by + 34) if os.environ.get('BADGE_POS') == 'tr' else ((W - b.width) // 2, by + BH + 28))
    badgef = f'{HERE}/work/{cid}_badge_ov{os.getpid()}.png'; o.save(badgef)
    vf = vf.replace('[m]', '[m0]') + f";movie={badgef}[bd];[m0][bd]overlay=0:0:eof_action=repeat[m]"

if L23 and kind == 'C3':
    from PIL import Image, ImageDraw, ImageFont
    ft = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf', 27)
    txt = (c.get('chip') or f'{name} × {show}').upper(); hh = 56; ww = int(ft.getlength(txt)) + 50
    o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); pl = Image.new('RGBA', (ww, hh), (0, 0, 0, 0)); dp = ImageDraw.Draw(pl)
    dp.rounded_rectangle((0, 0, ww - 1, hh - 1), radius=hh // 2, fill='#FFD60A'); dp.text((ww // 2, hh // 2), txt, font=ft, fill='#111', anchor='mm')
    o.alpha_composite(pl, ((W - ww) // 2, (H - 380) if FULL else by + BH - hh // 2))  # encostada à imagem, metade por cima do rebordo (23-12)
    pillf = f'{HERE}/work/{cid}_pill{os.getpid()}.png'; o.save(pillf)
    FB, FM = '/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf', '/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf'
    t0 = max(0.0, total - 3.5); ser = c.get('series', '')
    dt = ''
    h3 = c.get('hook3', '') if os.environ.get('HOOK3', '1') == '1' else ''  # T12b (aprovado 24-12): título da capa nos primeiros 3 s, faixa de cima
    hs = 3.0 if h3 and not FULL else 0.0
    if hs:
        FA = P + '/brand/fonts/Anton.ttf'; ls_ = [x.upper().replace("'", "’").replace(':', '\\:').replace('%', '\\%') for x in h3.split('|')][:2]
        y0 = by - 40 - 72 * len(ls_)
        for i, l in enumerate(ls_):
            col = '0xFFD60A' if i == len(ls_) - 1 and len(ls_) > 1 else 'white'
            dt += f",drawtext=fontfile={FA}:text='{l}':fontsize=66:fontcolor={col}:x=(w-text_w)/2:y={y0 + 72 * i}:enable='lt(t\\,{hs:.2f})'"
    if ser and not FULL:
        dt += (f",drawtext=fontfile={FM}:text='SERIES':fontsize=22:fontcolor=0xFFD60A:x=(w-text_w)/2:y={by - 114}:enable='between(t\\,{hs:.2f}\\,{t0:.2f})'"
               f",drawtext=fontfile={FB}:text='{ser.upper()}':fontsize=34:fontcolor=white:x=(w-text_w)/2:y={by - 84}:enable='between(t\\,{hs:.2f}\\,{t0:.2f})'")
    if os.environ.get('ENDQ', '1') == '1':
        qy = 230 if FULL else by - 131
        dt += (f",drawtext=fontfile={FB}:text='Which legend should we do next?':fontsize=50:fontcolor=white:x=(w-text_w)/2:y={qy}:enable='gte(t\\,{t0:.2f})'"
               f",drawtext=fontfile={FM}:text='Tell us in the comments':fontsize=36:fontcolor=0xFFD60A:x=(w-text_w)/2:y={qy + 65}:enable='gte(t\\,{t0:.2f})'")
    vf = vf.replace('[m]', '[m1]') + f";movie={pillf}[pl];[m1][pl]overlay=0:0:eof_action=repeat{dt}[m]"

fc = (vf + ";[m]format=yuv420p,setsar=1[main];"
      f"[2:v]scale={W}:{H},setsar=1,fps={FPS},format=yuv420p[cov];"
      f"anullsrc=r=48000:cl=stereo,atrim=duration={1 / FPS:.4f}[sil];[1:a]aformat=channel_layouts=stereo[a];"
      "[cov][sil][main][a]concat=n=2:v=1:a=1[ov][oa]")
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', cut, '-ss', f'{1 / FPS:.4f}', '-i', final,
                '-loop', '1', '-framerate', str(FPS), '-t', f'{1 / FPS:.4f}', '-i', cover,
                '-filter_complex', fc, '-map', '[ov]', '-map', '[oa]', '-t', f'{total + 1 / FPS:.3f}',
                '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', str(FPS),
                '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], check=True)
print('ok', out, 'band', BH, 'cw', cw)
