# cover2_v2.py — estilo de capa v2 (aprovado R13, só clips novos). Chamado por cover2.py quando style v=2.
# Diferenças: escolhe o frame mais nítido em ±2 s de T; rosto maior e centrado; correção suave
# de contraste/cor/nitidez; texto ~24% menor que a v1 (títulos), fundo do bloco subido ~100 px para sair da zona das views do grid TikTok; selo mais pequeno.
import sys, subprocess, io, json
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
src, t, xs, out, name, title, st = sys.argv[1:8]; xs = float(xs); S = json.loads(st); t = float(t)
def grab(tt):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{max(0, tt):.2f}', '-i', src, '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
    return Image.open(io.BytesIO(raw)).convert('RGB') if raw else None
best = None; ref = None; shots = []; cands = []
for dt in ([0.0] if S.get('exact') else np.arange(-2.0, 2.01, 0.25)):   # "exact": usa o frame T tal como pedido
    im = grab(t + dt)
    if im is None: continue
    g = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2GRAY)
    small = cv2.resize(g, (64, 36)).astype(float).ravel()
    if ref is None and abs(dt + 2.0) < 1e-6: pass
    if abs(dt) < 1e-6: ref = small
    shots.append((dt, small))
    cxp = int(g.shape[1] * (0.5 + xs * 0.25)); hw = g.shape[1] // 4       # zona do sujeito (xs = posição manual)
    roi = g[g.shape[0] // 8: g.shape[0] * 3 // 4, max(0, cxp - hw): cxp + hw]; fx = None
    sharp = cv2.Laplacian(roi, cv2.CV_64F).var()
    cands.append((sharp, im, fx, t + dt, small))
ref = ref if ref is not None else cands[len(cands) // 2][4]
same = [c for c in cands if np.corrcoef(c[4], ref)[0, 1] > 0.85]      # só o mesmo plano que o frame T
best = max(same or cands, key=lambda c: c[0]); _, fr0, fx, tpick, _ = best
W, H = 1080, 1920; z = S.get('z', 0.86)
k = H / fr0.height; big = fr0.resize((int(fr0.width * k), H), Image.LANCZOS); bx = (big.width - W) // 2
im = big.crop((bx, 0, bx + W, H)).filter(ImageFilter.GaussianBlur(40)).convert('RGBA')
im.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 120)))
fg0 = ImageOps.autocontrast(fr0, cutoff=0.5)                       # luz/contraste suave
if S.get('ac') == 'lum':                                           # opcional: contraste só na luminância (sem tom amarelado)
    ycc = fr0.convert('YCbCr').split(); fg0 = Image.merge('YCbCr', (ImageOps.autocontrast(ycc[0], cutoff=0.5), ycc[1], ycc[2])).convert('RGB')
fg0 = ImageEnhance.Color(fg0).enhance(1.06)
if 'cool' in S:                                                     # opcional: tira o tom amarelo/laranja (pele e fundo)
    cr = float(S['cool']); r_, g_, b_ = fg0.split()
    fg0 = Image.merge('RGB', (r_.point(lambda v: v * (1 - cr)), g_.point(lambda v: v * (1 - cr * 0.4)), b_.point(lambda v: min(255, v * (1 + cr * 0.5)))))
    fg0 = ImageEnhance.Color(fg0).enhance(float(S.get('sat', 0.9)))
    big = fg0.resize((int(fg0.width * k), H), Image.LANCZOS)          # fundo desfocado também sem tom laranja
    im = big.crop((bx, 0, bx + W, H)).filter(ImageFilter.GaussianBlur(40)).convert('RGBA'); im.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 120)))
fg0 = fg0.filter(ImageFilter.UnsharpMask(radius=2, percent=45, threshold=3))
# enquadramento: zoom (>=1) aproxima; fx/fy = centro da cara no frame original (0-1), escolhido na verificação manual.
# A cara fica centrada na horizontal e a ~36% da altura da janela, sem sair da imagem.
Z = max(1.0, float(S.get('zoom', 1.0))); fx = S.get('fx'); fy = float(S.get('fy', 0.4))
fh = int(H * z); k2 = fh * Z / fr0.height; fr = fg0.resize((int(fr0.width * k2), int(fr0.height * k2)), Image.LANCZOS)
cx = (float(fx) * fr.width) if fx is not None else fr.width / 2 + xs * (fr.width - W) / 2
cx = max(W / 2, min(fr.width - W / 2, cx))
top = max(0, min(fr.height - fh, fy * fr.height - 0.36 * fh))
fg = fr.crop((int(cx - W / 2), int(top), int(cx + W / 2), int(top) + fh))
y0 = S.get('y0', 60); im.paste(fg, (0, y0))
g = Image.new('L', (1, H))
for y in range(H): g.putpixel((0, y), int(max(0, min(235, (y - 850) / 600 * 235))))
sh = Image.new('RGBA', (W, H), (0, 0, 0, 255)); sh.putalpha(g.resize((W, H))); im.alpha_composite(sh)
F = 'brand/fonts/'; Y = (255, 214, 10, 255); WH = (255, 255, 255, 255); BK = (0, 0, 0, 255)
def fit(font, txt, maxw, size):
    while size > 30 and ImageFont.truetype(font, size).getlength(txt) > maxw: size -= 4
    return ImageFont.truetype(font, size)
lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); y = S.get('y', 1270) - 80
f1 = fit(F + S.get('name', 'PermanentMarker.ttf'), name, 820, int(S.get('ns', 115) * 0.78))
d.text((W // 2, y), name, font=f1, fill=WH, anchor='mm', stroke_width=5, stroke_fill=BK); y += int(f1.size * 0.6)
for i, l in enumerate(title.upper().split('|')):
    f2 = fit(F + S.get('tf', 'Anton.ttf'), l, S.get('tw', 860), int(S.get('ts', 190) * 0.76)); col = Y if i == len(title.split('|')) - 1 else WH
    y += int(f2.size * 0.55); d.text((W // 2, y), l, font=f2, fill=col, anchor='mm', stroke_width=7, stroke_fill=BK); y += int(f2.size * 0.5)
d.rounded_rectangle((W // 2 - 240, y + 16, W // 2 + 240, y + 30), radius=7, fill=Y)
lay = lay.rotate(S.get('rot', 3), center=(W // 2, 1290), resample=Image.BICUBIC); im.alpha_composite(lay)
b = Image.open('brand/A_badge.png').convert('RGBA'); b = b.resize((int(b.width * 0.6), int(b.height * 0.6))); im.alpha_composite(b, (W - b.width - 40, 260))
if S.get('series'):  # etiqueta da série acima do nome (aprovado 23-12, opção B); visível na grelha do perfil
    fs = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf', 30); st_ = S['series'].upper()
    tw_ = int(fs.getlength(st_)) + 48; tg = Image.new('RGBA', (tw_, 58), (0, 0, 0, 0)); dt_ = ImageDraw.Draw(tg)
    dt_.rounded_rectangle((0, 0, tw_ - 1, 57), radius=12, fill=Y); dt_.text((tw_ // 2, 29), st_, font=fs, fill=(17, 17, 17, 255), anchor='mm')
    im.alpha_composite(tg, ((W - tw_) // 2, S.get('y', 1270) - 220))
im.convert('RGB').save(out, quality=92); print('frame', round(tpick, 2), round(best[0]))
# nitidez (regra inegociável): avisa se o frame escolhido é muito menos nítido que o mais nítido do mesmo plano
# ou se o plano tem poucos frames (transição / movimento). A decisão final é sempre a verificação manual.
pool = same or cands; mx = max(c[0] for c in pool); md = sorted(c[0] for c in pool)[len(pool) // 2]
if len(same) < 4 or best[0] < 0.7 * mx:
    print('AVISO nitidez: plano curto ou frame pouco nítido; ver outro momento', len(same), round(md), round(mx))
