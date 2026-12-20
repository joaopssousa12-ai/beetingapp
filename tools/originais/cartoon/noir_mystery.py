"""Teste A — estilo NOIR (silhuetas planas, uma cor de destaque, olhos brancos). Mistério interativo "quem foi?".
Uso: python3 noir_mystery.py OUT_DIR [frames,separados,por,virgula]"""
import math, os, sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cartoon import P, Pen, W, H, FPS, FONTS, build_voice, caption_chunks, draw_caption, bez

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
LINES = [  # só narrador (voz 14a), as personagens não falam (pedido 20-12)
    dict(who='narr', voice='am_echo', speed=1.3, lang='en-gb', text="Midnight. Grey Rock Lighthouse. The keeper is found at the bottom of the stairs.", scene='tower', gap=0.35),
    dict(who='narr', voice='am_echo', speed=1.3, lang='en-gb', text="The police know one thing for sure. The lighthouse went dark at exactly eleven o'clock.", scene='clock', gap=0.35),
    dict(who='narr', voice='am_echo', speed=1.3, lang='en-gb', text="Three people were on the island that night.", scene='lineup', gap=0.3),
    dict(who='narr', voice='am_echo', speed=1.3, lang='en-gb', text="The fisherman says he was out at sea until dawn, and never came near the place.", scene='s1', gap=0.35),
    dict(who='narr', voice='am_echo', speed=1.3, lang='en-gb', text="The sister says she sat by her window all night, watching the light go round and round.", scene='s2', gap=0.35),
    dict(who='narr', voice='am_echo', speed=1.3, lang='en-gb', text="The neighbour says he was asleep, until the storm woke him at two.", scene='s3', gap=0.45),
    dict(who='narr', voice='am_echo', speed=1.3, lang='en-gb', text="One of them is lying. Who did it? Comment your answer.", scene='final', gap=0.9),
]
tl, env, dur = build_voice(OUT, LINES)
caps = caption_chunks(tl)
NF = int(dur * FPS)

INK = (10, 12, 22)          # preto azulado
NAVY = (18, 24, 44)
FOG = (34, 44, 72)
AMB = (255, 176, 60)        # cor de destaque (luz do farol)
RED = (214, 52, 52)
F_TAG = ImageFont.truetype(FONTS + 'Anton.ttf', P(64))
F_BIG = ImageFont.truetype(FONTS + 'Anton.ttf', P(150))
F_NUM = ImageFont.truetype(FONTS + 'Anton.ttf', P(110))
F_CAP = ImageFont.truetype(FONTS + 'ArchivoBlack-Regular.ttf', P(74))
rnd = random.Random(3)
RAIN = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(0.6, 1.4)) for _ in range(160)]


def sky(im, t):
    d = ImageDraw.Draw(im)
    for y in range(0, P(H), 8):
        f = y / P(H)
        c = tuple(int(INK[i] + (FOG[i] - INK[i]) * f) for i in range(3))
        d.rectangle([0, y, P(W), y + 8], fill=c)
    # relâmpago ocasional
    if 0 < (t % 6.5) < 0.12:
        d.rectangle([0, 0, P(W), P(H)], fill=(120, 130, 170))


def rain(pen, t, col=(90, 110, 160)):
    for x, y, s in RAIN:
        yy = (y + t * 1400 * s) % H; xx = (x - t * 200 * s) % W
        pen.line([(xx, yy), (xx - 8 * s, yy + 34 * s)], col, 2.2)


def sea(pen, t, y0=1500):
    for k in range(5):
        y = y0 + k * 90
        pts = [(x, y + 18 * math.sin(x / 90 + t * 1.6 + k)) for x in range(-20, W + 40, 20)]
        pen.poly(pts + [(W + 40, H + 40), (-20, H + 40)], tuple(min(255, c + k * 4) for c in (14, 20, 38)), ow=0)
        pen.line(pts, (60, 80, 120), 3)


def lighthouse(pen, cx, base, h, lit, t, im):
    w0, w1 = 150, 95
    pen.poly([(cx - w0, base), (cx - w1, base - h), (cx + w1, base - h), (cx + w0, base)], (24, 28, 44), ow=0)
    for k in range(1, 4):  # faixas
        y = base - h * k / 4
        ww = w0 - (w0 - w1) * k / 4
        pen.poly([(cx - ww, y), (cx - ww + 6, y - 40), (cx + ww - 6, y - 40), (cx + ww, y)], (38, 22, 28), ow=0)
    pen.rect(cx - 120, base - h - 30, cx + 120, base - h + 4, INK, ow=0)
    pen.rect(cx - 80, base - h - 170, cx + 80, base - h - 30, (40, 50, 70) if not lit else AMB, ow=0)
    pen.poly([(cx - 110, base - h - 170), (cx, base - h - 260), (cx + 110, base - h - 170)], INK, ow=0)
    if lit:  # feixe giratório
        a = (t * 1.3) % (2 * math.pi)
        L = 1400; sp = 0.12
        ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        y = base - h - 100
        for sg in (0, math.pi):
            aa = a + sg; dx = math.cos(aa)
            if abs(dx) < 0.05: continue
            pts = [(cx, y), (cx + L * math.cos(aa - sp), y + L * 0.25 * math.sin(aa - sp)), (cx + L * math.cos(aa + sp), y + L * 0.25 * math.sin(aa + sp))]
            od.polygon([(P(x), P(yy)) for x, yy in pts], fill=AMB + (int(70 * abs(dx)),))
        ov = ov.filter(ImageFilter.GaussianBlur(P(10)))
        im.alpha_composite(ov) if im.mode == 'RGBA' else im.paste(ov, (0, 0), ov)


def silhouette(pen, cx, base, s, kind, t, talk=0.0, lit=False):
    """Silhueta plana com olhos brancos. kind: fisher (gorro e oleado), sister (cabelo comprido, xaile), neigh (velho com boné e bengala)."""
    body = (8, 9, 16)
    bob = math.sin(t * 2 + cx) * 3
    hy = base - 520 * s + bob
    # corpo
    if kind == 'sister':
        pen.poly([(cx - 70 * s, hy + 90 * s), (cx + 70 * s, hy + 90 * s), (cx + 150 * s, base), (cx - 150 * s, base)], body, ow=0)
        pen.ell(cx, hy - 10 * s, 92 * s, 110 * s, body, ow=0)  # cabelo
    elif kind == 'fisher':
        pen.poly([(cx - 120 * s, hy + 100 * s), (cx + 120 * s, hy + 100 * s), (cx + 135 * s, base), (cx - 135 * s, base)], body, ow=0)
    else:
        pen.poly([(cx - 95 * s, hy + 100 * s), (cx + 95 * s, hy + 100 * s), (cx + 110 * s, base), (cx - 110 * s, base)], body, ow=0)
        pen.line([(cx + 150 * s, hy + 260 * s), (cx + 170 * s, base)], body, 12 * s)
        pen.line([(cx + 95 * s, hy + 150 * s), (cx + 150 * s, hy + 260 * s)], body, 26 * s)
    sw = {'sister': 70, 'fisher': 120, 'neigh': 95}[kind]
    for sg in (-1, 1):
        pen.ell(cx + sg * (sw - 30) * s, hy + 130 * s, 42 * s, 42 * s, body, ow=0)
    pen.rect(cx - (sw - 30) * s, hy + 88 * s, cx + (sw - 30) * s, hy + 140 * s, body, ow=0)
    pen.rect(cx - 26 * s, hy + 50 * s, cx + 26 * s, hy + 110 * s, body, ow=0)
    pen.ell(cx, hy, 72 * s, 80 * s, body, ow=0)
    if kind == 'fisher':
        pen.poly([(cx - 78 * s, hy - 20 * s), (cx - 60 * s, hy - 95 * s), (cx + 60 * s, hy - 95 * s), (cx + 78 * s, hy - 20 * s)], body, ow=0)
        pen.ell(cx, hy - 100 * s, 20 * s, 20 * s, body, ow=0)
    if kind == 'neigh':
        pen.poly([(cx - 76 * s, hy - 30 * s), (cx - 60 * s, hy - 80 * s), (cx + 60 * s, hy - 80 * s), (cx + 110 * s, hy - 40 * s), (cx + 76 * s, hy - 28 * s)], body, ow=0)
    # contorno de luz (rim) do lado do destaque
    if lit:
        pen.arc(cx, hy, 72 * s, 80 * s, 280, 60, AMB, 5 * s)
    # olhos
    blink = ((t + cx / 300) % 3.9) < 0.12
    for sg in (-1, 1):
        ex, ey = cx + sg * 26 * s, hy - 4 * s
        if blink:
            pen.line([(ex - 13 * s, ey), (ex + 13 * s, ey)], (240, 240, 240), 5 * s)
        else:
            pen.ell(ex, ey, 14 * s, 17 * s, (245, 245, 240), ow=0)
            pen.ell(ex + 4 * s, ey + 2 * s, 6 * s, 7 * s, body, ow=0)
    # boca (só aparece a falar)
    if talk > 0.15:
        pen.ell(cx, hy + 44 * s, 14 * s, 4 * s + 14 * s * talk, (245, 245, 240), ow=0)


def who_speaks(t):
    for ln in tl:
        if ln['start'] <= t <= ln['end']:
            return ln['who']
    return None


def scene_at(t):
    cur = tl[0]['scene']
    for ln in tl:
        if t >= ln['start'] - 0.15: cur = ln['scene']
    return cur


def tag(im, text, x, y, col=AMB, fg=INK):
    d = ImageDraw.Draw(im); w = d.textlength(text, font=F_TAG)
    d.rounded_rectangle([P(x), P(y), P(x) + w + P(40), P(y + 92)], radius=P(10), fill=col)
    d.text((P(x + 20), P(y + 4)), text, font=F_TAG, fill=fg)


def frame(i):
    t = i / FPS; e = float(env[min(i, len(env) - 1)])
    im = Image.new('RGBA', (P(W), P(H)), INK + (255,)); sky(im, t); pen = Pen(im)
    sc = scene_at(t); spk = who_speaks(t)
    talk = lambda w: e if spk == w else 0.0
    t_dark = tl[1]['start'] + 2.6
    if sc in ('tower', 'clock'):
        lit = not (sc == 'clock' and t > t_dark)
        z = 1.0 + 0.04 * (t - tl[0]['start'])
        lighthouse(pen, 540, 1560, 760, lit, t, im)
        pen.poly([(-20, 1560), (300, 1500), (760, 1520), (W + 20, 1580), (W + 20, H + 20), (-20, H + 20)], (12, 14, 24), ow=0)
        sea(pen, t, 1600)
        if sc == 'tower':  # contorno de giz no chão (sem violência explícita)
            pen.d.line([(P(x), P(y)) for x, y in [(380, 1700), (430, 1660), (520, 1680), (600, 1650), (680, 1700), (610, 1730), (520, 1715), (440, 1745), (380, 1700)]], fill=(230, 230, 230), width=P(5))
        if sc == 'clock':  # relógio grande
            cx, cy, r = 540, 470, 230
            pen.ell(cx, cy, r, r, (236, 230, 214), ow=10, outline=AMB)
            for k in range(12):
                a = k / 12 * 2 * math.pi
                pen.line([(cx + (r - 30) * math.sin(a), cy - (r - 30) * math.cos(a)), (cx + (r - 12) * math.sin(a), cy - (r - 12) * math.cos(a))], INK, 8)
            mins = min(60, max(0, (t - tl[1]['start']) * 24))
            ah = (10 + 11 / 12 + mins / 720) / 12 * 2 * math.pi
            am = (55 + mins) / 60 * 2 * math.pi
            pen.line([(cx, cy), (cx + 110 * math.sin(ah), cy - 110 * math.cos(ah))], INK, 18)
            pen.line([(cx, cy), (cx + 180 * math.sin(am), cy - 180 * math.cos(am))], INK, 11)
            pen.ell(cx, cy, 16, 16, RED, ow=0)
            if t > t_dark:
                tag(im, '11:00 PM — LIGHT OUT', 250, 760, RED, (255, 255, 255))
        rain(pen, t)
    elif sc == 'lineup' or sc == 'final':
        pen.rect(-20, 1500, W + 20, H + 20, (12, 14, 24), ow=0)
        names = ['THE FISHERMAN', 'THE SISTER', 'THE NEIGHBOUR']
        for k, (cx, kind) in enumerate([(200, 'fisher'), (540, 'sister'), (880, 'neigh')]):
            # foco de luz por suspeito
            ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
            od.polygon([(P(cx - 40), 0), (P(cx + 40), 0), (P(cx + 200), P(1560)), (P(cx - 200), P(1560))], fill=(255, 220, 160, 38))
            od.ellipse([P(cx - 210), P(1520), P(cx + 210), P(1600)], fill=(255, 220, 160, 60))
            im.alpha_composite(ov.filter(ImageFilter.GaussianBlur(P(8))))
            silhouette(pen, cx, 1560, 0.78, kind, t, 0, lit=True)
            if sc == 'final':
                pen.ell(cx, 520, 70, 70, AMB, ow=6, outline=(255, 255, 255))
                d = ImageDraw.Draw(im); d.text((P(cx - 24), P(452)), str(k + 1), font=F_NUM, fill=INK)
        if sc == 'final':
            d = ImageDraw.Draw(im)
            txt = 'WHO DID IT?'; w = d.textlength(txt, font=F_BIG)
            d.text(((P(W) - w) / 2, P(160)), txt, font=F_BIG, fill=(255, 255, 255), stroke_width=P(8), stroke_fill=RED)
            left = max(0, int(math.ceil(tl[-1]['end'] + 0.9 - t)))
        rain(pen, t, (60, 75, 110))
    else:  # cartão de suspeito
        k = {'s1': 0, 's2': 1, 's3': 2}[sc]
        kind = ['fisher', 'sister', 'neigh'][k]
        who = ['fisher', 'sister', 'neigh'][k]
        ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        od.ellipse([P(140), P(500), P(940), P(1700)], fill=(255, 200, 120, 55))
        im.alpha_composite(ov.filter(ImageFilter.GaussianBlur(P(60))))
        silhouette(pen, 540, 1700, 1.55, kind, t, talk(who), lit=True)
        tag(im, ['SUSPECT 1 · THE FISHERMAN', 'SUSPECT 2 · THE SISTER', 'SUSPECT 3 · THE NEIGHBOUR'][k], 70, 160)
        rain(pen, t, (50, 62, 96))
    # cabeçalho fixo
    d = ImageDraw.Draw(im)
    tw = d.textlength('MYSTERY #1', font=F_TAG)
    d.rounded_rectangle([P(W - 40) - tw - P(40), P(40), P(W - 40), P(132)], radius=P(10), fill=(255, 255, 255))
    d.text((P(W - 20) - tw - P(40), P(44)), 'MYSTERY #1', font=F_TAG, fill=INK)
    for a, b, txt, who in caps:
        if a <= t < b:
            draw_caption(im, txt, F_CAP); break
    # grão de filme + vinheta
    st0 = max([ln['start'] for ln in tl if ln['start'] - 0.15 <= t] or [0])
    z = 1 + 0.05 * min(1, (t - st0) / 4)
    im = im.convert('RGB')
    if z > 1.001:
        big = im.resize((int(P(W) * z), int(P(H) * z)), Image.BILINEAR)
        ox, oy = (big.width - P(W)) // 2, (big.height - P(H)) // 2
        im = big.crop((ox, oy, ox + P(W), oy + P(H)))
    return im.resize((W, H), Image.LANCZOS)


VIGN = None
if __name__ == '__main__':
    only = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else None
    fd = os.path.join(OUT, 'frames'); os.makedirs(fd, exist_ok=True)
    for i in (only or range(NF)):
        frame(i).save(os.path.join(fd, 'f_%05d.png' % i))
    print('frames', NF, 'dur', round(dur, 2), [(l['scene'], l['start']) for l in tl])
