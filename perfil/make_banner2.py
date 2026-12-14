"""New profile background options matching logo 3 (editorial 'mic drop' + falling mic), 14-12."""
import os, importlib.util
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
spec = importlib.util.spec_from_file_location('bt', HERE + 'logos/make_brand_test.py')
F = '/home/user/beetingapp/tools/pipeline/brand/fonts/'
Y, K, Wt = (255, 214, 10, 255), (12, 12, 12, 255), (255, 255, 255, 255)
W, H = 1920, 750


def serif(size, wght=900):
    f = ImageFont.truetype(F + 'PlayfairDisplay[wght].ttf', size); f.set_variation_by_axes([wght]); return f


def mic(h, col=Y, line=K, tilt=0):
    w = int(h * 0.62)
    im = Image.new('RGBA', (w * 3, h * 3), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx, top = w * 1.5, h; hw, hh = h * 0.30, h * 0.56
    d.rounded_rectangle((cx - hw / 2, top, cx + hw / 2, top + hh), radius=hw / 2, fill=col)
    lw = max(2, int(h * 0.045))
    for k in (0.30, 0.47, 0.64):
        y = top + hh * k; d.line((cx - hw / 2 + lw, y, cx - hw * 0.05, y), fill=line, width=lw)
    t = max(3, int(h * 0.075))
    d.arc((cx - hw * 0.95, top + hh * 0.25, cx + hw * 0.95, top + hh * 1.17), 0, 180, fill=col, width=t)
    d.line((cx, top + hh * 1.17, cx, top + h * 0.92), fill=col, width=t)
    d.line((cx - hw * 0.6, top + h * 0.95, cx + hw * 0.6, top + h * 0.95), fill=col, width=t)
    im = im.rotate(-tilt, resample=Image.BICUBIC); return im.crop(im.getbbox())


def word(t, f, col):
    tmp = ImageDraw.Draw(Image.new('RGBA', (1, 1))); l, tp, r, b = tmp.textbbox((0, 0), t, font=f)
    im = Image.new('RGBA', (r - l, b - tp), (0, 0, 0, 0)); ImageDraw.Draw(im).text((-l, -tp), t, font=f, fill=col); return im


def headline(txt_col, mic_col, mic_line, size=120):
    a = word('Real stories that', serif(size), txt_col); b = word('sound made up', serif(size), txt_col)
    m = mic(int(size * 1.05), mic_col, mic_line, tilt=-35)
    row2 = Image.new('RGBA', (b.width + m.width + 6, max(b.height, m.height)), (0, 0, 0, 0))
    row2.alpha_composite(b, (0, row2.height - b.height)); row2.alpha_composite(m, (b.width + 6, row2.height - m.height + int(size * 0.05)))
    w = max(a.width, row2.width); im = Image.new('RGBA', (w, a.height + row2.height + 26), (0, 0, 0, 0))
    im.alpha_composite(a, ((w - a.width) // 2, 0)); im.alpha_composite(row2, ((w - row2.width) // 2, a.height + 26)); return im


def banner(bg, txt, sub, mic_col, mic_line, accent):
    im = Image.new('RGBA', (W, H), bg); d = ImageDraw.Draw(im)
    h = headline(txt, mic_col, mic_line); im.alpha_composite(h, ((W - h.width) // 2, 150))
    f = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf', 40)
    s = 'UNBELIEVABLE  ·  FUNNY  ·  UNFORGETTABLE'
    tw = d.textlength(s, font=f) + 8 * len(s) * 0.0
    d.text(((W - d.textlength(s, font=f)) / 2, 150 + h.height + 50), s, font=f, fill=sub)
    d.rectangle(((W - 120) // 2, 150 + h.height + 22, (W + 120) // 2, 150 + h.height + 28), fill=accent)
    return im


opts = [('A_branco', banner(Wt, K, (90, 90, 90, 255), Y, K, Y)),
        ('B_preto', banner((12, 12, 12, 255), Wt, (190, 190, 190, 255), Y, K, Y)),
        ('C_amarelo', banner(Y, K, (60, 50, 0, 255), K, Y, K))]
avatar = Image.open(HERE + 'logos/logo6_03.png').convert('RGBA').resize((300, 300), Image.LANCZOS)
mask = Image.new('L', (300, 300), 0); ImageDraw.Draw(mask).ellipse((0, 0, 300, 300), fill=255)
lab = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 44)
sheet = Image.new('RGB', (W + 80, len(opts) * (H + 330) + 40), (232, 232, 232)); sd = ImageDraw.Draw(sheet)
for i, (n, im) in enumerate(opts):
    im.convert('RGB').save(HERE + f'fundo_perfil_{n}.jpg', quality=95)
    y = 40 + i * (H + 330)
    sd.text((40, y - 4), n.replace('_', ' — '), font=lab, fill=(20, 20, 20))
    sheet.paste(im.convert('RGB'), (40, y + 50))
    # mock: avatar under the banner, as on the profile page
    ring = Image.new('RGBA', (316, 316), (0, 0, 0, 0)); ImageDraw.Draw(ring).ellipse((0, 0, 315, 315), fill=(232, 232, 232, 255))
    sheet.paste(ring, ((W + 80) // 2 - 158, y + 50 + H - 150), ring)
    sheet.paste(avatar, ((W + 80) // 2 - 150, y + 50 + H - 142), mask)
sheet.save(HERE + 'fundo_perfil_3_opcoes.jpg', quality=88)
print('ok')
