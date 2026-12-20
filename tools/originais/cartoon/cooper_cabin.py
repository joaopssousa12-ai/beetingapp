"""Teste: D. B. Cooper no estilo cartoon (cena da cabine). Uso: python3 cooper_cabin.py OUT_DIR"""
import math, os, subprocess, sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cartoon import *

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
LINES = [
    dict(who='narr', voice='am_echo', text="November 1971. A quiet man in a black suit hands the flight attendant a note.", gap=0.35),
    dict(who='cooper', voice='am_onyx', speed=1.05, text="Miss… you'd better look at that note.", gap=0.25),
    dict(who='cooper', voice='am_onyx', speed=1.05, text="I have a bomb.", gap=0.45),
    dict(who='flo', voice='af_sarah', speed=1.15, text="A bomb?!", gap=0.4),
    dict(who='narr', voice='am_echo', text="He wanted two hundred thousand dollars… and four parachutes.", gap=0.8),
]
tl, env, dur = build_voice(OUT, LINES)
caps = caption_chunks(tl)
NF = int(dur * FPS)

COOPER = dict(skin=(238, 196, 160), hair='slick', hair_col=(48, 38, 34), glasses=True, jacket=(38, 40, 48))
FLO = dict(skin=(230, 180, 140), hair='bun', hair_col=(70, 45, 30), lashes=True, eye=(80, 55, 35),
           dress=(32, 62, 112), hat=(32, 62, 112), trim=YEL)


def background():
    im = Image.new('RGB', (P(W), P(H)), (244, 236, 214)); pen = Pen(im)
    # tecto e bagageiros
    pen.rect(-20, -20, W + 20, 230, (226, 222, 210), ow=0)
    pen.rect(-20, 150, W + 20, 330, (214, 210, 198), r=30)
    for x in range(-40, W, 270):
        pen.line([(x + 250, 165), (x + 250, 320)], (170, 165, 155), 4)
        pen.rect(x + 100, 290, x + 190, 306, (190, 186, 175), r=6, ow=3)
    # janelas com noite e chuva
    for x in (60, 420, 780):
        pen.rect(x, 430, x + 170, 640, (232, 228, 216), r=60)
        pen.rect(x + 18, 448, x + 152, 622, (24, 36, 70), r=48, ow=3)
        r = random.Random(x)
        for _ in range(10):
            sx, sy = x + r.randint(30, 140), 460 + r.randint(0, 140)
            pen.line([(sx, sy), (sx - 6, sy + 22)], (120, 150, 200), 2)
    # parede inferior
    pen.rect(-20, 700, W + 20, 760, (226, 214, 190), ow=0)
    # chão
    pen.rect(-20, 1560, W + 20, H + 20, (150, 60, 50), ow=0)
    for y in range(1590, H, 46):
        pen.line([(0, y), (W, y)], (135, 52, 44), 3)
    return im


def seat(pen, x, y, w=330, h=520, col=(46, 120, 128)):
    pen.rect(x, y, x + w, y + h, col, r=40)
    pen.rect(x + 50, y - 70, x + w - 50, y + 30, (236, 236, 228), r=22)  # capa do encosto
    pen.rect(x - 10, y + h - 120, x + w + 10, y + h, tuple(int(c * 0.85) for c in col), r=30)


BG = background()
FONT_CAP = ImageFont.truetype(FONTS + 'ArchivoBlack-Regular.ttf', P(78))
F_LAB = ImageFont.truetype(FONTS + 'Anton.ttf', P(54))
F_SMALL = ImageFont.truetype(FONTS + 'Anton.ttf', P(34))
F_NUM = ImageFont.truetype(FONTS + 'Anton.ttf', P(72))


def speaking(t, who):
    for ln in tl:
        if ln['who'] == who and ln['start'] <= t <= ln['end']:
            return True
    return False


def frame(i):
    t = i / FPS
    im = BG.copy(); pen = Pen(im)
    e = float(env[min(i, len(env) - 1)])
    breathe = math.sin(t * 2.2) * 3
    t_bomb = tl[2]['start']; t_flo = tl[3]['start']
    # --- Cooper sentado (esquerda) ---
    cx, cy = 330, 820 + breathe
    seat(pen, cx - 170, 780)
    body_suit(pen, cx, cy + 125, 1.0, COOPER, None)
    st = dict(mouth=(e if speaking(t, 'cooper') else 0) * 0.9, blink=(t % 3.7) < 0.12, brow=0.6 if t > t_bomb else 0.2)
    face(pen, cx, cy, 1.0, st, COOPER)
    # braço direito: pousado na pasta
    pen.rect(cx - 150, 1230, cx + 150, 1420, (110, 66, 36), r=16)
    pen.rect(cx - 40, 1205, cx + 40, 1232, (80, 48, 26), r=10)
    arm(pen, (cx - 112, cy + 180), (cx - 150, cy + 340), (cx - 60, cy + 420), COOPER['jacket'], COOPER['skin'], 1.0)
    arm(pen, (cx + 112, cy + 180), (cx + 150, cy + 330), (cx + 60, cy + 420), COOPER['jacket'], COOPER['skin'], 1.0)
    # --- assistente de bordo (direita, de pé) ---
    fx, fy = 770, 640 + math.sin(t * 2.0 + 1) * 3
    shock = t >= t_flo - 0.15
    if shock:  # recua e treme
        fx += 18 + math.sin(t * 40) * 3 * max(0, 1 - (t - t_flo) * 1.5)
    body_dress(pen, fx, fy + 125, 1.0, FLO)
    stf = dict(mouth=(max(e, 0.25) if speaking(t, 'flo') else (0.35 if shock else 0)), blink=(t % 4.3) < 0.12 and not shock,
               shock=shock, brow=-0.8 if shock else 0, look=(-1, 0.6) if not shock else (-1, 0), smile=0.6 if t < tl[1]['start'] else 0)
    face(pen, fx, fy, 1.0, stf, FLO)
    # braço com o bilhete
    hand = (fx - 120, fy + 330) if not shock else (fx - 90, fy + 260)
    arm(pen, (fx - 95, fy + 175), (fx - 150, fy + 300), hand, FLO['dress'], FLO['skin'], 1.0)
    pen.d.polygon([(P(hand[0] - 70), P(hand[1] - 70)), (P(hand[0] + 10), P(hand[1] - 84)), (P(hand[0] + 22), P(hand[1] + 6)), (P(hand[0] - 58), P(hand[1] + 18))],
                  fill=(255, 252, 238), outline=OUTL, width=P(4))
    for k_ in range(3):
        y_ = hand[1] - 52 + k_ * 18
        pen.line([(hand[0] - 50, y_), (hand[0] - 4, y_ - 4)], (90, 90, 110), 3)
    arm(pen, (fx + 95, fy + 175), (fx + 130 if not shock else fx + 150, fy + 300 if not shock else fy + 200),
        (fx + 105, fy + 400) if not shock else (fx + 95, fy + 120), FLO['dress'], FLO['skin'], 1.0, hand_open=shock)
    # encosto da fila da frente (tapa as pernas do Cooper)
    seat(pen, -40, 1400, w=560, h=520, col=(40, 108, 116))
    # câmara: personagens grandes no ecrã (zoom base 1.3) + zoom lento + solavanco no susto
    z = 1.3 + 0.05 * t / max(1, NF / FPS)
    if t_flo - 0.1 <= t < t_flo + 0.4:
        z += 0.04
    big = im.resize((int(P(W) * z), int(P(H) * z)), Image.BILINEAR)
    ox = int((big.width - P(W)) * 0.5); oy = int((big.height - P(H)) * 0.42)
    im = big.crop((ox, oy, ox + P(W), oy + P(H))); pen = Pen(im)
    # --- overlays (marca Mic Drop) ---
    d = ImageDraw.Draw(im)
    t_r = tl[4]['start']
    if t >= t_r:
        k = min(1, (t - t_r) / 2.2)
        val = int(200000 * (1 - (1 - k) ** 3))
        pen.rect(34, 120, 470, 290, (12, 12, 14), r=16, ow=6, outline=YEL)
        d.text((P(58), P(132)), 'THE RANSOM', font=F_SMALL, fill=YEL)
        d.text((P(58), P(170)), '${:,}'.format(val), font=F_NUM, fill=(255, 255, 255))
    pen.rect(W - 330, 120, W - 34, 198, (12, 12, 14), r=10, ow=0)
    d.text((P(W - 312), P(124)), 'D. B. COOPER', font=F_LAB, fill=(255, 255, 255))
    pen.rect(W - 196, 206, W - 34, 280, YEL, r=10, ow=4)
    d.text((P(W - 178), P(210)), 'PART 1', font=F_LAB, fill=(12, 12, 14))
    for a, b, txt, who in caps:
        if a <= t < b:
            draw_caption(im, txt, FONT_CAP); break
    return im.resize((W, H), Image.LANCZOS)


if __name__ == '__main__':
    only = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else None
    fd = os.path.join(OUT, 'frames'); os.makedirs(fd, exist_ok=True)
    for i in (only or range(NF)):
        frame(i).save(os.path.join(fd, 'f_%05d.png' % i))
    print('frames', NF, 'dur', round(dur, 2), [ (l['who'], l['start'], l['end']) for l in tl])
