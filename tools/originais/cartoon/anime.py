"""Motor 'anime' grátis (PIL, 2x supersampling): cenários pintados com luz quente, personagens com
contorno limpo, sombras cel (duas cores), olhos grandes com brilhos, efeitos anime (linhas de velocidade,
gota de suor, linhas de desânimo, impacto). Animação "on twos" como no anime."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageFont

W, H = 1080, 1920
SS = 2
OUT = (58, 38, 34)


def S(v):
    return int(round(v * SS))


def grad(w, h, top, bot):
    a = np.linspace(0, 1, h)[:, None, None]
    g = np.array(top, np.float32) * (1 - a) + np.array(bot, np.float32) * a
    return Image.fromarray(np.repeat(g, w, 1).astype(np.uint8))


class Layer:
    """Camada RGBA a 2x. Cada parte: preenchimento + sombra cel automática (lado oposto à luz) + contorno."""
    def __init__(self, w=W, h=H):
        self.w, self.h = w, h
        self.im = Image.new('RGBA', (S(w), S(h)), (0, 0, 0, 0))

    def part(self, shapes, fill, shade=None, k=9, outline=OUT, ow=3.2, light=(1, 1), alpha=255):
        xs, ys = [], []
        for sh in shapes:
            if sh[0] == 'p' or sh[0] == 'l':
                pad = sh[2] / 2 if sh[0] == 'l' else 0
                xs += [p[0] - pad for p in sh[1]] + [p[0] + pad for p in sh[1]]
                ys += [p[1] - pad for p in sh[1]] + [p[1] + pad for p in sh[1]]
            elif sh[0] == 'e':
                x0, y0, x1, y1 = sh[1]; xs += [x0, x1]; ys += [y0, y1]
        pad = max(14, k + 6, ow + 6)
        x0, y0, x1, y1 = min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad
        bw, bh = S(x1 - x0), S(y1 - y0)
        if bw <= 0 or bh <= 0: return
        m = Image.new('L', (bw, bh), 0); d = ImageDraw.Draw(m)
        T = lambda x, y: (S(x - x0), S(y - y0))
        for sh in shapes:
            if sh[0] == 'p':
                d.polygon([T(*p) for p in sh[1]], fill=255)
            elif sh[0] == 'e':
                a, b, c, e = sh[1]; d.ellipse([*T(a, b), *T(c, e)], fill=255)
            elif sh[0] == 'l':
                q = [T(*p) for p in sh[1]]; r = S(sh[2]) / 2
                d.line(q, fill=255, width=S(sh[2]), joint='curve')
                for x, y in (q[0], q[-1]):
                    d.ellipse([x - r, y - r, x + r, y + r], fill=255)
        box = (S(x0), S(y0))
        if alpha < 255:
            m2 = m.point(lambda v: v * alpha // 255)
        else:
            m2 = m
        self.im.paste(Image.new('RGBA', m.size, tuple(fill) + (255,)), box, m2)
        if shade is not None:
            off = ImageChops.offset(m, -S(k) * light[0], -S(k) * light[1])
            sm = ImageChops.subtract(m, off)
            self.im.paste(Image.new('RGBA', m.size, tuple(shade) + (255,)), box, sm)
        if outline is not None and ow > 0:
            n = S(ow); n += 1 - n % 2
            dil = m.filter(ImageFilter.MaxFilter(n))
            ol = ImageChops.subtract(dil, m)
            self.im.paste(Image.new('RGBA', m.size, tuple(outline) + (255,)), box, ol)

    def down(self):
        return self.im.resize((self.w, self.h), Image.LANCZOS)


def limb(a, b, c, w):
    return ('l', [a, b, c], w)


# ---------------- personagem (frente, meio corpo) ----------------
TOM = dict(skin=(250, 218, 196), skin_sh=(226, 178, 160), hair=(62, 42, 34), hair_hi=(120, 86, 64), hair_sh=(40, 26, 24),
           iris=(92, 60, 40), iris_lo=(170, 116, 70), style='tom', shirt=(250, 250, 246), shirt_sh=(196, 204, 226),
           tie=(170, 40, 48), tie_sh=(120, 26, 36), jacket=None, glasses=False, mustache=False)
BOSS = dict(TOM, hair=(196, 196, 200), hair_hi=(236, 236, 240), hair_sh=(150, 150, 160), iris=(60, 70, 90), iris_lo=(110, 130, 160),
            style='boss', jacket=(46, 56, 84), jacket_sh=(30, 36, 58), tie=(40, 90, 70), tie_sh=(26, 60, 46), glasses=True, mustache=True,
            skin=(244, 206, 182), skin_sh=(214, 166, 146))


def _sc(pts, hx, hy, s):
    return [(hx + x * s, hy + y * s) for x, y in pts]


def body(L, c, hx, hy, s, pose='hold', phase=0.0):
    P = lambda pts: _sc(pts, hx, hy, s)
    # pescoço
    L.part([('p', P([(-30, 70), (30, 70), (32, 160), (-32, 160)]))], c['skin'], c['skin_sh'], k=12 * s, light=(-1, 1))
    L.part([('p', P([(-128, 570), (128, 570), (142, 960), (-142, 960)]))], (52, 56, 76), (34, 36, 52), k=14 * s)  # calças
    L.part([('l', P([(0, 600), (0, 960)]), 3 * s)], (34, 36, 52), None, outline=None)
    torso = P([(-44, 140), (44, 140), (132, 186), (152, 300), (130, 580), (-130, 580), (-152, 300), (-132, 186)])
    if c['jacket']:
        L.part([('p', torso)], c['jacket'], c['jacket_sh'], k=16 * s)
        L.part([('p', P([(-44, 140), (44, 140), (30, 420), (-30, 420)]))], c['shirt'], c['shirt_sh'], k=6 * s)
        for sg in (-1, 1):  # lapelas
            L.part([('p', P([(sg * 44, 140), (sg * 70, 170), (sg * 34, 430), (sg * 22, 300)]))], c['jacket'], c['jacket_sh'], k=5 * s)
    else:
        L.part([('p', torso)], c['shirt'], c['shirt_sh'], k=16 * s)
        L.part([('l', P([(0, 300), (0, 560)]), 3 * s)], c['shirt_sh'], None, outline=None)
    L.part([('p', P([(-132, 560), (132, 560), (132, 596), (-132, 596)]))], (60, 40, 32), (40, 26, 22), k=4 * s)  # cinto
    L.part([('p', P([(-18, 562), (18, 562), (18, 594), (-18, 594)]))], (220, 190, 110), None, ow=2)
    for sg in (-1, 1):  # colarinho
        L.part([('p', P([(0, 150), (sg * 48, 132), (sg * 56, 186), (sg * 10, 196)]))], c['shirt'], c['shirt_sh'], k=4 * s)
    L.part([('p', P([(-14, 176), (14, 176), (24, 420), (0, 450), (-24, 420)]))], c['tie'], c['tie_sh'], k=6 * s)
    L.part([('p', P([(-16, 160), (16, 160), (12, 192), (-12, 192)]))], c['tie'], c['tie_sh'], k=3 * s)
    sleeve = c['jacket'] or c['shirt']; sleeve_sh = c.get('jacket_sh') if c['jacket'] else c['shirt_sh']
    arms = []
    if pose == 'hold':
        arms = [((-132, 200), (-158, 400), (-70, 440)), ((132, 200), (158, 400), (70, 440))]
    elif pose == 'run':
        sw = math.sin(phase)
        arms = [((-132, 200), (-200, 330 - 60 * sw), (-150, 230 - 120 * sw)), ((132, 200), (200, 330 + 60 * sw), (150, 230 + 120 * sw))]
    elif pose == 'slam':
        arms = [((-132, 200), (-150, 380), (-80, 520)), ((132, 200), (150, 380), (80, 520))]
    elif pose == 'up':
        arms = [((-132, 200), (-210, 250), (-180, 70)), ((132, 200), (210, 250), (180, 70))]
    elif pose == 'desk':
        arms = [((-132, 200), (-170, 420), (-60, 520)), ((132, 200), (170, 420), (60, 520))]
    elif pose == 'down':
        arms = [((-132, 200), (-160, 420), (-150, 620)), ((132, 200), (160, 420), (150, 620))]
    if pose == 'hold':  # pilha de papéis à frente do peito
        L.part([('p', P([(-120, 360), (120, 360), (124, 450), (-124, 450)]))], (252, 252, 248), (214, 218, 230), k=8 * s)
        for k2 in range(5):
            L.part([('l', P([(-110, 372 + k2 * 16), (110, 372 + k2 * 16)]), 1.6 * s)], (200, 204, 216), None, outline=None)
    for a, b, h in arms:
        L.part([limb(*P([a, b, h]), 60 * s)], sleeve, sleeve_sh, k=10 * s)
        hx2, hy2 = P([h])[0]
        L.part([('e', (hx2 - 30 * s, hy2 - 28 * s, hx2 + 30 * s, hy2 + 28 * s))], c['skin'], c['skin_sh'], k=8 * s)


def head(L, c, hx, hy, s, ex):
    P = lambda pts: _sc(pts, hx, hy, s)
    look = ex.get('look', 0)
    # cabelo de trás
    if c['style'] == 'tom':
        L.part([('e', (hx - 104 * s, hy - 150 * s, hx + 104 * s, hy + 50 * s))], c['hair'], c['hair_sh'], k=10 * s)
    for sg in (-1, 1):  # orelhas
        ex0 = hx + sg * 84 * s
        L.part([('e', (ex0 - 15 * s, hy - 18 * s, ex0 + 15 * s, hy + 30 * s))], c['skin'], c['skin_sh'], k=5 * s)
    face = P([(-82, -80), (-84, 0), (-72, 52), (-42, 92), (0, 110), (42, 92), (72, 52), (84, 0), (82, -80), (60, -118), (0, -132), (-60, -118)])
    L.part([('p', face)], c['skin'], c['skin_sh'], k=12 * s, light=(-1, 1))
    # sombra do cabelo na testa (cel)
    if c['style'] == 'tom':
        L.part([('p', P([(-80, -40), (80, -40), (76, -6), (50, 4), (20, -12), (-10, 6), (-40, -10), (-78, 8)]))], c['skin_sh'], None, outline=None)
    # rubor
    for sg in (-1, 1):
        bx, by = hx + sg * 50 * s, hy + 56 * s
        L.part([('e', (bx - 20 * s, by - 8 * s, bx + 20 * s, by + 8 * s))], (244, 150, 150), None, outline=None, alpha=120)
    # olhos
    ey = hy + 16 * s
    for sg in (-1, 1):
        ex1 = hx + sg * 40 * s
        if ex.get('eyes') == 'closed':
            L.part([('l', [(ex1 - 24 * s, ey), (ex1, ey + 8 * s), (ex1 + 24 * s, ey)], 5 * s)], OUT, None, outline=None)
            continue
        big = 1.18 if ex.get('eyes') in ('wide', 'white') else 1.0
        L.part([('e', (ex1 - 25 * s * big, ey - 28 * s * big, ex1 + 25 * s * big, ey + 28 * s * big))], (255, 255, 255), (226, 230, 244), k=6 * s, ow=1.6)
        if ex.get('eyes') == 'white':
            L.part([('e', (ex1 - 4 * s, ey - 4 * s, ex1 + 4 * s, ey + 4 * s))], OUT, None, outline=None)
        else:
            ir = 0.8 if ex.get('eyes') == 'wide' else 1.0
            ix = ex1 + look * 8 * s
            L.part([('e', (ix - 18 * s * ir, ey - 24 * s * ir, ix + 18 * s * ir, ey + 26 * s * ir))], c['iris'], None, outline=None)
            L.part([('e', (ix - 13 * s * ir, ey + 2 * s, ix + 13 * s * ir, ey + 22 * s * ir))], c['iris_lo'], None, outline=None)
            L.part([('e', (ix - 8 * s * ir, ey - 10 * s * ir, ix + 8 * s * ir, ey + 10 * s * ir))], (30, 20, 22), None, outline=None)
            L.part([('e', (ix + 2 * s, ey - 16 * s, ix + 14 * s, ey - 4 * s))], (255, 255, 255), None, outline=None)
            L.part([('e', (ix - 11 * s, ey + 8 * s, ix - 4 * s, ey + 15 * s))], (255, 255, 255), None, outline=None)
        # pestana superior grossa (estilo anime)
        L.part([('l', [(ex1 - sg * 30 * s, ey - 12 * s), (ex1 - sg * 12 * s, ey - 28 * s * big), (ex1 + sg * 14 * s, ey - 29 * s * big), (ex1 + sg * 32 * s, ey - 16 * s)], 7 * s)], (40, 26, 26), None, outline=None)
        L.part([('l', [(ex1 + sg * 30 * s, ey - 16 * s), (ex1 + sg * 40 * s, ey - 22 * s)], 4 * s)], (40, 26, 26), None, outline=None)
        # sobrancelha
        br = ex.get('brows', 'normal')
        inner = {'normal': 0, 'worried': -12, 'angry': 12}[br]
        L.part([('l', [(ex1 - sg * 26 * s, hy - 40 * s - inner * s), (ex1 + sg * 22 * s, hy - 46 * s)], 5 * s)], c['hair_sh'] if c['style'] == 'tom' else (120, 120, 130), None, outline=None)
    # nariz
    L.part([('l', [(hx - 2 * s, hy + 50 * s), (hx + 4 * s, hy + 60 * s)], 3 * s)], c['skin_sh'], None, outline=None)
    # boca
    mo = ex.get('mouth', 'smile'); my = hy + 82 * s
    if mo == 'smile':
        L.part([('l', [(hx - 18 * s, my - 4 * s), (hx, my + 4 * s), (hx + 18 * s, my - 4 * s)], 3.5 * s)], OUT, None, outline=None)
    elif mo == 'flat':
        L.part([('l', [(hx - 14 * s, my), (hx + 14 * s, my)], 3.5 * s)], OUT, None, outline=None)
    elif mo == 'frown':
        L.part([('l', [(hx - 16 * s, my + 4 * s), (hx, my - 3 * s), (hx + 16 * s, my + 4 * s)], 3.5 * s)], OUT, None, outline=None)
    else:
        o = {'open': (14, 10), 'shock': (14, 22), 'pant': (22, 16)}[mo]
        L.part([('e', (hx - o[0] * s, my - o[1] * s * 0.6, hx + o[0] * s, my + o[1] * s))], (120, 40, 50), None, ow=2.4)
        L.part([('e', (hx - o[0] * 0.6 * s, my + o[1] * 0.3 * s, hx + o[0] * 0.6 * s, my + o[1] * s))], (230, 120, 120), None, outline=None)
    if c['mustache']:
        L.part([('p', P([(-34, 70), (0, 62), (34, 70), (28, 80), (0, 74), (-28, 80)]))], c['hair'], c['hair_sh'], k=3 * s, ow=2.4)
    # cabelo da frente
    if c['style'] == 'tom':
        top = [(math.cos(a) * 106, -60 + math.sin(a) * 92) for a in np.linspace(math.pi * 1.0, math.pi * 2.0, 18)]
        fr = [(106, -50), (100, 30), (84, -8), (70, 16), (52, -28), (30, 18), (6, -34), (-20, 16), (-44, -30), (-66, 12), (-82, -14), (-100, 30), (-106, -50)]
        L.part([('p', P(top + fr))], c['hair'], c['hair_sh'], k=10 * s, light=(-1, 1))
        hi = [(math.cos(a) * 70, -66 + math.sin(a) * 60) for a in np.linspace(math.pi * 1.15, math.pi * 1.45, 6)]
        L.part([('l', P(hi), 10 * s)], c['hair_hi'], None, outline=None)
    else:  # careca com cabelo grisalho dos lados
        for sg in (-1, 1):
            L.part([('e', P([(sg * 92 - 20, -60)])[0] + P([(sg * 92 + 20, 20)])[0])], c['hair'], c['hair_sh'], k=6 * s)
        L.part([('l', P([(-30, -110), (0, -118), (30, -110)]), 6 * s)], (255, 236, 220), None, outline=None)  # brilho da careca
    if c['glasses']:
        for sg in (-1, 1):
            gx = hx + sg * 40 * s
            L.part([('p', [(gx - 34 * s, ey - 26 * s), (gx + 34 * s, ey - 26 * s), (gx + 30 * s, ey + 24 * s), (gx - 30 * s, ey + 24 * s)])], (220, 235, 250), None, outline=(40, 40, 50), ow=4, alpha=60)
        L.part([('l', [(hx - 6 * s, ey - 14 * s), (hx + 6 * s, ey - 14 * s)], 4 * s)], (40, 40, 50), None, outline=None)
    if ex.get('gloom'):
        for k in range(7):
            gx = hx + (-60 + k * 20) * s
            L.part([('l', [(gx, hy - 110 * s), (gx, hy - (20 + (k % 3) * 18) * s)], 4 * s)], (110, 100, 200), None, outline=None, alpha=170)
    if ex.get('sweat'):
        sx, sy = hx + 96 * s, hy - 40 * s + ex.get('sweat_dy', 0) * s
        L.part([('p', [(sx, sy - 30 * s), (sx + 14 * s, sy), (sx + 10 * s, sy + 12 * s), (sx - 10 * s, sy + 12 * s), (sx - 14 * s, sy)])], (170, 220, 255), (120, 180, 240), k=4 * s, outline=(60, 110, 170), ow=2.4)


def character(c, hx, hy, s, ex, pose='hold', phase=0.0, lean=0.0):
    L = Layer()
    body(L, c, hx, hy, s, pose, phase)
    head(L, c, hx, hy, s, ex)
    im = L.im
    if lean:
        im = im.rotate(lean, resample=Image.BICUBIC, center=(S(hx), S(hy + 500 * s)))
    return im.resize((W, H), Image.LANCZOS)


# ---------------- cenários pintados ----------------
def _glow(base, cx, cy, r, col, a):
    g = Image.new('L', base.size, 0)
    ImageDraw.Draw(g).ellipse([cx - r, cy - r, cx + r, cy + r], fill=int(255 * a))
    g = g.filter(ImageFilter.GaussianBlur(r * 0.45))
    base.paste(Image.new('RGB', base.size, col), (0, 0), g)


def _finish(im, blur=1.2, vig=0.35, warm=True):
    im = im.filter(ImageFilter.GaussianBlur(blur))
    a = np.asarray(im).astype(np.float32)
    yy, xx = np.mgrid[0:im.height, 0:im.width]
    v = ((xx - im.width / 2) / (im.width * 0.75)) ** 2 + ((yy - im.height / 2) / (im.height * 0.75)) ** 2
    a *= (1 - vig * np.clip(v, 0, 1))[..., None]
    rng = np.random.default_rng(3)
    a += rng.normal(0, 2.2, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def floor_planks(im, y0, top, bot, vpx=540):
    d = ImageDraw.Draw(im)
    im.paste(grad(im.width, im.height - y0, top, bot), (0, y0))
    for k in range(-14, 15):
        xb = vpx + k * 150
        xt = vpx + (xb - vpx) * 0.35
        d.line([(xt, y0), (xb, im.height)], fill=tuple(int(v * 0.82) for v in bot), width=3)
    for k, y in enumerate([y0 + 60, y0 + 170, y0 + 330, y0 + 560]):
        d.line([(0, y), (im.width, y)], fill=tuple(int(v * 0.86) for v in bot), width=2)


def bg_corridor():
    im = grad(W, H, (244, 230, 200), (230, 208, 170)); d = ImageDraw.Draw(im)
    for x in range(0, W, 180):
        d.line([(x, 0), (x, 1080)], fill=(232, 214, 182), width=3)
    d.rectangle([0, 1080, W, 1290], fill=(206, 176, 136)); d.rectangle([0, 1070, W, 1092], fill=(176, 136, 96))
    floor_planks(im, 1290, (206, 160, 108), (150, 102, 64))
    d = ImageDraw.Draw(im)
    # janela à esquerda com céu
    d.rectangle([40, 230, 380, 900], fill=(250, 246, 236)); im.paste(grad(300, 300, (150, 200, 240), (230, 236, 232)), (60, 250))
    im.paste(grad(300, 330, (230, 236, 232), (212, 228, 220)), (60, 550))
    d.line([(210, 250), (210, 880)], fill=(250, 246, 236), width=14); d.line([(60, 560), (360, 560)], fill=(250, 246, 236), width=14)
    d.polygon([(60, 760), (150, 640), (250, 720), (360, 650), (360, 880), (60, 880)], fill=(150, 186, 140))
    # quadro
    d.rectangle([600, 400, 930, 650], fill=(150, 110, 70)); im.paste(grad(290, 210, (170, 210, 236), (236, 228, 200)), (620, 420))
    d.polygon([(620, 560), (720, 500), (800, 540), (910, 480), (910, 630), (620, 630)], fill=(120, 160, 120))
    # candeeiros de parede com brilho
    for lx in (520, 1010):
        _glow(im, lx, 360, 140, (255, 230, 170), 0.55)
        d = ImageDraw.Draw(im); d.polygon([(lx - 26, 330), (lx + 26, 330), (lx + 18, 390), (lx - 18, 390)], fill=(250, 226, 170))
        d.rectangle([lx - 4, 390, lx + 4, 430], fill=(150, 110, 70))
    # feixe de luz da janela
    sh = Image.new('L', im.size, 0)
    ImageDraw.Draw(sh).polygon([(380, 230), (380, 900), (860, 1920), (1080, 1920), (1080, 1420)], fill=70)
    im.paste(Image.new('RGB', im.size, (255, 244, 214)), (0, 0), sh.filter(ImageFilter.GaussianBlur(40)))
    # planta
    d = ImageDraw.Draw(im)
    for k, (a, l) in enumerate([(-60, 230), (-30, 280), (0, 300), (30, 270), (60, 220), (-80, 170), (80, 180)]):
        ang = math.radians(a - 90); x2, y2 = 150 + math.cos(ang) * l, 1520 + math.sin(ang) * l
        px, py = -math.sin(ang) * 34, math.cos(ang) * 34
        col = (70, 130, 80) if k % 2 else (96, 156, 96)
        d.polygon([(150, 1520), ((150 + x2) / 2 + px, (1520 + y2) / 2 + py), (x2, y2), ((150 + x2) / 2 - px, (1520 + y2) / 2 - py)], fill=col)
    d.polygon([(70, 1500), (230, 1500), (210, 1700), (90, 1700)], fill=(186, 104, 70)); d.rectangle([62, 1486, 238, 1514], fill=(200, 118, 80))
    return _finish(im)


def bg_boss(cal=True):
    im = grad(W, H, (232, 222, 200), (214, 198, 170)); d = ImageDraw.Draw(im)
    # janelão com cidade
    d.rectangle([90, 200, 700, 1000], fill=(246, 240, 228)); im.paste(grad(570, 760, (130, 186, 236), (226, 232, 236)), (110, 220))
    d = ImageDraw.Draw(im); rnd = random.Random(4)
    for k in range(9):
        bx = 110 + k * 66; bh = rnd.randint(240, 560)
        d.rectangle([bx, 980 - bh, bx + 60, 980], fill=(140 + k % 3 * 10, 160 + k % 2 * 12, 190))
        for wy in range(980 - bh + 20, 960, 40):
            for wx in (bx + 10, bx + 34):
                d.rectangle([wx, wy, wx + 14, wy + 20], fill=(210, 226, 240))
    d.line([(395, 220), (395, 980)], fill=(246, 240, 228), width=16)
    # calendário (só aparece na revelação) / certificado nas outras cenas
    if not cal:
        d.rectangle([770, 340, 990, 560], fill=(150, 110, 70)); d.rectangle([790, 360, 970, 540], fill=(246, 238, 214))
        for yy in range(400, 520, 26): d.line([(815, yy), (945, yy)], fill=(180, 160, 130), width=5)
    if cal:
        d.rectangle([760, 330, 1000, 590], fill=(252, 252, 248), outline=(120, 100, 80), width=4)
        d.rectangle([760, 330, 1000, 410], fill=(206, 50, 56))
    f = ImageFont.truetype('/home/user/beetingapp/tools/pipeline/brand/fonts/Anton.ttf', 52)
    f2 = ImageFont.truetype('/home/user/beetingapp/tools/pipeline/brand/fonts/Anton.ttf', 130)
    if cal:
        tw = d.textlength('SATURDAY', font=f); d.text((880 - tw / 2, 336), 'SATURDAY', font=f, fill=(255, 255, 255))
        tw = d.textlength('14', font=f2); d.text((880 - tw / 2, 410), '14', font=f2, fill=(50, 40, 40))
    _glow(im, 880, 260, 120, (255, 232, 180), 0.4)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 1180, W, 1260], fill=(190, 160, 120)); d.rectangle([0, 1172, W, 1190], fill=(160, 120, 84))
    floor_planks(im, 1260, (176, 130, 90), (120, 84, 56))
    sh = Image.new('L', im.size, 0)
    ImageDraw.Draw(sh).polygon([(110, 220), (680, 220), (1080, 1200), (1080, 1920), (300, 1920)], fill=40)
    im.paste(Image.new('RGB', im.size, (255, 246, 220)), (0, 0), sh.filter(ImageFilter.GaussianBlur(60)))
    return _finish(im)


def desk_fg(y=1330, papers=False):
    L = Layer()
    L.part([('p', [(-20, y), (W + 20, y), (W + 20, y + 70), (-20, y + 70)])], (130, 86, 58), (96, 62, 42), k=10)
    L.part([('p', [(-20, y + 70), (W + 20, y + 70), (W + 20, H + 20), (-20, H + 20)])], (104, 68, 46), (80, 52, 36), k=14)
    L.part([('l', [(60, y + 230), (W - 60, y + 230)], 4)], (88, 58, 40), None, outline=None)
    if papers:
        L.part([('p', [(330, y - 26), (620, y - 26), (640, y + 30), (310, y + 30)])], (252, 252, 248), (214, 218, 230), k=6)
    return L.down()


def speed_lines(seed, col_bg=(40, 60, 120), col=(235, 244, 255), cx=540, cy=820):
    rnd = random.Random(seed)
    im = Image.new('RGB', (W, H), col_bg)
    _glow(im, cx, cy, 520, (90, 120, 200), 0.9)
    d = ImageDraw.Draw(im)
    for k in range(90):
        a = rnd.uniform(0, math.tau); w = rnd.uniform(0.004, 0.018); r0 = rnd.uniform(330, 520); r1 = 2400
        pts = [(cx + math.cos(a) * r0, cy + math.sin(a) * r0), (cx + math.cos(a - w) * r1, cy + math.sin(a - w) * r1), (cx + math.cos(a + w) * r1, cy + math.sin(a + w) * r1)]
        d.polygon(pts, fill=col)
    return im.filter(ImageFilter.GaussianBlur(0.8))


def impact(seed):
    rnd = random.Random(seed)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx, cy = 480, 1310
    for k in range(26):
        a = rnd.uniform(math.pi, math.tau); l = rnd.uniform(200, 520)
        d.polygon([(cx, cy), (cx + math.cos(a - 0.04) * l, cy + math.sin(a - 0.04) * l), (cx + math.cos(a + 0.04) * l, cy + math.sin(a + 0.04) * l)], fill=(255, 250, 220, 230))
    return im


def camera(im, z, fx=0.5, fy=0.5, dx=0, dy=0):
    if z <= 1.001 and not dx and not dy:
        return im
    w, h = im.width / z, im.height / z
    x0 = min(max(0, fx * im.width - w / 2 + dx), im.width - w); y0 = min(max(0, fy * im.height - h / 2 + dy), im.height - h)
    return im.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((W, H), Image.LANCZOS)
