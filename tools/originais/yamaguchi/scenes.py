"""Cenas do Yamaguchi (Original 03, 2 partes). Noir sépia: silhuetas sem cara, um só acento de cor (âmbar).
Sem corpos, sem queimaduras em detalhe, sem imagens reais da bomba: a nuvem é desenhada, ao longe.
Desenho a 540x960 (render2d), ampliado para 1080x1920 em make.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from render2d import W, H, FONT, grad, clouds, person

INK = (20, 16, 13, 255)
INK2 = (44, 37, 31, 255)
AMB = (236, 160, 60)
BAND = (236, 230, 214, 255)       # ligaduras
PAPER = (232, 222, 198)
SERIF = '/home/user/beetingapp/tools/pipeline/brand/fonts/LoraMD-Bold.ttf'
L = {}


def F(sz, path=FONT):
    return ImageFont.truetype(path, sz)


def camera(im, t, dur, z0=1.0, z1=1.12, dx=0, dy=0):
    """Como render2d.camera, mas sem sair da imagem (sem barras pretas)."""
    f = ease(t / max(dur, 0.01))
    z = z0 + (z1 - z0) * f
    w, h = int(W / z), int(H / z)
    x = min(max(0, (W - w) / 2 + dx * f), W - w); y = min(max(0, (H - h) / 2 + dy * f), H - h)
    return im.crop((int(x), int(y), int(x) + w, int(y) + h)).resize((W, H), Image.BICUBIC)


def ease(f):
    f = min(1, max(0, f)); return f * f * (3 - 2 * f)


def man(d, x, y, s, col=INK, walk=0.0, arm=0.0, hat=True, bandage=False):
    """Homem de fato e chapéu (silhueta, sem cara)."""
    person(d, x, y, s, col, walk, arm)
    d.polygon([(x - 9 * s, y - 37 * s), (x + 9 * s, y - 37 * s), (x + 8 * s, y - 10 * s), (x - 8 * s, y - 10 * s)], fill=col)
    if hat:
        d.rectangle([x - 11 * s, y - 52 * s, x + 11 * s, y - 50 * s], fill=col)
        d.rectangle([x - 7 * s, y - 59 * s, x + 7 * s, y - 50 * s], fill=col)
    if bandage:
        d.polygon([(x - 8 * s, y - 50 * s), (x - 8 * s, y - 46.5 * s), (x + 8 * s, y - 41.5 * s), (x + 8 * s, y - 45 * s)], fill=BAND)
        d.rectangle([x - 11 * s, y - 31 * s, x - 7 * s, y - 25 * s], fill=BAND)
        d.rectangle([x + 7 * s, y - 31 * s, x + 11 * s, y - 25 * s], fill=BAND)


def woman(d, x, y, s, col=INK, baby=False):
    d.ellipse([x - 7 * s, y - 52 * s, x + 7 * s, y - 38 * s], fill=col)
    d.ellipse([x - 4 * s, y - 56 * s, x + 6 * s, y - 47 * s], fill=col)    # carrapito
    d.polygon([(x - 7 * s, y - 37 * s), (x + 7 * s, y - 37 * s), (x + 13 * s, y), (x - 13 * s, y)], fill=col)
    if baby:
        d.ellipse([x - 4 * s, y - 34 * s, x + 14 * s, y - 22 * s], fill=col)
        d.ellipse([x + 8 * s, y - 38 * s, x + 16 * s, y - 30 * s], fill=col)


def photo(im, cx, cy, w, ang=0, burned=0.0):
    """Moldura com a silhueta de uma mulher e de um bebé."""
    p = Image.new('RGBA', (w, int(w * 1.25)), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rectangle([0, 0, p.width - 1, p.height - 1], fill=(70, 52, 34, 255))
    m = int(w * 0.08)
    d.rectangle([m, m, p.width - m, p.height - m], fill=(196, 178, 146, 255))
    woman(d, p.width / 2, p.height - m - 2, w / 95, (60, 48, 38, 255), baby=True)
    if burned > 0:
        r = random.Random(4)
        for _ in range(int(40 * burned)):
            x, y = p.width - r.randint(0, int(w * 0.45)), r.randint(0, int(w * 0.45))
            rr = r.randint(4, int(w * 0.12))
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(38, 24, 14, 255))
        d.line([(p.width * 0.55, 0), (p.width, p.height * 0.42)], fill=AMB + (200,), width=2)
    p = p.rotate(ang, expand=True, resample=Image.BICUBIC)
    im.alpha_composite(p, (int(cx - p.width / 2), int(cy - p.height / 2)))


def rooftops(seed, w, base, col, hmin=30, hmax=80):
    r = random.Random(seed)
    im = Image.new('RGBA', (w, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, base, w, H], fill=col)
    x = -10
    while x < w:
        bw = r.randint(40, 90); h = r.randint(hmin, hmax)
        d.rectangle([x, base - h, x + bw, base], fill=col)
        d.polygon([(x - 8, base - h), (x + bw / 2, base - h - r.randint(14, 30)), (x + bw + 8, base - h)], fill=col)
        x += bw + r.randint(2, 10)
    return im


def ash(t, n=70, col=(200, 190, 175), a=150, seed=1):
    r = random.Random(seed)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for _ in range(n):
        x0, y0, sp = r.uniform(0, W), r.uniform(0, H), r.uniform(20, 60)
        x = (x0 + 12 * math.sin(t * 0.8 + x0)) % W; y = (y0 + t * sp) % H; s = r.uniform(1, 2.6)
        d.ellipse([x - s, y - s, x + s, y + s], fill=col + (a,))
    return im


def mushroom(d, cx, base, s, col, t=0.0):
    """Nuvem estilizada (ao longe, sem pormenor)."""
    r = random.Random(9)
    stem = [(cx - 14 * s, base), (cx - 9 * s, base - 120 * s), (cx + 9 * s, base - 120 * s), (cx + 14 * s, base)]
    d.polygon(stem, fill=col)
    for k in range(16):
        a = k / 16 * 2 * math.pi
        rx, ry = (60 + 8 * math.sin(t + k)) * s, 34 * s
        x = cx + rx * 0.75 * math.cos(a); y = base - 150 * s + ry * 0.7 * math.sin(a)
        rr = r.randint(26, 38) * s
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=col)
    for k in range(5):
        y = base - (30 + k * 20) * s; rr = (18 - k) * s
        d.ellipse([cx - rr - 6 * s, y - rr, cx + rr + 6 * s, y + rr], fill=col)


def train(d, x, y, s, lit=True, people=True):
    for c in range(4):
        x0 = x + c * 150 * s
        d.rounded_rectangle([x0, y - 60 * s, x0 + 142 * s, y], radius=int(6 * s), fill=INK)
        for wv in range(4):
            wx = x0 + 10 * s + wv * 33 * s
            d.rectangle([wx, y - 50 * s, wx + 24 * s, y - 30 * s], fill=(AMB + (255,)) if lit else INK2)
            if people and (c + wv) % 2 == 0:
                d.ellipse([wx + 8 * s, y - 46 * s, wx + 16 * s, y - 38 * s], fill=INK)
                d.rectangle([wx + 6 * s, y - 38 * s, wx + 18 * s, y - 30 * s], fill=INK)
        for wh in (20, 120):
            d.ellipse([x0 + (wh - 8) * s, y - 6 * s, x0 + (wh + 8) * s, y + 10 * s], fill=INK)
    d.polygon([(x + 600 * s, y - 60 * s), (x + 640 * s, y - 40 * s), (x + 640 * s, y), (x + 600 * s, y)], fill=INK)


def steam(t, seed, cx, cy, n=14, a=120, spread=180):
    r = random.Random(seed)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for _ in range(n):
        ox, oy, rr = r.uniform(-spread, spread), r.uniform(-60, 60), r.uniform(40, 110)
        x = cx + ox + 20 * math.sin(t * 0.6 + ox); y = cy + oy - (t * 18) % 80
        d.ellipse([x - rr, y - rr * 0.7, x + rr, y + rr * 0.7], fill=(235, 228, 215, a))
    return im.filter(ImageFilter.GaussianBlur(18))


def glow(im, x, y, r, col=AMB, a=90):
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([x - r, y - r, x + r, y + r], fill=col + (a,))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(r / 2.2)))


def grain(im, t):
    r = random.Random(int(t * 24))
    d = ImageDraw.Draw(im)
    for _ in range(260):
        x, y = r.randint(0, W - 1), r.randint(0, H - 1)
        v = r.randint(0, 255)
        d.point((x, y), fill=(v, v, v, 40))
    return im


def clock(d, cx, cy, r, hh, mm, face=PAPER):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=face + (255,), outline=INK, width=max(2, int(r / 10)))
    for k in range(12):
        a = k / 12 * 2 * math.pi
        d.line([(cx + (r - 8) * math.sin(a), cy - (r - 8) * math.cos(a)), (cx + (r - 3) * math.sin(a), cy - (r - 3) * math.cos(a))], fill=INK, width=2)
    ah = (hh % 12 + mm / 60) / 12 * 2 * math.pi; am = mm / 60 * 2 * math.pi
    d.line([(cx, cy), (cx + r * 0.5 * math.sin(ah), cy - r * 0.5 * math.cos(ah))], fill=INK, width=max(3, int(r / 8)))
    d.line([(cx, cy), (cx + r * 0.8 * math.sin(am), cy - r * 0.8 * math.cos(am))], fill=INK, width=max(2, int(r / 12)))


def room(top=(58, 46, 36), bot=(26, 21, 17)):
    im = grad(top, bot).convert('RGBA'); d = ImageDraw.Draw(im)
    d.rectangle([0, 700, W, H], fill=(30, 24, 19, 255))
    return im


def window(d, x0, y0, x1, y1, light=(214, 196, 160), bars=True):
    d.rectangle([x0, y0, x1, y1], fill=light + (255,))
    if bars:
        d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=INK, width=6)
        d.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], fill=INK, width=6)
    d.rectangle([x0, y0, x1, y1], outline=INK, width=8)


def prep():
    L['dawn'] = grad((92, 80, 70), (214, 170, 120))
    L['day'] = grad((120, 128, 128), (200, 190, 168))
    L['night'] = grad((10, 10, 14), (40, 34, 30))
    L['roofs_far'] = rooftops(31, W * 2, 700, (84, 70, 58, 255), 20, 60)
    L['roofs_near'] = rooftops(32, W * 2, 760, (40, 32, 26, 255), 40, 100)
    L['cl'] = clouds(33, W * 3, H, (180, 170, 160), 30, 20, 120)
    L['smoke'] = clouds(34, W * 3, H, (60, 52, 46), 40, 18, 170)


# ------------------------- PARTE 1 -------------------------
def p1_hook(t, dur):
    im = room((70, 56, 42), (28, 22, 18)); d = ImageDraw.Draw(im)
    glow(im, 120, 420, 160, AMB, 70)
    d.rectangle([0, 640, W, 668], fill=(58, 40, 26, 255))                          # mesa
    man(d, 120, 770, 5.0, INK, 0, arm=0.6 + 0.4 * math.sin(t * 4))
    d.rectangle([0, 640, W, 668], fill=(58, 40, 26, 255))
    d.rectangle([170, 560, 380, 640], fill=(78, 54, 34, 255)); d.rectangle([170, 560, 380, 575], fill=(52, 36, 22, 255))  # mala
    f = (t * 0.7) % 1.0                                                            # camisa a ser posta na mala
    sx = 160 + 90 * ease(f)
    d.rectangle([sx, 548, sx + 80, 572], fill=(196, 186, 166, 255))
    photo(im, 455, 570, 100, -4)
    return camera(im.convert('RGB'), t, dur, 1.0, 1.35, dx=110, dy=0)


def p1_city(t, dur):
    im = L['dawn'].copy().convert('RGBA')
    im.alpha_composite(L['cl'].crop((int(t * 6), 0, int(t * 6) + W, H)))
    glow(im, 380, 640, 90, (255, 210, 140), 160)
    im.alpha_composite(L['roofs_far'].crop((int(t * 4), 0, int(t * 4) + W, H)))
    im.alpha_composite(L['roofs_near'].crop((int(t * 10), 0, int(t * 10) + W, H)))
    d = ImageDraw.Draw(im)
    a = 'HIROSHIMA'; n = int(min(len(a), t * 9) + 0.999)
    d.text((W / 2, 260), a[:n], font=F(92), fill=(250, 244, 230), anchor='mm', stroke_width=3, stroke_fill=INK)
    if t > 1.2:
        d.text((W / 2, 340), '6 AUGUST 1945', font=F(44), fill=AMB, anchor='mm', stroke_width=2, stroke_fill=INK)
    return camera(im.convert('RGB'), t, dur, 1.0, 1.06)


def p1_shipyard(t, dur):
    im = L['day'].copy().convert('RGBA'); d = ImageDraw.Draw(im)
    for cx in (330, 470):                                                         # guindastes
        d.rectangle([cx - 6, 250, cx + 6, 700], fill=INK2)
        d.line([(cx, 260), (cx - 200, 300)], fill=INK2, width=8)
        d.line([(cx - 150, 292), (cx - 150, 440)], fill=INK2, width=2)
    d.polygon([(160, 560), (540, 560), (540, 700), (210, 700)], fill=INK2)          # casco
    d.rectangle([0, 700, W, H], fill=(62, 54, 46, 255))
    clock(d, 90, 430, 46, 8, 15)
    d.line([(90, 476), (90, 700)], fill=INK, width=6)
    x = 100 + t / dur * 260
    man(d, x, 800, 3.2, INK, walk=t * 7)
    return camera(im.convert('RGB'), t, dur, 1.06, 1.0, dx=-20)


def p1_plane(t, dur):
    im = grad((110, 124, 136), (196, 196, 186)).convert('RGBA'); d = ImageDraw.Draw(im)
    px = 80 + t * 40
    d.polygon([(px, 220), (px + 34, 216), (px + 40, 220), (px + 34, 224)], fill=INK)
    d.polygon([(px + 12, 220), (px + 20, 220), (px + 4, 236), (px - 2, 236)], fill=INK)
    d.polygon([(px + 12, 220), (px + 20, 220), (px + 4, 204), (px - 2, 204)], fill=INK)
    for k, ox in enumerate((0, 46)):                                               # dois paraquedas
        y = 300 + t * 22 + k * 30; x = 300 + ox + 6 * math.sin(t * 1.5 + k)
        d.pieslice([x - 16, y - 14, x + 16, y + 14], 180, 360, fill=(236, 232, 222, 255))
        d.line([(x - 15, y), (x, y + 26)], fill=INK, width=1); d.line([(x + 15, y), (x, y + 26)], fill=INK, width=1)
        d.rectangle([x - 3, y + 24, x + 3, y + 32], fill=INK)
    im.alpha_composite(L['roofs_near'].crop((0, 0, W, H)), (0, 160))
    man(d, 120, 960, 4.4, INK)                                                     # de costas a olhar para cima
    return camera(im.convert('RGB'), t, dur, 1.12, 1.0)


def p1_flash(t, dur):
    v = 255 if t < dur * 0.65 else int(255 - 120 * ease((t - dur * 0.65) / (dur * 0.35)))
    im = Image.new('RGB', (W, H), (v, v, max(0, v - 6)))
    return im


def p1_ditch(t, dur):
    sh = 10 * math.exp(-t * 1.6)
    im = grad((150, 140, 120), (90, 78, 62)).convert('RGBA'); d = ImageDraw.Draw(im)
    d.rectangle([0, 700, W, H], fill=(64, 52, 38, 255))
    for k in range(9):                                                             # batateiras
        x = 30 + k * 62
        d.polygon([(x, 700), (x + 14, 660), (x + 28, 700)], fill=(54, 66, 40, 255))
    tmp = Image.new('RGBA', (300, 300), (0, 0, 0, 0))
    man(ImageDraw.Draw(tmp), 150, 210, 3.6, INK, arm=1.2)
    ang = -min(1, t / 1.6) * 260
    tmp = tmp.rotate(ang, resample=Image.BICUBIC)
    x = 60 + min(1, t / 1.6) * 200; y = 430 + 150 * math.sin(min(1, t / 1.6) * math.pi) * -1 + min(1, t / 1.6) * 160
    im.alpha_composite(tmp, (int(x), int(y)))
    r = random.Random(5)
    for _ in range(60):                                                            # terra e folhas
        vx, vy = r.uniform(40, 240), r.uniform(-260, -60)
        tt = min(t, 2.5)
        px = 150 + vx * tt; py = 690 + vy * tt + 160 * tt * tt
        if py < H:
            s = r.uniform(3, 8)
            d.ellipse([px - s, py - s, px + s, py + s], fill=(r.choice([(54, 66, 40), (80, 64, 46), (40, 32, 24)])) + (255,))
    im = camera(im.convert('RGB'), t, dur, 1.08, 1.0)
    return im.transform(im.size, Image.AFFINE, (1, 0, sh * math.sin(t * 40), 0, 1, sh * math.cos(t * 37)), Image.BICUBIC)


def p1_wake(t, dur):
    im = grad((60, 50, 40), (30, 24, 18)).convert('RGBA'); d = ImageDraw.Draw(im)
    d.rectangle([0, 560, W, H], fill=(46, 36, 27, 255))
    for sx, ang in ((170, 12), (370, -12)):                                       # mãos com ligaduras
        tmp = Image.new('RGBA', (200, 260), (0, 0, 0, 0)); dt = ImageDraw.Draw(tmp)
        dt.rounded_rectangle([60, 40, 140, 250], radius=30, fill=INK)
        for k in range(4):
            dt.rectangle([56, 120 + k * 30, 144, 138 + k * 30], fill=BAND)
        for k in range(4):
            dt.rounded_rectangle([62 + k * 20, 0, 78 + k * 20, 60], radius=8, fill=INK)
        tmp = tmp.rotate(ang, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(tmp, (sx - tmp.width // 2, 600))
    b = max(0, 6 * (1 - t / 1.4))
    im = im.convert('RGB')
    if b > 0.2:
        im = im.filter(ImageFilter.GaussianBlur(b))
    return camera(im, t, dur, 1.0, 1.08, dy=30)


def p1_cloud(t, dur):
    im = grad((96, 88, 82), (170, 150, 122)).convert('RGBA'); d = ImageDraw.Draw(im)
    mushroom(d, 300, 640, 1.6, (150, 140, 128, 255), t * 0.3)
    im.alpha_composite(L['smoke'].crop((int(t * 8), 300, int(t * 8) + W, 300 + H)))
    im.alpha_composite(L['roofs_near'].crop((100, 0, 100 + W, H)), (0, 0))
    im.alpha_composite(ash(t, 90, (210, 200, 186), 170))
    return camera(im.convert('RGB'), t, dur, 1.25, 1.0)


def p1_night(t, dur):
    im = Image.new('RGBA', (W, H), (14, 12, 10, 255)); d = ImageDraw.Draw(im)
    fl = 1 + 0.08 * math.sin(t * 13) + 0.05 * math.sin(t * 7.3)
    glow(im, 270, 690, int(170 * fl), AMB, 110)
    d.polygon([(0, 260), (W / 2, 160), (W, 260), (W, H), (0, H)], fill=None)
    d.arc([-80, 150, W + 80, 1100], 180, 360, fill=(40, 32, 26), width=20)       # abrigo
    d.rectangle([0, 760, W, H], fill=(24, 20, 16, 255))
    for x in (130, 400):
        man(d, x, 780, 3.4, INK, hat=False, bandage=(x == 130))
    man(d, 520, 790, 3.0, INK, hat=False)
    d.rectangle([262, 700, 278, 740], fill=(230, 220, 196, 255))
    d.ellipse([264, 684 - 4 * fl, 276, 702], fill=AMB + (255,))
    return camera(im.convert('RGB'), t, dur, 1.0, 1.05)


def p1_thought(t, dur):
    im = Image.new('RGBA', (W, H), (24, 18, 14, 255))
    glow(im, 270, 480, 260, AMB, 60)
    beat = 1 + 0.03 * max(0, math.sin(t * 2 * math.pi * 1.1)) ** 8
    photo(im, 270, 480, int(300 * beat), -3, burned=1.0)
    return camera(im.convert('RGB'), t, dur, 1.0, 1.12)


def p1_river(t, dur):
    im = grad((40, 30, 26), (90, 58, 36)).convert('RGBA')
    im.alpha_composite(L['smoke'].crop((int(t * 14), 200, int(t * 14) + W, 200 + H)))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 600, W, H], fill=(22, 24, 26, 255))                            # água escura
    r = random.Random(12)
    for _ in range(90):
        x = (r.uniform(0, W * 2) - t * 30) % (W + 40) - 20; y = r.uniform(610, H)
        d.line([(x, y), (x + r.uniform(10, 34), y)], fill=(70, 70, 70, 160), width=2)
    d.polygon([(0, 540), (190, 520), (220, 560), (180, 600), (0, 600)], fill=INK)  # ponte partida
    d.polygon([(W, 530), (390, 520), (360, 570), (400, 600), (W, 600)], fill=INK)
    for k in range(4):
        d.rectangle([30 + k * 45, 560, 40 + k * 45, 700], fill=INK)
    for _ in range(6):                                                             # destroços (tábuas)
        x = (r.uniform(0, W) - t * 25) % W; y = r.uniform(640, 900)
        d.rectangle([x, y, x + r.uniform(30, 70), y + 8], fill=(46, 34, 24, 255))
    for _ in range(40):                                                            # brasas
        x = (r.uniform(0, W) + 10 * math.sin(t * 2 + _)) % W; y = (r.uniform(0, 600) - t * 40) % 600
        d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=AMB + (220,))
    hx = 120 + t / dur * 280                                                       # cabeça a nadar
    d.ellipse([hx - 12, 700, hx + 12, 724], fill=INK)
    d.arc([hx - 40, 700, hx + 40, 740], 200, 340, fill=(160, 160, 150), width=2)
    return camera(im.convert('RGB'), t, dur, 1.05, 1.05, dx=-40)


def p1_train(t, dur):
    im = L['night'].copy().convert('RGBA'); d = ImageDraw.Draw(im)
    d.rectangle([0, 720, W, H], fill=(12, 10, 9, 255))
    d.line([(0, 722), (W, 722)], fill=(60, 50, 40), width=3)
    x = -700 + t / dur * 900
    train(d, x, 718, 1.0)
    im.alpha_composite(steam(t, 3, x + 640, 600, 8, 60, 60))
    glow(im, int(x + 300), 690, 220, AMB, 30)
    return camera(im.convert('RGB'), t, dur, 1.12, 1.12)


def p1_platform(t, dur):
    im = L['dawn'].copy().convert('RGBA'); d = ImageDraw.Draw(im)
    d.rectangle([0, 700, W, H], fill=(70, 58, 46, 255))
    d.rectangle([0, 690, W, 706], fill=(40, 32, 26, 255))
    train(d, -260, 690, 1.0, lit=False, people=False)
    im.alpha_composite(steam(t, 4, 270, 560, 16, 120, 260))
    d = ImageDraw.Draw(im)
    man(d, 300, 820, 3.6, INK, walk=t * 3, bandage=True)
    return camera(im.convert('RGB'), t, dur, 1.0, 1.1)


def p1_reveal(t, dur):
    im = L['dawn'].copy().convert('RGBA'); d = ImageDraw.Draw(im)
    d.rectangle([0, 700, W, H], fill=(70, 58, 46, 255))
    d.rectangle([90, 380, 450, 500], fill=(232, 222, 198, 255), outline=INK, width=8)   # placa da estação
    d.line([(150, 380), (150, 300)], fill=INK, width=8); d.line([(390, 380), (390, 300)], fill=INK, width=8)
    d.text((W / 2, 440), 'NAGASAKI', font=F(86), fill=(20, 16, 13), anchor='mm')
    a = int(220 * (1 - ease(t / 1.4)))
    if a > 0:
        im.alpha_composite(steam(t, 5, 270, 450, 22, a, 300))
    return camera(im.convert('RGB'), t, dur, 1.0, 1.18)


def p1_card(t, dur):
    im = Image.new('RGBA', (W, H), (16, 13, 11, 255)); d = ImageDraw.Draw(im)
    glow(im, 270, 430, 240, AMB, 40)
    s = 1 + 0.03 * math.sin(t * 6)
    d.text((W / 2, 380), 'PART 2', font=F(int(130 * s)), fill=(250, 244, 230), anchor='mm', stroke_width=4, stroke_fill=INK)
    d.text((W / 2, 500), '·  TONIGHT  ·', font=F(64), fill=AMB, anchor='mm')
    return im.convert('RGB')


# ------------------------- PARTE 2 -------------------------
def p2_recap(t, dur):
    im = room((56, 46, 38), (22, 18, 15)); d = ImageDraw.Draw(im)
    window(d, 150, 320, 410, 620)
    man(d, 290, 980, 5.6, INK, bandage=True)
    d.rounded_rectangle([24, 80, 190, 146], radius=8, fill=AMB + (255,))
    d.text((107, 113), 'PART 2', font=F(48), fill=INK, anchor='mm')
    d.text((W / 2, 215), 'NAGASAKI', font=F(70), fill=(250, 244, 230), anchor='mm', stroke_width=3, stroke_fill=INK)
    d.text((W / 2, 272), '9 AUGUST 1945', font=F(40), fill=AMB, anchor='mm', stroke_width=2, stroke_fill=INK)
    return camera(im.convert('RGB'), t, dur, 1.0, 1.1)


def p2_ghost(t, dur):
    im = room((44, 36, 30), (20, 16, 13)); d = ImageDraw.Draw(im)
    d.rectangle([170, 230, 390, 760], fill=(220, 200, 160, 255))                  # porta com luz
    glow(im, 280, 500, 220, (240, 210, 160), 60)
    man(d, 240, 770, 5.0, INK, bandage=True)
    d.ellipse([400, 450, 430, 480], fill=INK)                                      # mãe (silhueta, idosa)
    d.polygon([(398, 482), (432, 482), (450, 770), (380, 770)], fill=INK)
    ang = min(1, t / 0.8)
    d.line([(404, 500), (414 - 10 * ang, 470 + 10 * (1 - ang))], fill=INK, width=8)
    return camera(im.convert('RGB'), t, dur, 1.0, 1.08, dx=40)


def office(d, shake=0):
    d.rectangle([0, 0, W, H], fill=(72, 62, 52, 255))
    d.rectangle([0, 720, W, H], fill=(40, 32, 26, 255))
    window(d, 300, 170, 500, 470)
    d.rectangle([60, 600, 330, 630], fill=(58, 40, 26, 255))                       # secretária
    d.rectangle([80, 630, 100, 740], fill=(58, 40, 26, 255)); d.rectangle([290, 630, 310, 740], fill=(58, 40, 26, 255))


def p2_meeting(t, dur):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 255)); d = ImageDraw.Draw(im); office(d)
    man(d, 195, 700, 3.6, INK, hat=False)                                          # diretor sentado (atrás da secretária)
    d.rectangle([60, 600, 330, 630], fill=(58, 40, 26, 255)); d.rectangle([60, 630, 330, 700], fill=(50, 34, 22, 255))
    a = t * 9                                                                      # ventoinha
    d.ellipse([60, 540, 80, 560], fill=INK)
    for k in range(3):
        aa = a + k * 2.09
        d.ellipse([70 + 22 * math.cos(aa) - 8, 550 + 22 * math.sin(aa) - 8, 70 + 22 * math.cos(aa) + 8, 550 + 22 * math.sin(aa) + 8], fill=INK2)
    man(d, 420, 860, 5.2, INK, hat=False, bandage=True, arm=0.5 * math.sin(t * 3))
    return camera(im.convert('RGB'), t, dur, 1.0, 1.06, dx=-20)


def p2_mad(t, dur):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 255)); d = ImageDraw.Draw(im); office(d)
    clock(d, 150, 260, 60, 10, 58 + min(3, t * 0.6))
    hx = 190 + 10 * math.sin(t * 7) * (1 if t < dur * 0.7 else 0)
    d.ellipse([hx - 40, 420, hx + 40, 500], fill=INK)                              # diretor em plano próximo, a abanar
    d.polygon([(hx - 70, 500), (hx + 70, 500), (hx + 110, 640), (hx - 110, 640)], fill=INK)
    return camera(im.convert('RGB'), t, dur, 1.05, 1.15, dx=-30, dy=-40)


def p2_white(t, dur):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 255)); d = ImageDraw.Draw(im); office(d)
    man(d, 420, 860, 5.2, INK, hat=False, bandage=True)
    f = ease(t / 0.6)
    over = Image.new('RGBA', (W, H), (255, 255, 250, int(255 * f)))
    win = Image.new('L', (W, H), 0); ImageDraw.Draw(win).rectangle([300, 170, 500, 470], fill=255)
    im.alpha_composite(over) if t > 0.9 else im.paste((255, 255, 250), (0, 0), win)
    if t > 0.9:
        im = Image.new('RGBA', (W, H), (255, 255, 250, 255))
    return camera(im.convert('RGB'), t, dur, 1.0, 1.25, dx=120, dy=-120)


def p2_floor(t, dur):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 255)); d = ImageDraw.Draw(im); office(d)
    d.rectangle([300, 170, 500, 470], fill=(250, 246, 236, 255))
    r = random.Random(6)
    for _ in range(50):                                                            # vidro em câmara lenta
        vx, vy = r.uniform(-160, -20), r.uniform(-30, 90)
        x = r.uniform(310, 490) + vx * t; y = r.uniform(180, 460) + vy * t
        s = r.uniform(6, 16); a = r.uniform(0, 6) + t * 2
        d.polygon([(x + s * math.cos(a), y + s * math.sin(a)), (x + s * math.cos(a + 2.3), y + s * math.sin(a + 2.3)),
                   (x + s * math.cos(a + 4.1), y + s * math.sin(a + 4.1))], fill=(200, 220, 226, 200))
    tmp = Image.new('RGBA', (300, 300), (0, 0, 0, 0))
    man(ImageDraw.Draw(tmp), 150, 260, 4.2, INK, hat=False, bandage=True, arm=1.4)
    tmp = tmp.rotate(min(1, t / 0.7) * 80, resample=Image.BICUBIC)
    im.alpha_composite(tmp, (240 - int(min(1, t / 0.7) * 60), 520 + int(min(1, t / 0.7) * 160)))
    return camera(im.convert('RGB'), t, dur, 1.1, 1.0)


def p2_followed(t, dur):
    im = grad((96, 88, 82), (170, 150, 122)).convert('RGBA'); d = ImageDraw.Draw(im)
    mushroom(d, 300, 720, 1.0, (150, 140, 128, 255), t * 0.3)
    frame = Image.new('RGBA', (W, H), (34, 28, 22, 255)); df = ImageDraw.Draw(frame)
    df.rectangle([110, 240, 430, 640], fill=(0, 0, 0, 0))
    for k in range(5):                                                             # vidro partido nas bordas
        df.polygon([(110 + k * 64, 240), (140 + k * 64, 240), (125 + k * 64, 270 + (k % 2) * 20)], fill=(34, 28, 22, 255))
    im.alpha_composite(frame)
    d = ImageDraw.Draw(im)
    r = random.Random(8)
    for k in range(6):                                                             # ligaduras a voar
        x = 200 + k * 40 + 60 * t; y = 760 - 40 * t + 20 * math.sin(t * 3 + k)
        d.line([(x, y), (x + 30, y - 10 + 10 * math.sin(t * 5 + k)), (x + 60, y + 4)], fill=BAND, width=6)
    return camera(im.convert('RGB'), t, dur, 1.3, 1.0)


def p2_house(t, dur):
    im = grad((110, 100, 90), (60, 50, 42)).convert('RGBA'); d = ImageDraw.Draw(im)
    im.alpha_composite(L['smoke'].crop((int(t * 10), 0, int(t * 10) + W, H)))
    d.rectangle([0, 740, W, H], fill=(46, 38, 30, 255))
    d.polygon([(60, 740), (60, 470), (250, 360), (330, 420), (300, 470), (360, 520), (360, 740)], fill=INK)   # casa meio desfeita
    d.line([(360, 520), (470, 600)], fill=INK, width=10); d.line([(380, 560), (440, 740)], fill=INK, width=8)
    d.rectangle([150, 560, 230, 740], fill=(26, 22, 18, 255))
    # berço vazio
    d.rectangle([380, 680, 500, 700], fill=(90, 70, 48, 255))
    for k in range(7):
        d.line([(382 + k * 19, 640), (382 + k * 19, 700)], fill=(90, 70, 48), width=3)
    d.line([(380, 640), (500, 640)], fill=(90, 70, 48), width=4)
    man(d, 120, 860, 3.8, INK, hat=False, bandage=True, walk=t * 6)
    im = camera(im.convert('RGB'), t, dur, 1.0, 1.08)
    return im.transform(im.size, Image.AFFINE, (1, 0, 3 * math.sin(t * 5), 0, 1, 3 * math.sin(t * 4.3)), Image.BICUBIC)


def p2_twist(t, dur):
    im = grad((90, 96, 86), (150, 140, 110)).convert('RGBA'); d = ImageDraw.Draw(im)
    d.polygon([(0, 260), (W, 360), (W, H), (0, H)], fill=(64, 60, 44, 255))       # encosta
    d.pieslice([120, 420, 420, 860], 180, 360, fill=(14, 12, 10, 255))            # boca do túnel
    d.rectangle([120, 640, 420, 860], fill=(14, 12, 10, 255))
    d.rectangle([0, 860, W, H], fill=(50, 44, 34, 255))
    lf = ease(t / (dur * 0.8))
    light = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(light).polygon([(120, 470), (420, 470), (360, 860), (180, 860)], fill=(250, 220, 160, int(90 * lf)))
    im.alpha_composite(light.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im)
    woman(d, 270, 850, 5.0, INK, baby=True)
    d.rounded_rectangle([318, 690, 344, 724], radius=4, fill=AMB + (255,))       # frasco de pomada
    d.rectangle([320, 682, 342, 692], fill=(70, 50, 30, 255))
    return camera(im.convert('RGB'), t, dur, 1.12, 1.0, dy=40)


def p2_payoff(t, dur):
    im = Image.new('RGBA', (W, H), (22, 18, 15, 255)); d = ImageDraw.Draw(im)
    d.line([(W / 2, 140), (W / 2, 820)], fill=(70, 58, 46), width=3)
    glow(im, 135, 480, 120, AMB, 40); glow(im, 405, 480, 120, AMB, 40)
    d.rounded_rectangle([95, 380, 175, 640], radius=30, fill=INK2)                # mão com ligaduras
    for k in range(4):
        d.rectangle([90, 450 + k * 36, 180, 470 + k * 36], fill=BAND)
    for k in range(4):
        d.rounded_rectangle([98 + k * 20, 330, 114 + k * 20, 400], radius=8, fill=INK2)
    d.rounded_rectangle([355, 440, 455, 600], radius=12, fill=AMB + (255,))      # frasco de pomada
    d.rectangle([362, 410, 448, 446], fill=(70, 50, 30, 255))
    d.rectangle([370, 490, 440, 550], fill=PAPER + (255,))
    d.text((135, 250), '1ST BOMB', font=F(40), fill=(230, 222, 204), anchor='mm')
    d.text((405, 250), '2ND BOMB', font=F(40), fill=AMB, anchor='mm')
    return camera(im.convert('RGB'), t, dur, 1.0, 1.06)


def p2_record(t, dur):
    im = Image.new('RGBA', (W, H), (30, 25, 21, 255)); d = ImageDraw.Draw(im)
    d.rectangle([80, 180, 460, 760], fill=PAPER + (255,))
    for k in range(9):
        d.line([(120, 330 + k * 40), (420 - (k % 3) * 40, 330 + k * 40)], fill=(160, 148, 126), width=4)
    d.text((W / 2, 240), 'OFFICIAL RECORD', font=F(38), fill=(60, 48, 38), anchor='mm')
    d.text((W / 2, 285), 'HIROSHIMA  ·  NAGASAKI', font=F(28), fill=(90, 74, 58), anchor='mm')
    if t > 0.8:                                                                    # carimbo a cair
        f = ease((t - 0.8) / 0.25); s = 2.2 - 1.2 * f
        st = Image.new('RGBA', (220, 120), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
        ds.rounded_rectangle([4, 4, 216, 116], radius=10, outline=(190, 50, 40, 255), width=8)
        ds.text((110, 60), '2009', font=F(70), fill=(190, 50, 40, 255), anchor='mm')
        st = st.resize((int(220 * s), int(120 * s))).rotate(-12, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(st, (int(300 - st.width / 2), int(530 - st.height / 2)))
    return camera(im.convert('RGB'), t, dur, 1.0, 1.1)


def p2_end(t, dur):
    im = grad((48, 50, 56), (20, 20, 24)).convert('RGBA'); d = ImageDraw.Draw(im)
    for k, x in enumerate((90, 160, 380, 450)):                                    # bandeiras genéricas
        d.line([(x, 260), (x, 520)], fill=(120, 110, 96), width=3)
        d.rectangle([x + 2, 262, x + 52, 296], fill=[(150, 60, 50), (60, 80, 120), (200, 180, 140), (70, 110, 80)][k] + (255,))
    glow(im, 270, 420, 200, (240, 210, 160), 50)
    d.rectangle([190, 560, 350, 760], fill=(56, 42, 30, 255))                     # púlpito
    man(d, 270, 960, 6.0, INK, hat=False)
    d.pieslice([270 - 42, 648, 270 + 42, 732], 180, 360, fill=(120, 118, 114, 255))  # cabelo grisalho (de costas)
    if t > dur - 6.5:
        a = int(255 * ease((t - (dur - 6.5)) / 1.2))
        tx = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dt = ImageDraw.Draw(tx)
        dt.text((W / 2, 150), 'TSUTOMU YAMAGUCHI', font=F(58), fill=(250, 244, 230, a), anchor='mm', stroke_width=3, stroke_fill=(20, 16, 13, a))
        dt.text((W / 2, 210), '1916 – 2010', font=F(40), fill=AMB + (a,), anchor='mm')
        im.alpha_composite(tx)
    im = camera(im.convert('RGB'), t, dur, 1.12, 1.0)
    fo = ease((t - (dur - 1.6)) / 1.6)
    return Image.blend(im, Image.new('RGB', (W, H), (0, 0, 0)), fo * 0.85) if fo > 0 else im


SCENES = {k: v for k, v in globals().items() if k[:3] in ('p1_', 'p2_') and callable(v)}
SCENES.update({f'{k[:2]}_{i:02d}_{k[3:]}': v for k, v in list(SCENES.items()) for i in range(1, 20)})   # nomes do script.json (p1_01_hook)
