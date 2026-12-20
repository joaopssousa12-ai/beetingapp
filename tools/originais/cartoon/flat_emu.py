"""Teste estilo FLAT VECTOR (explainer: cores planas, sem contornos, céu em gradiente, personagens simples).
História real e caricata: a Guerra dos Emus (1932). Estrutura de 4 passos. Só narrador (voz 14a).
Fontes: National Geographic, Scientific American, Wikipedia "Emu War".
Uso: python3 flat_emu.py OUT_DIR [frames]"""
import os, sys, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cartoon import FPS, FONTS, build_voice, caption_chunks

W, H, SS = 1080, 1920, 2
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
V = dict(voice='am_echo', speed=1.3, lang='en-gb')
LINES = [
    dict(V, text="In 1932, Australia went to war. Against birds.", scene='title', gap=0.4),
    dict(V, text="Twenty thousand emus were eating the wheat farms of Western Australia, and the farmers were desperate.", scene='farm', gap=0.3),
    dict(V, text="So the army sent Major Meredith, two machine guns, and ten thousand bullets.", scene='army', gap=0.3),
    dict(V, text="It should have taken a day.", scene='army2', gap=0.45),
    dict(V, text="But the emus split into tiny groups. In the first ambush, the gun jammed.", scene='jam', gap=0.25),
    dict(V, text="They mounted a gun on a truck. The emus simply outran it.", scene='chase', gap=0.3),
    dict(V, text="After five weeks, the army had used almost every bullet. About ten for every emu.", scene='tally', gap=0.3),
    dict(V, text="They pulled out. The emus had won.", scene='won', gap=0.5),
    dict(V, text="So how did Australia finally beat them? Part two, tomorrow.", scene='end', gap=1.0),
]
tl, env, dur = build_voice(OUT, LINES)
caps = caption_chunks(tl)
NF = int(dur * FPS)

F_CAP = ImageFont.truetype(FONTS + 'ArchivoBlack-Regular.ttf', 76)
F_TAG = ImageFont.truetype(FONTS + 'Anton.ttf', 50)
F_BIG = ImageFont.truetype(FONTS + 'Anton.ttf', 150)
F_MID = ImageFont.truetype(FONTS + 'Anton.ttf', 96)
F_BUB = ImageFont.truetype(FONTS + 'ArchivoBlack-Regular.ttf', 64)

SKIN = (236, 170, 130); KHAKI = (200, 182, 140); KHAKI_D = (170, 150, 110); NAVY = (52, 60, 80)
EMU = (96, 84, 76); EMU_D = (70, 60, 54); EMU_NECK = (118, 132, 150); WHEAT = (236, 190, 90); WHEAT_D = (214, 162, 70)


class C:  # tela 2x com primitivas planas
    def __init__(self, im):
        self.im = im.resize((W * SS, H * SS)) if im.size == (W, H) else im
        self.d = ImageDraw.Draw(self.im)

    def e(self, cx, cy, rx, ry, col):
        self.d.ellipse([(cx - rx) * SS, (cy - ry) * SS, (cx + rx) * SS, (cy + ry) * SS], fill=col)

    def r(self, x0, y0, x1, y1, col, rad=0):
        self.d.rounded_rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS], radius=rad * SS, fill=col)

    def p(self, pts, col):
        self.d.polygon([(x * SS, y * SS) for x, y in pts], fill=col)

    def l(self, pts, col, w):
        q = [(x * SS, y * SS) for x, y in pts]
        self.d.line(q, fill=col, width=int(w * SS), joint='curve')
        for x, y in (q[0], q[-1]):
            rr = w * SS / 2; self.d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=col)

    def out(self):
        return self.im.resize((W, H), Image.LANCZOS)


def grad(top, bot, h=H):
    a = np.linspace(0, 1, h)[:, None, None]
    g = np.array(top, np.float32) * (1 - a) + np.array(bot, np.float32) * a
    return Image.fromarray(np.repeat(g, W, 1).astype(np.uint8))


def sky_land(sunset=True, horizon=1080, scroll=0.0):
    im = grad((246, 116, 92), (252, 200, 140)) if sunset else grad((140, 200, 236), (236, 238, 220))
    c = C(im)
    sx = 820 - scroll * 0.05
    for r, a in ((300, (252, 214, 150)), (210, (253, 226, 160)), (130, (254, 236, 170))):
        c.e(sx, horizon - 40, r, r, a)
    # colinas em camadas (parallax)
    for k, (col, amp, base, sp) in enumerate([((214, 130, 100), 60, horizon - 40, 0.15), ((186, 110, 86), 40, horizon, 0.35)]):
        pts = [(x, base - amp * (0.5 + 0.5 * math.sin((x + scroll * sp) / (260 - k * 60)))) for x in range(-20, W + 40, 40)]
        c.p(pts + [(W + 40, H), (-20, H)], col)
    c.r(-20, horizon, W + 20, H + 20, WHEAT)
    rnd = random.Random(2)
    for k in range(160):  # espigas
        x = (rnd.uniform(-60, W + 60) - scroll * 0.9) % (W + 120) - 60; y = rnd.uniform(horizon + 10, H)
        hh = 30 + (y - horizon) * 0.05
        c.l([(x, y), (x + 4, y - hh)], WHEAT_D, 4 + (y - horizon) * 0.004)
    return c


def emu(c, x, y, s=1.0, t=0.0, run=False, face=1, peck=0.0):
    ph = t * (14 if run else 4)
    # pernas
    for k in (0, 1):
        a = math.sin(ph + k * math.pi) * (0.6 if run else 0.15)
        kx, ky = x + face * (10 + 30 * a) * s, y + 70 * s
        fx, fy = kx - face * (20 * a) * s, y + 150 * s - max(0, math.sin(ph + k * math.pi)) * (20 if run else 0) * s
        c.l([(x + (k * 16 - 8) * s, y + 20 * s), (kx, ky), (fx, fy)], (150, 130, 110), 9 * s)
        c.l([(fx, fy), (fx + face * 22 * s, fy)], (150, 130, 110), 7 * s)
    # corpo
    c.e(x, y, 78 * s, 56 * s, EMU)
    c.p([(x - face * 70 * s, y - 20 * s), (x - face * 110 * s, y + 10 * s), (x - face * 66 * s, y + 30 * s)], EMU_D)
    c.e(x - 10 * face * s, y + 10 * s, 52 * s, 32 * s, EMU_D)
    # pescoço e cabeça
    bob = math.sin(ph * 0.5) * 6 * s
    hx = x + face * (60 + peck * 30) * s; hy = y - (120 - peck * 140) * s + bob
    c.l([(x + face * 40 * s, y - 20 * s), (x + face * 58 * s, y - 70 * s + peck * 60 * s), (hx, hy)], EMU_NECK, 22 * s)
    c.e(hx, hy, 22 * s, 18 * s, EMU_D)
    c.p([(hx + face * 16 * s, hy - 4 * s), (hx + face * 42 * s, hy + 2 * s), (hx + face * 16 * s, hy + 8 * s)], (60, 50, 40))
    c.e(hx + face * 6 * s, hy - 5 * s, 5 * s, 5 * s, (250, 240, 220)); c.e(hx + face * 7 * s, hy - 5 * s, 2.5 * s, 2.5 * s, (20, 20, 20))


def person(c, x, y, s=1.0, kind='soldier', face=1, mouth='flat', t=0.0, walk=False, arm_up=False):
    col = KHAKI if kind in ('soldier', 'major') else (70, 110, 170)
    ph = t * 8 if walk else 0
    for k in (-1, 1):  # pernas
        a = math.sin(ph + (k + 1) * 1.57) * (14 if walk else 0)
        c.r(x + k * 22 * s - 14 * s + a * s, y + 150 * s, x + k * 22 * s + 14 * s + a * s, y + 290 * s, NAVY if kind != 'farmer' else (60, 90, 150), 8 * s)
        c.r(x + k * 22 * s - 18 * s + a * s, y + 280 * s, x + k * 22 * s + 22 * s + a * s, y + 300 * s, (40, 34, 30), 6 * s)
    c.r(x - 52 * s, y, x + 52 * s, y + 170 * s, col, 26 * s)
    if kind == 'farmer':
        c.r(x - 40 * s, y + 40 * s, x + 40 * s, y + 170 * s, (60, 90, 150), 12 * s)
    else:
        c.r(x - 52 * s, y + 140 * s, x + 52 * s, y + 156 * s, (90, 70, 50))
        c.r(x - 30 * s, y + 30 * s, x - 10 * s, y + 46 * s, KHAKI_D, 3 * s); c.r(x + 10 * s, y + 30 * s, x + 30 * s, y + 46 * s, KHAKI_D, 3 * s)
    for k in (-1, 1):  # braços
        if arm_up and k == face:
            c.l([(x + k * 46 * s, y + 20 * s), (x + k * 90 * s, y - 40 * s), (x + k * 96 * s, y - 100 * s)], col, 26 * s)
            c.e(x + k * 96 * s, y - 108 * s, 15 * s, 15 * s, SKIN)
        else:
            sw = math.sin(ph + k) * (10 if walk else 0)
            c.l([(x + k * 50 * s, y + 20 * s), (x + k * 62 * s + sw * s, y + 140 * s)], col, 26 * s)
            c.e(x + k * 62 * s + sw * s, y + 150 * s, 15 * s, 15 * s, SKIN)
    # cabeça
    c.r(x - 12 * s, y - 20 * s, x + 12 * s, y + 6 * s, SKIN)
    c.e(x, y - 70 * s, 44 * s, 52 * s, SKIN)
    c.e(x - face * 40 * s, y - 66 * s, 9 * s, 13 * s, (220, 150, 112))
    c.e(x + face * 14 * s, y - 76 * s, 5 * s, 6 * s, (40, 30, 30)); c.e(x + face * 34 * s, y - 76 * s, 5 * s, 6 * s, (40, 30, 30))
    if kind == 'major':  # bigode
        c.p([(x + face * 6 * s, y - 52 * s), (x + face * 44 * s, y - 56 * s), (x + face * 40 * s, y - 46 * s), (x + face * 10 * s, y - 44 * s)], (110, 80, 60))
    if mouth == 'open':
        c.e(x + face * 24 * s, y - 42 * s, 9 * s, 9 * s, (120, 40, 40))
    elif mouth == 'smile':
        c.l([(x + face * 14 * s, y - 46 * s), (x + face * 26 * s, y - 40 * s), (x + face * 36 * s, y - 46 * s)], (90, 40, 40), 4 * s)
    else:
        c.l([(x + face * 16 * s, y - 42 * s), (x + face * 34 * s, y - 44 * s)], (90, 40, 40), 4 * s)
    # chapéu
    if kind in ('soldier', 'major'):  # chapéu australiano de aba
        c.e(x, y - 108 * s, 74 * s, 16 * s, (150, 126, 86))
        c.r(x - 44 * s, y - 150 * s, x + 44 * s, y - 106 * s, (150, 126, 86), 18 * s)
        c.p([(x - 44 * s, y - 114 * s), (x - 70 * s, y - 150 * s), (x - 30 * s, y - 124 * s)], (130, 108, 72))
        c.r(x - 44 * s, y - 122 * s, x + 44 * s, y - 112 * s, (110, 80, 50))
    else:  # chapéu de palha
        c.e(x, y - 110 * s, 80 * s, 16 * s, (232, 200, 120)); c.r(x - 40 * s, y - 146 * s, x + 40 * s, y - 108 * s, (232, 200, 120), 14 * s)
        c.r(x - 40 * s, y - 122 * s, x + 40 * s, y - 112 * s, (190, 60, 50))


def truck(c, x, y, s=1.0, t=0.0, gun=True, bounce=True):
    b = (abs(math.sin(t * 9)) * 10 if bounce else 0) * s
    y -= b
    c.r(x - 230 * s, y - 70 * s, x + 80 * s, y + 40 * s, (110, 130, 90), 10 * s)  # caixa
    c.r(x + 80 * s, y - 150 * s, x + 220 * s, y + 40 * s, (130, 150, 100), 24 * s)  # cabine
    c.r(x + 110 * s, y - 128 * s, x + 200 * s, y - 70 * s, (190, 220, 236), 10 * s)
    c.r(x + 200 * s, y - 30 * s, x + 270 * s, y + 40 * s, (130, 150, 100), 14 * s)
    for wx in (x - 150 * s, x + 170 * s):
        c.e(wx, y + 50 * s + b, 48 * s, 48 * s, (40, 40, 44)); c.e(wx, y + 50 * s + b, 20 * s, 20 * s, (150, 150, 156))
    if gun:  # Lewis gun montada
        c.l([(x - 110 * s, y - 70 * s), (x - 110 * s, y - 130 * s)], (60, 60, 64), 10 * s)
        c.l([(x - 180 * s, y - 140 * s), (x + 20 * s, y - 150 * s)], (60, 60, 64), 16 * s)
        c.e(x - 120 * s, y - 166 * s, 34 * s, 12 * s, (80, 80, 86))
        person(c, x - 170 * s, y - 250 * s, 0.75 * s, 'soldier', face=1, mouth='open')


def dust(c, x, y, t, n=6):
    rnd = random.Random(int(t * 10))
    for k in range(n):
        c.e(x - k * 40 - rnd.uniform(0, 30), y - rnd.uniform(0, 50), 30 + k * 8, 24 + k * 6, (236, 214, 170))


def bubble(c, x, y, txt, f=F_BUB, tail=(-1, 1)):
    tw = c.d.textlength(txt, font=f) / 1
    w, h = tw / SS + 70, f.size / SS * 0 + 110
    # (fonte é medida na tela 2x; reduzir)
    f2 = ImageFont.truetype(f.path, f.size * SS)
    tw = c.d.textlength(txt, font=f2) / SS
    w = tw + 70
    c.r(x - 6, y + 8, x + w - 6, y + h + 8, (0, 0, 0, 40) if False else (200, 190, 180), 26)
    c.r(x, y, x + w, y + h, (250, 250, 248), 26)
    c.p([(x + 50, y + h - 4), (x + 30 + tail[0] * 10, y + h + 60), (x + 100, y + h - 4)], (250, 250, 248))
    c.d.text(((x + 35) * SS, (y + 18) * SS), txt, font=f2, fill=(40, 36, 40))


def tag(d, txt, x, y, f, bg, fg=(25, 25, 25), pad=16):
    tw = d.textlength(txt, font=f)
    d.rounded_rectangle([x, y, x + tw + 2 * pad, y + f.size + 2 * pad - 6], radius=14, fill=bg)
    d.text((x + pad, y + pad - 8), txt, font=f, fill=fg)


def centered(d, txt, y, f, fill, stroke=8):
    tw = d.textlength(txt, font=f)
    d.text(((W - tw) / 2, y), txt, font=f, fill=fill, stroke_width=stroke, stroke_fill=(40, 30, 40))


def scene_at(t):
    cur = tl[0]
    for ln in tl:
        if t >= ln['start'] - 0.1: cur = ln
    return cur


def frame(i):
    held = (i // 2) * 2; t = held / FPS
    ln = scene_at(t); sc = ln['scene']; lt = t - ln['start']
    if sc == 'title':
        c = sky_land()
        for k in range(3):
            person(c, 170 + k * 120, 1000, 0.9, 'soldier', face=1, mouth='flat')
        if lt > 1.9:
            for k in range(4):
                emu(c, 640 + k * 110, 1180 + (k % 2) * 40, 0.75, t + k, face=-1)
        im = c.out(); d = ImageDraw.Draw(im)
        centered(d, 'THE GREAT', 230, F_MID, (255, 255, 255)); centered(d, 'EMU WAR', 330, F_BIG, (255, 214, 10))
        tag(d, 'WESTERN AUSTRALIA · 1932', 260, 530, F_TAG, (255, 255, 255))
    elif sc == 'farm':
        c = sky_land(sunset=False)
        for k in range(7):
            emu(c, 120 + k * 150, 1240 + (k % 3) * 70, 0.85, t + k * 0.7, face=1 if k % 2 else -1, peck=max(0, math.sin(t * 3 + k)) * 0.8)
        person(c, 860, 820, 1.1, 'farmer', face=-1, mouth='open', arm_up=lt > 1.5)
        im = c.out(); d = ImageDraw.Draw(im)
        n = int(min(1, lt / 2.0) * 20000)
        tag(d, f'{n:,} EMUS', 60, 200, F_BIG, (255, 214, 10))
    elif sc in ('army', 'army2'):
        c = sky_land(sunset=False)
        truck(c, 700, 1300, 1.0, t, gun=False, bounce=False)
        person(c, 240, 900, 1.25, 'major', face=1, mouth='smile' if sc == 'army2' else 'flat')
        for k in range(2):
            c.r(380 + k * 150, 1280, 500 + k * 150, 1360, (120, 100, 60), 8); c.r(380 + k * 150, 1300, 500 + k * 150, 1312, (90, 70, 40))
            c.l([(400 + k * 150, 1250), (500 + k * 150, 1240)], (60, 60, 64), 14)
        im = c.out(); d = ImageDraw.Draw(im)
        tag(d, 'MAJOR MEREDITH', 60, 200, F_TAG, (255, 255, 255))
        if sc == 'army' and lt > 2.0:
            tag(d, '2 MACHINE GUNS', 60, 300, F_MID, (255, 214, 10))
        if sc == 'army' and lt > 3.2 or sc == 'army2':
            tag(d, '10,000 BULLETS', 60, 440, F_MID, (255, 214, 10))
        if sc == 'army2':
            tag(d, 'DAY 1', 760, 200, F_MID, (230, 60, 60), fg=(255, 255, 255))
    elif sc == 'jam':
        c = sky_land()
        person(c, 240, 980, 1.1, 'soldier', face=1, mouth='open' if lt > 2.2 else 'flat')
        c.l([(300, 1110), (520, 1100)], (60, 60, 64), 18); c.e(330, 1080, 40, 14, (80, 80, 86))
        sc_x = min(1, lt / 2.0)
        for k in range(9):  # emus a dispersar em grupos pequenos
            ang = k * 0.7; r = 80 + 420 * sc_x * (0.5 + (k % 3) * 0.3)
            emu(c, 760 + math.cos(ang) * r * 0.6, 1260 + math.sin(ang) * r * 0.35, 0.6, t + k, run=sc_x < 1, face=1 if math.cos(ang) > 0 else -1)
        if lt > 2.2:
            bubble(c, 300, 760, 'CLICK… JAMMED!')
        im = c.out()
    elif sc == 'chase':
        scroll = lt * 900
        c = sky_land(scroll=scroll)
        for k in range(4):
            emu(c, 620 + k * 110 + math.sin(t * 2 + k) * 20, 1300 + (k % 2) * 60, 0.75, t * 1.4 + k, run=True, face=1)
        dust(c, 250, 1400, t)
        truck(c, 300, 1360, 0.9, t)
        for k in range(6):
            y = 1150 + k * 60; c.l([(40 + (k * 70 + held * 9) % 200, y), (160 + (k * 70 + held * 9) % 200, y)], (255, 240, 220), 5)
        if lt > 2.0:
            tag_txt = 'EMU TOP SPEED: 50 KM/H'
        else:
            tag_txt = None
        im = c.out(); d = ImageDraw.Draw(im)
        if tag_txt: tag(d, tag_txt, 60, 220, F_TAG, (255, 255, 255))
    elif sc == 'tally':
        c = sky_land(sunset=False)
        c.r(140, 420, 940, 1000, (70, 90, 80), 20); c.r(160, 440, 920, 980, (50, 70, 62), 14)
        person(c, 840, 1060, 1.0, 'major', face=-1, mouth='open')
        im = c.out(); d = ImageDraw.Draw(im)
        d.text((220, 470), 'BULLETS:  9,860', font=F_MID, fill=(240, 240, 230))
        if lt > 1.8:
            d.text((220, 610), 'EMUS:  986', font=F_MID, fill=(240, 240, 230))
        if lt > 3.2:
            d.text((220, 790), '= 10 PER EMU', font=F_MID, fill=(255, 214, 10))
    elif sc == 'won':
        c = sky_land()
        for k in range(3):  # soldados a ir embora
            person(c, 140 - lt * 60 + k * 110, 1050, 0.8, 'soldier', face=-1, t=t, walk=True)
        truck(c, 700, 1360, 1.0, t, gun=False, bounce=False)
        emu(c, 640, 1110, 0.8, t, face=1)  # emu em cima do camião
        c.l([(690, 1010), (690, 860)], (90, 70, 50), 6); c.p([(690, 860), (800, 890), (690, 920)], (255, 214, 10))
        for k in range(3):
            emu(c, 920 + k * 60, 1420 + k * 30, 0.6, t + k, face=-1)
        im = c.out(); d = ImageDraw.Draw(im)
        if lt > 1.2:
            centered(d, 'EMUS 1 · ARMY 0', 260, F_MID, (255, 214, 10))
    else:  # end
        c = C(grad((60, 50, 80), (30, 26, 44)))
        emu(c, 560, 1240, 1.9, t, face=-1)
        im = c.out(); d = ImageDraw.Draw(im)
        centered(d, 'HOW DID AUSTRALIA', 200, F_MID, (255, 255, 255)); centered(d, 'FINALLY BEAT THEM?', 310, F_MID, (255, 214, 10))
        if lt > 2.0: tag(d, 'PART 2 →', 760, 450, F_TAG, (255, 214, 10))
    d = ImageDraw.Draw(im)
    tag(d, 'TRUE STORY', W - 250, 40, F_TAG, (255, 214, 10))
    for a, b, txt, who in caps:
        if a <= t < b:
            f = F_CAP; tw = d.textlength(txt, font=f)
            if tw > 980: f = ImageFont.truetype(F_CAP.path, int(76 * 980 / tw)); tw = d.textlength(txt, font=f)
            d.text(((W - tw) / 2, 1560), txt, font=f, fill=(255, 255, 255), stroke_width=9, stroke_fill=(40, 30, 40))
            break
    return im


if __name__ == '__main__':
    only = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else None
    fd = os.path.join(OUT, 'frames'); os.makedirs(fd, exist_ok=True)
    last = None; lk = None
    for i in (only or range(NF)):
        k = i // 2
        if k != lk or only:
            last = frame(i); lk = k
        last.save(os.path.join(fd, 'f_%05d.png' % i))
    print('frames', NF, 'dur', round(dur, 2), [(l['scene'], l['start']) for l in tl])
