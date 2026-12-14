"""Profile backgrounds round 4 (14-12): simple, several white. 'MIC DROP / STORIES WORTH WATCHING'."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = HERE + '/fundos4/'; os.makedirs(OUT, exist_ok=True)
F = '/home/user/beetingapp/tools/pipeline/brand/fonts/'
Y, K, Wt, G = (255, 214, 10), (10, 10, 10), (255, 255, 255), (110, 110, 110)
OFF = (246, 244, 238)
W, H = 1920, 750
SUB = 'STORIES WORTH WATCHING'


def anton(im, c1, c2, sub, line, cy=230, size=190, hl=None, outline=None):
    d = ImageDraw.Draw(im); f = ImageFont.truetype(F + 'Anton.ttf', size); fs = ImageFont.truetype(F + 'Anton.ttf', 58)
    a, b = 'MIC ', 'DROP'; wa, wb = d.textlength(a, font=f), d.textlength(b, font=f); x = (W - wa - wb) / 2
    l, t, r, bt = d.textbbox((0, 0), a + b, font=f); y = cy - (bt - t) / 2 - t
    if hl:  # highlighter block behind DROP
        d.rectangle((x + wa - 18, cy - (bt - t) / 2 - 14, x + wa + wb + 18, cy + (bt - t) / 2 + 14), fill=hl)
    kw = dict(stroke_width=4, stroke_fill=outline) if outline else {}
    d.text((x, y), a, font=f, fill=c1, **kw); d.text((x + wa, y), b, font=f, fill=c2, **kw)
    ly = cy + (bt - t) / 2 + 30
    if line: d.rectangle(((W - 150) / 2, ly, (W + 150) / 2, ly + 9), fill=line)
    d.text(((W - d.textlength(SUB, font=fs)) / 2, ly + 32), SUB, font=fs, fill=sub)


def serif(im, col, dot, sub, cy=250):
    d = ImageDraw.Draw(im); f = ImageFont.truetype(F + 'DMSerifDisplay-Regular.ttf', 230)
    fs = ImageFont.truetype(F + 'Montserrat[wght].ttf', 44); fs.set_variation_by_axes([600])
    s = 'mic drop'; w = d.textlength(s, font=f); wd = d.textlength('.', font=f); x = (W - w - wd) / 2
    l, t, r, bt = d.textbbox((0, 0), s, font=f); y = cy - (bt - t) / 2 - t
    d.text((x, y), s, font=f, fill=col); d.text((x + w, y), '.', font=f, fill=dot)
    sp = '   '.join(SUB.split()); ss = ' '.join(sp)
    d.text(((W - d.textlength(ss, font=fs)) / 2, cy + (bt - t) / 2 + 50), ss, font=fs, fill=sub)


res = []
im = Image.new('RGB', (W, H), Wt); anton(im, K, K, G, Y); res.append(('01_Branco_classico', im))
im = Image.new('RGB', (W, H), Wt); anton(im, K, K, K, None, hl=Y); res.append(('02_Branco_marcador_amarelo', im))
im = Image.new('RGB', (W, H), Wt); serif(im, K, Y, G); res.append(('03_Branco_editorial', im))
im = Image.new('RGB', (W, H), OFF); serif(im, K, Y, G)
ImageDraw.Draw(im).rectangle((0, 0, W, 14), fill=Y); res.append(('04_Creme_editorial', im))
im = Image.new('RGB', (W, H), Wt); d = ImageDraw.Draw(im)
d.rectangle((0, 0, W, 70), fill=K); d.rectangle((0, H - 70, W, H), fill=K); anton(im, K, K, G, Y)
res.append(('05_Branco_barras_cinema', im))
im = Image.new('RGB', (W, H), Wt); d = ImageDraw.Draw(im); d.rectangle((40, 40, W - 40, H - 40), outline=K, width=6)
anton(im, K, Y, K, None, outline=K); res.append(('06_Branco_moldura', im))
im = Image.new('RGB', (W, H), K); d = ImageDraw.Draw(im); d.rectangle((40, 40, W - 40, H - 40), outline=Y, width=5)
anton(im, Wt, Y, Wt, None); res.append(('07_Preto_moldura_amarela', im))
im = Image.new('RGB', (W, H), K); serif(im, Wt, Y, (170, 170, 170)); res.append(('08_Preto_editorial', im))
im = Image.new('RGB', (W, H), Y); serif(im, K, Wt, K); res.append(('09_Amarelo_editorial', im))
im = Image.new('RGB', (W, H), (28, 28, 28)); anton(im, Wt, Y, (190, 190, 190), Y); res.append(('10_Grafite_simples', im))

avatar = Image.open(HERE + '/logos/logo6_03.png').convert('RGBA').resize((140, 140), Image.LANCZOS)
mask = Image.new('L', (140, 140), 0); ImageDraw.Draw(mask).ellipse((0, 0, 139, 139), fill=255)
lab = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 40)
cols, tw, th = 2, 960, 375 + 200
sheet = Image.new('RGB', (cols * (tw + 20) + 20, 5 * th + 20), (225, 225, 225)); sd = ImageDraw.Draw(sheet)
for i, (n, im) in enumerate(res):
    im.save(OUT + f'fundo_{n}.jpg', quality=94)
    x, y = 20 + (i % cols) * (tw + 20), 20 + (i // cols) * th
    sd.text((x, y), n.replace('_', ' '), font=lab, fill=(20, 20, 20))
    sheet.paste(im.resize((tw, 375), Image.LANCZOS), (x, y + 55))
    sd.ellipse((x + tw // 2 - 74, y + 55 + 375 - 78, x + tw // 2 + 74, y + 55 + 375 + 70), fill=(225, 225, 225))
    sheet.paste(avatar, (x + tw // 2 - 70, y + 55 + 375 - 74), mask)
sheet.save(OUT + 'fundos_10_opcoes.jpg', quality=88)
print('ok')
