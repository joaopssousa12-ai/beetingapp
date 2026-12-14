"""Profile backgrounds round 3 (14-12): 'MIC DROP / STORIES WORTH WATCHING', simple, some with legend faces
(B&W frames from our own clips). usage: make_banner3.py FRAMES_DIR"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance, ImageFilter
FR = sys.argv[1]; OUT = os.path.dirname(os.path.abspath(__file__)) + '/fundos3/'; os.makedirs(OUT, exist_ok=True)
F = '/home/user/beetingapp/tools/pipeline/brand/fonts/'
Y, K, Wt = (255, 214, 10, 255), (10, 10, 10, 255), (255, 255, 255, 255)
W, H = 1920, 750
BOX = {'caine': (520, 40, 1320, 1080), 'clooney': (600, 40, 1400, 1080), 'hanks': (440, 60, 1240, 1080),
       'hoskins': (400, 40, 1200, 1080), 'mccartney': (500, 160, 1300, 1080), 'richards': (440, 120, 1240, 1080),
       'tyson': (480, 140, 1280, 1080)}


def face(n, h, flip=False):
    im = Image.open(f'{FR}/f_{n}.png').convert('RGB').crop(BOX[n])
    im = ImageOps.grayscale(im); im = ImageOps.autocontrast(im, cutoff=1); im = ImageEnhance.Contrast(im).enhance(1.25)
    im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
    if flip: im = ImageOps.mirror(im)
    return im.convert('RGBA')


def fade(im, side, frac=0.55):
    """alpha fades to 0 towards the centre of the banner."""
    w, h = im.size; a = Image.new('L', (w, 1)); px = a.load()
    for x in range(w):
        t = x / w if side == 'left' else 1 - x / w   # 0 at outer edge
        px[x, 0] = int(255 * max(0, min(1, (1 - t) / frac))) if t > 1 - frac else 255
    im.putalpha(a.resize((w, h))); return im


def title(im, cy=230, col1=Wt, col2=Y, sub=Wt, line=Y, size=190):
    d = ImageDraw.Draw(im); f = ImageFont.truetype(F + 'Anton.ttf', size); fs = ImageFont.truetype(F + 'Anton.ttf', 58)
    a, b = 'MIC ', 'DROP'; wa, wb = d.textlength(a, font=f), d.textlength(b, font=f); x = (W - wa - wb) / 2
    l, t, r, bt = d.textbbox((0, 0), a + b, font=f); y = cy - (bt - t) / 2 - t
    d.text((x, y), a, font=f, fill=col1); d.text((x + wa, y), b, font=f, fill=col2)
    ly = cy + (bt - t) / 2 + 26; d.rectangle(((W - 150) / 2, ly, (W + 150) / 2, ly + 9), fill=line)
    s = 'STORIES WORTH WATCHING'; d.text(((W - d.textlength(s, font=fs)) / 2, ly + 30), s, font=fs, fill=sub)


def two_faces(l, r, flip_r=False):
    im = Image.new('RGBA', (W, H), K)
    fl = fade(face(l, H), 'left'); im.alpha_composite(fl, (0, 0))
    fr = fade(face(r, H, flip_r), 'right'); im.alpha_composite(fr, (W - fr.width, 0))
    title(im); return im


res = []
res.append(('1_Caine_Clooney', two_faces('caine', 'clooney')))
res.append(('2_Hoskins_McCartney', two_faces('hoskins', 'mccartney')))
res.append(('3_Tyson_Richards', two_faces('tyson', 'richards')))
# 4 film strip of faces
im = Image.new('RGBA', (W, H), K); names = ['caine', 'hoskins', 'clooney', 'mccartney', 'tyson', 'richards']; sw = W // len(names)
for i, n in enumerate(names):
    f = face(n, H); x0 = (f.width - sw) // 2; im.alpha_composite(f.crop((x0, 0, x0 + sw, H)), (i * sw, 0))
im.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 150)))
d = ImageDraw.Draw(im)
for i in range(1, len(names)): d.line((i * sw, 0, i * sw, H), fill=(0, 0, 0, 255), width=6)
title(im); res.append(('4_Mosaico_lendas', im))
# 5 black, no faces
im = Image.new('RGBA', (W, H), K); title(im); res.append(('5_Preto_simples', im))
# 6 yellow, no faces
im = Image.new('RGBA', (W, H), Y); title(im, col1=K, col2=Wt, sub=K, line=K); res.append(('6_Amarelo_simples', im))

avatar = Image.open(os.path.dirname(OUT[:-1]) + '/logos/logo6_03.png').convert('RGBA').resize((260, 260), Image.LANCZOS)
mask = Image.new('L', (260, 260), 0); ImageDraw.Draw(mask).ellipse((0, 0, 259, 259), fill=255)
lab = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 40)
cols = 2; tw, th = 960, 375 + 200
sheet = Image.new('RGB', (cols * (tw + 20) + 20, 3 * th + 20), (240, 240, 240)); sd = ImageDraw.Draw(sheet)
for i, (n, im) in enumerate(res):
    im.convert('RGB').save(OUT + f'fundo_{n}.jpg', quality=94)
    x, y = 20 + (i % cols) * (tw + 20), 20 + (i // cols) * th
    sd.text((x, y), n.replace('_', ' '), font=lab, fill=(20, 20, 20))
    sheet.paste(im.convert('RGB').resize((tw, 375), Image.LANCZOS), (x, y + 55))
    av = avatar.resize((140, 140)); m = mask.resize((140, 140))
    sd.ellipse((x + tw // 2 - 74, y + 55 + 375 - 78, x + tw // 2 + 74, y + 55 + 375 + 70), fill=(240, 240, 240))
    sheet.paste(av, (x + tw // 2 - 70, y + 55 + 375 - 74), m)
sheet.save(OUT + 'fundos_6_opcoes.jpg', quality=88)
print('ok')
