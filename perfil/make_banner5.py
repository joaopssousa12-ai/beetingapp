"""Profile backgrounds round 5 (14-12): NO text (TikTok puts name/buttons over the banner). Cream family.
usage: make_banner5.py FRAMES_DIR"""
import os, sys, math
from PIL import Image, ImageDraw, ImageOps, ImageEnhance, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = HERE + '/fundos5/'; os.makedirs(OUT, exist_ok=True)
FR = sys.argv[1]
W, H = 1920, 750
OFF, Y, K = (246, 244, 238), (255, 214, 10), (12, 12, 12)
src = open(HERE + '/logos/make_logos2.py').read().split("f250, f210 = serif(250), serif(210)")[0].replace(
    "OUT = os.path.dirname(os.path.abspath(__file__)) + '/'", "OUT = ''")
g = {}; exec(src, g); mic = g['mic']


def base(): return Image.new('RGBA', (W, H), OFF + (255,))


def tint(im, a):  # lower opacity of an RGBA layer
    r, gg, b, al = im.split(); return Image.merge('RGBA', (r, gg, b, al.point(lambda v: int(v * a))))


res = []
# 1 plain cream + thin yellow line at the bottom edge
im = base(); ImageDraw.Draw(im).rectangle((0, H - 12, W, H), fill=Y); res.append(('1_Creme_liso', im))
# 2 pattern of small tilted mics, very faint
im = base(); m = tint(mic(70, Y, K, tilt=-35), 0.18)
for j, y in enumerate(range(-20, H, 150)):
    for x in range(-40 + (j % 2) * 120, W, 240): im.alpha_composite(m, (x, y))
res.append(('2_Padrao_microfones', im))
# 3 yellow halftone dots fading from the right corner
im = base(); d = ImageDraw.Draw(im)
for y in range(0, H + 30, 30):
    for x in range(0, W + 30, 30):
        t = max(0, 1 - math.hypot(W - x, H - y) / 1100); r = 11 * t
        if r > 1: d.ellipse((x - r, y - r, x + r, y + r), fill=Y)
res.append(('3_Pontos_amarelos', im))
# 4 soft cream -> pale yellow gradient
g2 = Image.linear_gradient('L').rotate(90).resize((W, H))
im = Image.composite(Image.new('RGBA', (W, H), (255, 234, 150, 255)), base(), g2.point(lambda v: int(v * 0.8)))
res.append(('4_Gradiente_suave', im))
# 5 faded legends strip (sepia, low opacity)
im = base(); names = ['caine', 'hoskins', 'clooney', 'mccartney', 'tyson', 'richards']; sw = W // len(names)
for i, n in enumerate(names):
    f = ImageOps.grayscale(Image.open(f'{FR}/f_{n}.png').convert('RGB')); f = ImageOps.autocontrast(f, cutoff=1)
    f = f.resize((int(f.width * H / f.height), H), Image.LANCZOS); x0 = (f.width - sw) // 2
    f = ImageOps.colorize(f.crop((x0, 0, x0 + sw, H)), (60, 50, 40), OFF).convert('RGBA')
    im.alpha_composite(tint(f, 0.22), (i * sw, 0))
res.append(('5_Lendas_esbatidas', im))
# 6 fine diagonal lines
im = base(); d = ImageDraw.Draw(im)
for x in range(-H, W, 34): d.line((x, H, x + H, 0), fill=(232, 228, 218), width=3)
res.append(('6_Riscas_finas', im))
# 7 big soft yellow circle (spotlight) on the right
im = base(); c = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(c).ellipse((1250, -350, 2350, 750), fill=Y + (150,))
im.alpha_composite(c.filter(ImageFilter.GaussianBlur(120))); res.append(('7_Holofote_amarelo', im))
# 8 one big faint mic on the right
im = base(); big = tint(mic(620, Y, K, tilt=-35), 0.22); im.alpha_composite(big, (W - big.width + 80, H - big.height + 160))
res.append(('8_Microfone_grande', im))

for n, im in res: im.convert('RGB').save(OUT + f'fundo_{n}.jpg', quality=94)
from PIL import ImageFont
lab = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 40)
cols, tw, th = 2, 960, 375 + 70
sheet = Image.new('RGB', (cols * (tw + 20) + 20, 4 * th + 20), (225, 225, 225)); sd = ImageDraw.Draw(sheet)
for i, (n, im) in enumerate(res):
    x, y = 20 + (i % cols) * (tw + 20), 20 + (i // cols) * th
    sd.text((x, y), n.replace('_', ' '), font=lab, fill=(20, 20, 20)); sheet.paste(im.convert('RGB').resize((tw, 375), Image.LANCZOS), (x, y + 55))
sheet.save(OUT + 'fundos_sem_texto.jpg', quality=88)
print('ok')
