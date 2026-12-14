"""Round 2 (14-12): 10 versions of logo 6 (editorial 'mic drop.') with the cover-style mic,
plus 6 options for what goes on the cover. usage: make_logos2.py BASE_COVER.jpg"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT = os.path.dirname(os.path.abspath(__file__)) + '/'
F = '/home/user/beetingapp/tools/pipeline/brand/fonts/'
Y, K, Wt = (255, 214, 10, 255), (12, 12, 12, 255), (255, 255, 255, 255)
S = 1080


def serif(size, wght=900, italic=False):
    f = ImageFont.truetype(F + 'PlayfairDisplay[wght].ttf', size)
    try: f.set_variation_by_axes([wght])
    except Exception: pass
    return f


def mic(h, col=Y, line=K, tilt=0):
    """Mic like the one on our covers: capsule head with grille lines, U holder, stem, base."""
    w = int(h * 0.62)
    im = Image.new('RGBA', (w * 3, h * 3), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx, top = w * 1.5, h
    hw, hh = h * 0.30, h * 0.56
    d.rounded_rectangle((cx - hw / 2, top, cx + hw / 2, top + hh), radius=hw / 2, fill=col)
    lw = max(2, int(h * 0.045))
    for k in (0.30, 0.47, 0.64):
        y = top + hh * k
        d.line((cx - hw / 2 + lw, y, cx - hw * 0.05, y), fill=line, width=lw)
    t = max(3, int(h * 0.075))
    d.arc((cx - hw * 0.95, top + hh * 0.25, cx + hw * 0.95, top + hh * 1.17), 0, 180, fill=col, width=t)
    d.line((cx, top + hh * 1.17, cx, top + h * 0.92), fill=col, width=t)
    d.line((cx - hw * 0.6, top + h * 0.95, cx + hw * 0.6, top + h * 0.95), fill=col, width=t)
    im = im.rotate(-tilt, resample=Image.BICUBIC)
    return im.crop(im.getbbox())


def tsize(d, t, f):
    l, tp, r, b = d.textbbox((0, 0), t, font=f); return r - l, b - tp, l, tp


def text_at(d, x, y, t, f, col):  # x,y = top-left of ink
    w, h, l, tp = tsize(d, t, f); d.text((x - l, y - tp), t, font=f, fill=col); return w, h


def center_block(im, parts, gap=0):
    """parts: list of (image) placed horizontally, vertically centred, block centred in im."""
    tw = sum(p.width for p in parts) + gap * (len(parts) - 1); x = (im.width - tw) // 2
    hmax = max(p.height for p in parts)
    for p in parts:
        im.alpha_composite(p, (x, (im.height - hmax) // 2 + (hmax - p.height)))
        x += p.width + gap


def word(t, f, col, pad=0):
    tmp = ImageDraw.Draw(Image.new('RGBA', (1, 1)))
    w, h, l, tp = tsize(tmp, t, f)
    im = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((pad - l, pad - tp), t, font=f, fill=col); return im


def stack(lines, gap):
    w = max(l.width for l in lines); h = sum(l.height for l in lines) + gap * (len(lines) - 1)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); y = 0
    for l in lines:
        im.alpha_composite(l, (0, y)); y += l.height + gap
    return im


def paste_c(base, im, cx, cy): base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


f250, f210 = serif(250), serif(210)
logos = []
# 1 stacked, mic above
im = Image.new('RGBA', (S, S), Wt)
blk = stack([word('mic', f210, K), word('drop', f210, K)], 10)
paste_c(im, mic(230, Y, K), S / 2, 230); paste_c(im, blk, S / 2 - 20, 650)
d = ImageDraw.Draw(im); bx = (S - blk.width) // 2 - 20 + blk.width + 12; by_ = 650 + blk.height // 2 - 50; d.ellipse((bx, by_, bx + 50, by_ + 50), fill=Y)
logos.append(('Mic por cima', im))
# 2 mic replaces the i
im = Image.new('RGBA', (S, S), Wt)
l1 = Image.new('RGBA', (1, 1)); m_ = word('m', f250, K); c_ = word('c', f250, K); mi = mic(int(m_.height * 1.9), Y, K)
row = Image.new('RGBA', (m_.width + mi.width + c_.width + 20, mi.height), (0, 0, 0, 0))
row.alpha_composite(m_, (0, row.height - m_.height)); row.alpha_composite(mi, (m_.width + 10, 0)); row.alpha_composite(c_, (m_.width + mi.width + 20, row.height - c_.height))
dr = word('drop.', f250, K)
paste_c(im, row, S / 2, 400); paste_c(im, dr, S / 2, 700)
logos.append(('Mic no lugar do i', im))
# 3 mic as the full stop (tilted, falling)
im = Image.new('RGBA', (S, S), Wt)
blk = stack([word('mic', f250, K), word('drop', f250, K)], 10); paste_c(im, blk, S / 2 - 60, S / 2)
paste_c(im, mic(250, Y, K, tilt=-35), S / 2 - 60 + blk.width / 2 + 95, S / 2 + blk.height / 2 - 95)
logos.append(('Mic é o ponto final', im))
# 4 black background
im = Image.new('RGBA', (S, S), K)
blk = stack([word('mic', f210, Wt), word('drop.', f210, Wt)], 10)
paste_c(im, mic(330, Y, K), 270, S / 2); paste_c(im, blk, 660, S / 2)
logos.append(('Fundo preto, mic ao lado', im))
# 5 yellow background
im = Image.new('RGBA', (S, S), Y)
blk = stack([word('mic', f210, K), word('drop.', f210, K)], 10)
paste_c(im, mic(330, K, Y), 270, S / 2); paste_c(im, blk, 660, S / 2)
logos.append(('Fundo amarelo', im))
# 6 big yellow mic behind text
im = Image.new('RGBA', (S, S), Wt)
m6 = mic(820, Y, Wt); im.alpha_composite(m6, ((S - m6.width) // 2 + 0, (S - m6.height) // 2 + 20))
blk = stack([word('mic', f250, K), word('drop.', f250, K)], 0); paste_c(im, blk, S / 2, S / 2 - 40)
logos.append(('Mic gigante por trás', im))
# 7 monogram md + mic as dot
im = Image.new('RGBA', (S, S), Wt)
md = word('md', serif(470), K); mm = mic(260, Y, K)
row = Image.new('RGBA', (md.width + mm.width + 10, max(md.height, mm.height)), (0, 0, 0, 0))
row.alpha_composite(md, (0, row.height - md.height)); row.alpha_composite(mm, (md.width + 10, row.height - mm.height))
paste_c(im, row, S / 2, S / 2)
logos.append(('Monograma md + mic', im))
# 8 black circle with yellow ring, italic-ish lighter weight
im = Image.new('RGBA', (S, S), K); d = ImageDraw.Draw(im); d.ellipse((60, 60, S - 60, S - 60), outline=Y, width=14)
paste_c(im, mic(230, Y, K), S / 2, 290)
blk = stack([word('mic', serif(190, 800), Wt), word('drop.', serif(190, 800), Wt)], 6); paste_c(im, blk, S / 2, 680)
logos.append(('Anel amarelo', im))
# 9 icon-first: big mic in yellow circle, small wordmark under
im = Image.new('RGBA', (S, S), Wt); d = ImageDraw.Draw(im); d.ellipse((290, 120, 790, 620), fill=Y)
paste_c(im, mic(380, K, Y), S / 2, 370)
paste_c(im, word('mic drop.', serif(150), K), S / 2, 800)
logos.append(('Ícone + nome por baixo', im))
# 10 one line, mic tucked into the space
im = Image.new('RGBA', (S, S), Wt)
fa = serif(175); a_, b_ = word('mic', fa, K), word('drop.', fa, K); mm = mic(int(a_.height * 1.35), Y, K, tilt=20)
row = Image.new('RGBA', (a_.width + mm.width + b_.width + 30, mm.height), (0, 0, 0, 0))
row.alpha_composite(a_, (0, row.height - a_.height)); row.alpha_composite(mm, (a_.width + 15, 0)); row.alpha_composite(b_, (a_.width + mm.width + 30, row.height - b_.height))
paste_c(im, row, S / 2, S / 2)
logos.append(('Numa linha, mic no meio', im))

mask = Image.new('L', (S, S), 0); ImageDraw.Draw(mask).ellipse((0, 0, S, S), fill=255)
lab = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 30)
cols, cw, chh = 5, 420, 560
sheet = Image.new('RGB', (cols * cw, 2 * chh), (232, 232, 232)); sd = ImageDraw.Draw(sheet)
for i, (name, im) in enumerate(logos):
    im.convert('RGB').save(f'{OUT}logo6_{i + 1:02d}.png')
    c = Image.new('RGBA', (S, S), (0, 0, 0, 0)); c.paste(im, (0, 0), mask)
    x, y = (i % cols) * cw, (i // cols) * chh
    big = c.resize((340, 340), Image.LANCZOS); sheet.paste(big, (x + 40, y + 30), big)
    sm = c.resize((96, 96), Image.LANCZOS); sheet.paste(sm, (x + 40, y + 400), sm)
    sd.text((x + 150, y + 425), f'{i + 1}. {name}', font=lab, fill=(20, 20, 20))
sheet.save(OUT + 'logos_6_com_mic.jpg', quality=92)

# ---- cover options ----
base = Image.open(sys.argv[1]).convert('RGBA'); W = 1080
def pill(bg, fg_txt, micc, micl, h=70, border=None):
    wm = word('mic drop.', serif(int(h * 0.62)), fg_txt); mm = mic(int(h * 0.78), micc, micl)
    p = Image.new('RGBA', (wm.width + mm.width + int(h * 0.9), h), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rounded_rectangle((0, 0, p.width - 1, h - 1), radius=h // 2, fill=bg, outline=border, width=3 if border else 0)
    p.alpha_composite(mm, (int(h * 0.3), (h - mm.height) // 2)); p.alpha_composite(wm, (int(h * 0.3) + mm.width + int(h * 0.15), (h - wm.height) // 2 - 2))
    return p
def shadowed(img, r=8, a=150):
    sh = Image.new('RGBA', (img.width + 4 * r, img.height + 4 * r), (0, 0, 0, 0)); al = img.split()[3].point(lambda v: v * a // 255)
    blk = Image.new('RGBA', img.size, (0, 0, 0, 255)); blk.putalpha(al); sh.alpha_composite(blk, (2 * r, 2 * r))
    sh = sh.filter(ImageFilter.GaussianBlur(r)); sh.alpha_composite(img, (2 * r, 2 * r)); return sh
opts = []
old = Image.open('/home/user/beetingapp/tools/pipeline/brand/A_badge.png').convert('RGBA'); old = old.resize((int(old.width * 0.6), int(old.height * 0.6)))
opts.append(('A. Atual', old, 'tr'))
opts.append(('B. Pílula branca', pill(Wt, K, Y, K), 'tr'))
opts.append(('C. Pílula preta', pill(K, Wt, Y, K, border=None), 'tr'))
wm = Image.new('RGBA', (1, 1)); t = word('mic drop.', serif(54), Wt); mm = mic(64, Y, K)
row = Image.new('RGBA', (mm.width + t.width + 14, max(mm.height, t.height)), (0, 0, 0, 0)); row.alpha_composite(mm, (0, 0)); row.alpha_composite(t, (mm.width + 14, row.height - t.height))
opts.append(('D. Só texto + mic, sem caixa', shadowed(row), 'tr'))
lg = logos[3][1].copy(); c = Image.new('RGBA', (S, S), (0, 0, 0, 0)); c.paste(lg, (0, 0), mask)
opts.append(('E. Logo redondo', c.resize((130, 130), Image.LANCZOS), 'tr'))
opts.append(('F. Pílula branca em baixo, ao centro', pill(Wt, K, Y, K, h=64), 'bc'))
cols = 3; tw = 540
sheet2 = Image.new('RGB', (cols * tw, 2 * 1010), (232, 232, 232)); sd = ImageDraw.Draw(sheet2)
for i, (name, b, pos) in enumerate(opts):
    cv = base.copy()
    if pos == 'tr': cv.alpha_composite(b, (W - b.width - 40, 250))
    else: cv.alpha_composite(b, ((W - b.width) // 2, 1920 - 360))
    cv.convert('RGB').save(f'{OUT}capa_opcao_{name[0]}.jpg', quality=92)
    x, y = (i % cols) * tw, (i // cols) * 1010
    sheet2.paste(cv.convert('RGB').resize((tw - 20, 960), Image.LANCZOS), (x + 10, y + 40))
    sd.text((x + 14, y + 4), name, font=lab, fill=(20, 20, 20))
sheet2.save(OUT + 'capa_6_opcoes.jpg', quality=90)
print('ok')
