"""Mockups of presentation designs (static, not the pipeline)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import os
S = os.path.dirname(os.path.abspath(__file__)) + '/'
F = '/home/user/beetingapp/tools/pipeline/brand/fonts/'
INTER = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
BADGE = '/home/user/beetingapp/tools/pipeline/brand/A_badge.png'
Y = (255, 214, 10)
W, H = 1080, 1920
CLIPS = [
    dict(src='src1.png', cx=0.45, name='KEVIN COSTNER', show='THE RICH EISEN SHOW', words=['COULD', 'YOU', 'GET', 'ME'], act=2),
    dict(src='src2.png', cx=0.60, name='JODIE FOSTER', show='THE GRAHAM NORTON SHOW', words=['I', 'NEVER', 'SPOKE', 'TO', 'HIM'], act=1),
    dict(src='src3.png', cx=0.62, name='ANDREW HUBERMAN', show='LEX FRIDMAN PODCAST', words=['BEFORE', 'THE', 'REAPER', 'COMES'], act=2),
]
def font(n, s): return ImageFont.truetype(F + n if not n.startswith('/') else n, s)
CAP = font('LoraMD-Bold.ttf', 68 * 3 // 2 * 2 // 3)  # ~ pipeline look

def crop(img, cx, frac):
    w, h = img.size; cw = int(w * frac)
    x0 = int(min(max(cx * w - cw / 2, 0), w - cw))
    return img.crop((x0, 0, x0 + cw, h))

def bg(img, dark=0.55, blur=40):
    b = img.copy().resize((int(img.width * H / img.height), H))
    x0 = (b.width - W) // 2; b = b.crop((x0, 0, x0 + W, H)).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(b).enhance(dark)

def caption(d, words, act, cx, cy, f=CAP, sp=3, bord=4, col_act=Y):
    txt = ' '.join(words); tw = d.textlength(txt, font=f) + sp * len(txt)
    if tw > 900:
        f = ImageFont.truetype(f.path, int(f.size * 900 / tw)); tw = d.textlength(txt, font=f) + sp * len(txt)
    x = cx - tw / 2
    for i, wd in enumerate(words):
        for ch in wd:
            d.text((x, cy), ch, font=f, fill=col_act if i == act else 'white', stroke_width=bord, stroke_fill='black', anchor='lm')
            x += d.textlength(ch, font=f) + sp
        x += d.textlength(' ', font=f) + sp

def chip(img, txt, cx, cy, scale=0.77):
    d = ImageDraw.Draw(img); f = font(INTER, int(34 * scale)); h = int(70 * scale)
    w = int(f.getlength(txt)) + int(64 * scale)
    d.rounded_rectangle((cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2), radius=h // 2, fill=Y)
    d.text((cx, cy), txt, font=f, fill='#111', anchor='mm')

def badge(img, x=None, y=60, sc=0.6):
    b = Image.open(BADGE).convert('RGBA'); b = b.resize((int(b.width * sc), int(b.height * sc)))
    img.alpha_composite(b, (x if x is not None else W - b.width - 40, y))

def band(src, cx, frac, width=W):
    c = crop(src, cx, frac); return c.resize((width, int(c.height * width / c.width)))

# ---------------------------------------------------------------- designs
def d0(c):  # ATUAL (padrão novo: palavra amarela + chip 10% maior)
    src = Image.open(S + c['src']).convert('RGB'); im = bg(src).convert('RGBA')
    v = band(src, c['cx'], 0.57); y = (H - v.height) // 2; im.paste(v, (0, y))
    d = ImageDraw.Draw(im); caption(d, c['words'], c['act'], W // 2, y + int(v.height * 0.70))
    chip(im, c['name'], W // 2, y + v.height - 50); badge(im)
    d.rectangle((0, y + v.height + 30, int(W * 0.45), y + v.height + 40), fill=Y)
    return im

def d1(c):  # CINEMA: barras amarelas finas, nome por cima, legenda fora da imagem
    src = Image.open(S + c['src']).convert('RGB'); im = bg(src, 0.30, 50).convert('RGBA')
    v = band(src, c['cx'], 0.62); y = (H - v.height) // 2 - 60; im.paste(v, (0, y))
    d = ImageDraw.Draw(im)
    d.rectangle((0, y - 6, W, y), fill=Y); d.rectangle((0, y + v.height, W, y + v.height + 6), fill=Y)
    f1 = font('Oswald[wght].ttf', 44); f2 = font('Oswald[wght].ttf', 30)
    d.text((W // 2, y - 90), c['name'], font=f1, fill='white', anchor='mm')
    d.text((W // 2, y - 45), c['show'], font=f2, fill=Y, anchor='mm')
    caption(d, c['words'], c['act'], W // 2, y + v.height + 110)
    badge(im, y=y + v.height + 230, x=(W - int(Image.open(BADGE).width * 0.5)) // 2, sc=0.5)
    return im

def d2(c):  # CARTÃO: vídeo num cartão arredondado com sombra, chip a "pendurar" no canto
    src = Image.open(S + c['src']).convert('RGB'); im = bg(src, 0.45, 45).convert('RGBA')
    cw = 960; v = band(src, c['cx'], 0.62, cw).convert('RGBA'); x = (W - cw) // 2; y = (H - v.height) // 2 - 40
    m = Image.new('L', v.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, v.width, v.height), 40, fill=255)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x + 10, y + 24, x + cw + 10, y + v.height + 24), 40, fill=(0, 0, 0, 170))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(24))); im.paste(v, (x, y), m)
    d = ImageDraw.Draw(im); caption(d, c['words'], c['act'], W // 2, y + int(v.height * 0.80))
    f = font(INTER, 26); txt = c['name']; tw = int(f.getlength(txt)) + 50
    d.rounded_rectangle((x + 30, y - 24, x + 30 + tw, y + 24), 24, fill=Y); d.text((x + 30 + tw // 2, y), txt, font=f, fill='#111', anchor='mm')
    d.text((x + 34, y + v.height + 40), c['show'], font=font('Oswald[wght].ttf', 30), fill=(255, 255, 255, 200), anchor='lm')
    badge(im, y=y + v.height + 22, x=x + cw - int(Image.open(BADGE).width * 0.45), sc=0.45)
    return im

def d3(c):  # NOTICIÁRIO: lower third de TV no canto da imagem, legenda por baixo
    src = Image.open(S + c['src']).convert('RGB'); im = bg(src, 0.40).convert('RGBA')
    v = band(src, c['cx'], 0.60); y = (H - v.height) // 2 - 80; im.paste(v, (0, y))
    d = ImageDraw.Draw(im)
    gy = y + v.height - 150
    d.rectangle((40, gy, 52, gy + 100), fill=Y)
    d.text((72, gy + 30), c['name'], font=font('Oswald[wght].ttf', 46), fill='white', anchor='lm', stroke_width=2, stroke_fill='black')
    d.text((72, gy + 78), c['show'], font=font('Oswald[wght].ttf', 28), fill=Y, anchor='lm', stroke_width=2, stroke_fill='black')
    caption(d, c['words'], c['act'], W // 2, y + v.height + 100)
    badge(im)
    return im

def d4(c):  # MINIMAL: moldura branca fina, sem chip, nome discreto por baixo da legenda
    src = Image.open(S + c['src']).convert('RGB'); im = bg(src, 0.35, 60).convert('RGBA')
    cw = 1000; v = band(src, c['cx'], 0.60, cw); x = (W - cw) // 2; y = (H - v.height) // 2 - 50
    d = ImageDraw.Draw(im); d.rectangle((x - 4, y - 4, x + cw + 3, y + v.height + 3), fill='white'); im.paste(v, (x, y))
    caption(d, c['words'], c['act'], W // 2, y + v.height + 105)
    f = font('Lora[wght].ttf', 32); d.text((W // 2, y + v.height + 185), f"— {c['name'].title()}", font=f, fill=(255, 255, 255, 220), anchor='mm')
    badge(im, y=80, x=(W - int(Image.open(BADGE).width * 0.5)) // 2, sc=0.5)
    return im

def d5(c):  # SEPARADOR: aba amarela com o nome colada ao topo do vídeo, barra de progresso no fundo do vídeo
    src = Image.open(S + c['src']).convert('RGB'); im = bg(src, 0.40).convert('RGBA')
    v = band(src, c['cx'], 0.60); y = (H - v.height) // 2; im.paste(v, (0, y))
    d = ImageDraw.Draw(im)
    f = font('Anton.ttf', 40); txt = c['name']; tw = int(f.getlength(txt)) + 60
    d.rectangle((40, y - 64, 40 + tw, y), fill=Y); d.text((40 + tw // 2, y - 32), txt, font=f, fill='#111', anchor='mm')
    d.text((40 + tw + 20, y - 32), c['show'], font=font('Oswald[wght].ttf', 28), fill='white', anchor='lm')
    d.rectangle((0, y + v.height - 8, int(W * 0.45), y + v.height), fill=Y)
    caption(d, c['words'], c['act'], W // 2, y + int(v.height * 0.72))
    badge(im)
    return im

DES = [('0_atual', d0), ('1_cinema', d1), ('2_cartao', d2), ('3_noticiario', d3), ('4_minimal', d4), ('5_separador', d5)]
out = S + 'out/'; os.makedirs(out, exist_ok=True)
for name, fn in DES:
    ims = [fn(c).convert('RGB') for c in CLIPS]
    sheet = Image.new('RGB', (3 * 540 + 40, 960 + 90), (20, 20, 20)); dd = ImageDraw.Draw(sheet)
    dd.text((20, 45), name.split('_', 1)[1].upper(), font=font(INTER, 40), fill=Y, anchor='lm')
    for i, im in enumerate(ims):
        sheet.paste(im.resize((540, 960)), (10 + i * 550, 90))
        if i == 0: im.save(out + f'{name}_full.jpg', quality=90)
    sheet.save(out + f'{name}.jpg', quality=88)
print('ok')
