"""10 logo concepts for Mic Drop (14-12). Output: perfil/logos/logo_NN.png (1080x1080) + sheet."""
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = '/home/user/beetingapp/tools/pipeline/brand/fonts/'
OUT = os.path.dirname(os.path.abspath(__file__)) + '/'
Y, K, Wt = (255, 214, 10), (12, 12, 12), (255, 255, 255)
S = 1080


def font(name, size):
    for p in [F + name, '/usr/share/fonts/opentype/inter/' + name]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    raise SystemExit('font missing ' + name)


def mic(size, body=K, grille=Y, angle=0, handle=None):
    """Draw a classic handheld microphone, pointing up, rotated by angle (deg, clockwise)."""
    w, h = size, int(size * 2.6)
    im = Image.new('RGBA', (w * 2, h * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx, top = w, int(h * 0.5)
    r = int(w * 0.42)
    # head (ball)
    d.ellipse((cx - r, top, cx + r, top + 2 * r), fill=body)
    rr = int(r * 0.78)
    hy = top + r - rr
    d.ellipse((cx - rr, hy, cx + rr, hy + 2 * rr), fill=grille)
    for i in range(-3, 4):  # grille lines
        x = cx + i * rr // 4
        d.line((x, hy + 6, x, hy + 2 * rr - 6), fill=body, width=max(2, rr // 14))
    for j in range(1, 4):
        y = hy + j * rr // 2
        d.line((cx - rr, y, cx + rr, y), fill=body, width=max(2, rr // 14))
    # collar
    cy = top + 2 * r - int(r * 0.15)
    d.rounded_rectangle((cx - int(r * 0.62), cy, cx + int(r * 0.62), cy + int(r * 0.32)), radius=8, fill=body)
    # handle (tapered)
    hy0, hy1 = cy + int(r * 0.32), cy + int(r * 0.32) + int(h * 0.42)
    d.polygon([(cx - int(r * 0.5), hy0), (cx + int(r * 0.5), hy0), (cx + int(r * 0.3), hy1), (cx - int(r * 0.3), hy1)], fill=handle or body)
    d.ellipse((cx - int(r * 0.3), hy1 - int(r * 0.15), cx + int(r * 0.3), hy1 + int(r * 0.15)), fill=handle or body)
    im = im.rotate(-angle, resample=Image.BICUBIC, expand=False)
    return im.crop(im.getbbox())


def paste_c(base, im, cx, cy):
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def text_c(d, xy, t, f, fill, **kw):
    x, y = xy
    l, tp, r, b = d.textbbox((0, 0), t, font=f, **{k: v for k, v in kw.items() if k == 'stroke_width'})
    d.text((x - (r - l) / 2 - l, y - (b - tp) / 2 - tp), t, font=f, fill=fill, **kw)


def motion(d, x, y, n, ln, col, w, ang=-60):
    a = math.radians(ang)
    for i in range(n):
        ox = x + i * w * 2.4
        d.line((ox, y, ox + ln * math.cos(a), y + ln * math.sin(a)), fill=col, width=w)


logos = []
# 1 Falling mic on yellow
im = Image.new('RGBA', (S, S), Y); d = ImageDraw.Draw(im)
m = mic(300, K, Wt, angle=-35); paste_c(im, m, S * 0.53, S * 0.5)
motion(d, 250, 330, 3, 170, K, 16, ang=-55)
logos.append(('Mic a cair', im))
# 2 MD monogram
im = Image.new('RGBA', (S, S), K); d = ImageDraw.Draw(im)
text_c(d, (S / 2, S / 2 - 20), 'MD', font('Anton-Regular.ttf' if os.path.exists(F + 'Anton-Regular.ttf') else 'Anton.ttf', 560), Y)
d.rectangle((250, 840, 830, 862), fill=Wt)
logos.append(('Monograma MD', im))
# 3 Stacked wordmark + mic
im = Image.new('RGBA', (S, S), K); d = ImageDraw.Draw(im)
fa = font('Anton.ttf', 300)
text_c(d, (S / 2 + 70, 380), 'MIC', fa, Wt); text_c(d, (S / 2 + 70, 690), 'DROP', fa, Y)
m = mic(160, Y, K, angle=-20); paste_c(im, m, 215, 430)
logos.append(('Nome empilhado + mic', im))
# 4 Speech bubble with mic (stories)
im = Image.new('RGBA', (S, S), K); d = ImageDraw.Draw(im)
d.rounded_rectangle((170, 190, 910, 760), radius=150, fill=Y)
d.polygon([(330, 740), (300, 920), (500, 750)], fill=Y)
m = mic(230, K, Wt, angle=-15); paste_c(im, m, S / 2, 475)
logos.append(('Balão de conversa', im))
# 5 Vintage stamp ring
im = Image.new('RGBA', (S, S), K); d = ImageDraw.Draw(im)
d.ellipse((90, 90, 990, 990), outline=Y, width=22); d.ellipse((150, 150, 930, 930), outline=Y, width=6)
fr = font('Anton.ttf', 92)
txt = 'MIC DROP • REAL STORIES • TRUE MOMENTS • '
R = 380
for i, ch in enumerate(txt):
    a = -math.pi / 2 + 2 * math.pi * i / len(txt)
    g = Image.new('RGBA', (140, 140), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    text_c(gd, (70, 70), ch, fr, Y)
    g = g.rotate(-math.degrees(a) - 90, resample=Image.BICUBIC)
    paste_c(im, g, S / 2 + R * math.cos(a), S / 2 + R * math.sin(a))
m = mic(150, Wt, K, angle=0); paste_c(im, m, S / 2, S / 2)
logos.append(('Selo vintage', im))
# 6 Editorial lowercase
im = Image.new('RGBA', (S, S), Wt); d = ImageDraw.Draw(im)
fp = font('PlayfairDisplay[wght].ttf', 250)
try: fp.set_variation_by_axes([900])
except Exception: pass
text_c(d, (S / 2 - 30, 420), 'mic', fp, K); text_c(d, (S / 2 - 30, 660), 'drop', fp, K)
d.ellipse((800, 700, 880, 780), fill=Y)
logos.append(('Editorial', im))
# 7 O as mic head
im = Image.new('RGBA', (S, S), K); d = ImageDraw.Draw(im)
fb = font('BebasNeue-Regular.ttf', 330)
text_c(d, (S / 2, 360), 'MIC', fb, Wt)
d.text((150, 520), 'DR', font=fb, fill=Y)
dx = 150 + d.textlength('DR', font=fb)
m = mic(150, Y, K, angle=0); im.alpha_composite(m, (int(dx + 10), 545))
d.text((dx + m.width + 22, 520), 'P', font=fb, fill=Y)
logos.append(('O é um microfone', im))
# 8 Neon
im = Image.new('RGBA', (S, S), (16, 12, 30)); glow = Image.new('RGBA', (S, S), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
fm = font('PermanentMarker.ttf' if os.path.exists(F + 'PermanentMarker.ttf') else 'Anton.ttf', 230)
for dd, col in [(gd, Y)]:
    text_c(dd, (S / 2, 400), 'Mic', fm, col); text_c(dd, (S / 2, 640), 'Drop', fm, col)
im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(28))); im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(10)))
d = ImageDraw.Draw(im); text_c(d, (S / 2, 400), 'Mic', fm, (255, 246, 200)); text_c(d, (S / 2, 640), 'Drop', fm, (255, 246, 200))
logos.append(('Néon de bar', im))
# 9 Yellow block, mic crossing
im = Image.new('RGBA', (S, S), Y); d = ImageDraw.Draw(im)
fk = font('ArchivoBlack-Regular.ttf', 200)
text_c(d, (S / 2 - 60, 430), 'MIC', fk, K); text_c(d, (S / 2, 670), 'DROP', fk, K)
m = mic(130, K, Wt, angle=30); paste_c(im, m, 770, 400)
logos.append(('Bloco amarelo', im))
# 10 Spotlight on stage + dropped mic
im = Image.new('RGBA', (S, S), K)
cone = Image.new('RGBA', (S, S), (0, 0, 0, 0)); cd = ImageDraw.Draw(cone)
cd.polygon([(S / 2 - 70, 0), (S / 2 + 70, 0), (S / 2 + 360, 900), (S / 2 - 360, 900)], fill=(255, 214, 10, 90))
cd.ellipse((S / 2 - 380, 820, S / 2 + 380, 980), fill=(255, 214, 10, 150))
im.alpha_composite(cone.filter(ImageFilter.GaussianBlur(18)))
m = mic(230, Wt, K, angle=-78, handle=Wt); paste_c(im, m, S / 2, 830)
d = ImageDraw.Draw(im); text_c(d, (S / 2, 300), 'MIC DROP', font('Anton.ttf', 170), Wt)
logos.append(('Holofote no palco', im))

# save + sheet (each shown as TikTok circle avatar, big and at real profile size)
mask = Image.new('L', (S, S), 0); ImageDraw.Draw(mask).ellipse((0, 0, S, S), fill=255)
cols, cw, chh = 5, 420, 560
sheet = Image.new('RGB', (cols * cw, 2 * chh), (240, 240, 240)); sd = ImageDraw.Draw(sheet)
lf = font('Inter-Bold.otf', 30) if os.path.exists('/usr/share/fonts/opentype/inter/Inter-Bold.otf') else font('Anton.ttf', 30)
for i, (name, im) in enumerate(logos):
    im.convert('RGB').save(f'{OUT}logo_{i + 1:02d}.png')
    c = Image.new('RGBA', (S, S), (0, 0, 0, 0)); c.paste(im, (0, 0), mask)
    x, y = (i % cols) * cw, (i // cols) * chh
    sheet.paste(c.resize((340, 340)), (x + 40, y + 30), c.resize((340, 340)))
    sm = c.resize((96, 96)); sheet.paste(sm, (x + 40, y + 400), sm)
    sd.text((x + 150, y + 410), f'{i + 1}. {name}', font=lf, fill=(20, 20, 20))
    sd.text((x + 150, y + 450), 'tamanho real no perfil ←', font=font('Inter-Medium.otf', 22), fill=(110, 110, 110))
sheet.save(OUT + 'logos_10_opcoes.jpg', quality=92)
print('ok')
