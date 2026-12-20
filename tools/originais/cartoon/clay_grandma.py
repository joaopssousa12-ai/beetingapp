"""Teste C — estilo PLASTICINA (claymation, stop-motion 12 fps). Comédia absurda: a avó que encomendou UM rolo.
Uso: python3 clay_grandma.py OUT_DIR [frames]"""
import math, os, sys, random
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cartoon import W, H, FPS, FONTS, build_voice, caption_chunks
from clay import Clay

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
LINES = [
    dict(who='narr', voice='bm_fable', speed=1.15, text="Grandma Joan only wanted one toilet roll.", scene='laptop', gap=0.25),
    dict(who='gran', voice='bf_lily', speed=1.05, text="Just the one, dear. Click!", scene='laptop', gap=0.25),
    dict(who='narr', voice='bm_fable', speed=1.15, text="She didn't notice her elbow on the keyboard.", scene='laptop2', gap=0.35),
    dict(who='van', voice='bm_daniel', speed=1.1, text="Delivery for Joan… all ten thousand of them.", scene='door', gap=0.35),
    dict(who='narr', voice='bm_fable', speed=1.15, text="By Friday, you couldn't find the sofa.", scene='flood', gap=0.3),
    dict(who='narr', voice='bm_fable', speed=1.15, text="The whole street came round. The local news turned up.", scene='street', gap=0.2),
    dict(who='gran', voice='bf_lily', speed=1.05, text="Help yourselves, loves!", scene='street', gap=0.45),
    dict(who='narr', voice='bm_fable', speed=1.15, text="This morning… she ordered one teabag.", scene='end', gap=1.2),
]
tl, env, dur = build_voice(OUT, LINES)
caps = caption_chunks(tl)
NF = int(dur * FPS)
# buzina do camião no fim (sintetizada)
v, sr = sf.read(os.path.join(OUT, 'voice.wav')); t0 = tl[-1]['end'] + 0.25; n = int(sr * 0.9); tt = np.arange(n) / sr
horn = 0.28 * (np.sign(np.sin(2 * np.pi * 233 * tt)) + np.sign(np.sin(2 * np.pi * 294 * tt))) * np.minimum(1, tt * 30) * np.minimum(1, (0.9 - tt) * 8)
i0 = int(t0 * sr); seg = v[i0:i0 + n]; v[i0:i0 + len(seg)] += horn[:len(seg)]; sf.write(os.path.join(OUT, 'voice.wav'), np.clip(v, -1, 1), sr)

F_CAP = ImageFont.truetype(FONTS + 'LuckiestGuy-Regular.ttf', 92)
F_SCR = ImageFont.truetype(FONTS + 'Anton.ttf', 70)
F_TAG = ImageFont.truetype(FONTS + 'LuckiestGuy-Regular.ttf', 54)
SKIN = (240, 196, 170); WOOL = (190, 80, 90); HAIR = (236, 236, 240)


def speak(t, who):
    return any(ln['who'] == who and ln['start'] <= t <= ln['end'] for ln in tl)


def scene_at(t):
    cur = tl[0]
    for ln in tl:
        if t >= ln['start'] - 0.15: cur = ln
    return cur


def eyes(c, x, y, r, look=(0, 0), blink=False, shock=False):
    for sg in (-1, 1):
        ex = x + sg * r * 1.25
        if blink:
            c.worm([(ex - r, y), (ex + r, y)], (60, 40, 40), r * 0.25)
        else:
            rr = r * (1.25 if shock else 1)
            c.ell(ex, y, rr, rr * 1.1, (250, 250, 248), shadow=False)
            c.ell(ex + look[0] * r * 0.35, y + look[1] * r * 0.3, rr * 0.45, rr * 0.5, (25, 22, 24), shadow=False, gloss=0.6)


def grandma(c, x, y, s, t, talk=0, look=(0, 0), shock=False, arms='down', body=True):
    blink = (t % 3.6) < 0.15
    if body:
        c.rect(x - 120 * s, y + 120 * s, x + 120 * s, y + 470 * s, WOOL, r=90 * s, bevel=40 * s)
        for k in range(3):
            c.ell(x, y + (200 + k * 80) * s, 12 * s, 12 * s, (240, 220, 120), shadow=False)
        if arms == 'up':
            for sg in (-1, 1):
                c.worm([(x + sg * 110 * s, y + 180 * s), (x + sg * 200 * s, y + 60 * s), (x + sg * 220 * s, y - 60 * s)], WOOL, 34 * s)
                c.ell(x + sg * 222 * s, y - 80 * s, 34 * s, 34 * s, SKIN)
        else:
            for sg in (-1, 1):
                c.worm([(x + sg * 115 * s, y + 180 * s), (x + sg * 160 * s, y + 330 * s), (x + sg * 90 * s, y + 400 * s)], WOOL, 34 * s)
                c.ell(x + sg * 85 * s, y + 405 * s, 32 * s, 30 * s, SKIN)
    # cabeça
    for k in range(7):
        a = math.pi + k * math.pi / 6
        c.ell(x + 120 * s * math.cos(a), y - 20 * s + 100 * s * math.sin(a), 52 * s, 52 * s, HAIR)
    c.ell(x, y - 150 * s, 58 * s, 50 * s, HAIR)
    c.ell(x, y, 125 * s, 130 * s, SKIN)
    c.ell(x - 70 * s, y + 45 * s, 24 * s, 16 * s, (240, 150, 150), shadow=False)
    c.ell(x + 70 * s, y + 45 * s, 24 * s, 16 * s, (240, 150, 150), shadow=False)
    eyes(c, x, y - 10 * s, 26 * s, look, blink, shock)
    for sg in (-1, 1):
        c.ring(x + sg * 33 * s, y - 10 * s, 40 * s, (150, 110, 60), 6 * s, shadow=False)
    c.ell(x, y + 30 * s, 20 * s, 22 * s, (232, 170, 150), shadow=False)
    if talk > 0.12 or shock:
        o = max(talk, 0.7 if shock else 0)
        c.ell(x, y + 80 * s, 30 * s, (10 + 30 * o) * s, (120, 40, 50), shadow=False, bevel=6 * s)
    else:
        c.worm([(x - 34 * s, y + 74 * s), (x, y + 90 * s), (x + 34 * s, y + 74 * s)], (150, 60, 70), 7 * s, shadow=False)


def courier(c, x, y, s, t, talk=0):
    blink = ((t + 1.3) % 3.2) < 0.15
    c.rect(x - 130 * s, y + 120 * s, x + 130 * s, y + 520 * s, (150, 100, 50), r=70 * s, bevel=40 * s)
    c.ell(x, y, 120 * s, 125 * s, (205, 150, 110))
    c.rect(x - 128 * s, y - 135 * s, x + 128 * s, y - 50 * s, (150, 100, 50), r=40 * s)
    c.rect(x - 20 * s, y - 80 * s, x + 190 * s, y - 50 * s, (130, 86, 40), r=14 * s)
    for sg in (-1, 1):
        c.worm([(x + sg * 125 * s, y + 190 * s), (x + sg * 160 * s, y + 330 * s), (x + sg * 110 * s, y + 390 * s)], (150, 100, 50), 34 * s)
    c.rect(x - 95 * s, y + 280 * s, x + 95 * s, y + 470 * s, (200, 150, 90), r=8 * s, bevel=10 * s)
    c.rect(x - 95 * s, y + 360 * s, x + 95 * s, y + 385 * s, (225, 200, 150), r=4 * s, bevel=4 * s, shadow=False)
    for sg in (-1, 1):
        c.ell(x + sg * 105 * s, y + 395 * s, 30 * s, 28 * s, (205, 150, 110))
    eyes(c, x, y - 5 * s, 24 * s, (-1, 0), blink)
    c.ell(x, y + 30 * s, 22 * s, 20 * s, (190, 130, 95), shadow=False)
    if talk > 0.12:
        c.ell(x, y + 78 * s, 30 * s, (10 + 26 * talk) * s, (110, 40, 40), shadow=False, bevel=6 * s)
    else:
        c.worm([(x - 30 * s, y + 78 * s), (x + 30 * s, y + 78 * s)], (110, 60, 50), 7 * s, shadow=False)


def roll(c, x, y, s=1.0):
    c.rect(x - 55 * s, y - 60 * s, x + 55 * s, y + 60 * s, (250, 250, 246), r=24 * s, bevel=20 * s)
    c.ell(x, y - 48 * s, 50 * s, 14 * s, (236, 236, 230), shadow=False, bevel=6 * s)
    c.ell(x, y - 48 * s, 18 * s, 6 * s, (150, 120, 90), shadow=False, bevel=3 * s)


def room(c, wall=(232, 196, 150), floor=(150, 100, 70)):
    c.rect(-40, -40, W + 40, 1360, wall, r=0, bevel=4, shadow=False)
    for x in range(40, W, 140):
        c.rect(x, 0, x + 18, 1360, tuple(int(v * 0.94) for v in wall), r=6, bevel=4, shadow=False)
    c.rect(-40, 1340, W + 40, H + 40, floor, r=0, bevel=6, shadow=False)
    c.rect(-40, 1320, W + 40, 1370, (110, 70, 50), r=10, bevel=10)


def frame(i):
    # stop-motion: 12 poses por segundo, mantidas
    q = i - (i % (FPS // 12 if FPS // 12 > 0 else 1)) if False else (i // 2.5)
    held = int(int(i / 2.5) * 2.5)
    t = held / FPS
    rnd = random.Random(int(i / 2.5))
    e = float(env[min(held, len(env) - 1)])
    ln = scene_at(t); sc = ln['scene']
    c = Clay(W, H)
    c.jit = (rnd.randint(-2, 2), rnd.randint(-2, 2))
    if sc in ('laptop', 'laptop2', 'end'):
        room(c)
        c.rect(120, 520, 420, 820, (120, 170, 200), r=14, bevel=10)  # quadro
        c.rect(150, 550, 390, 790, (180, 220, 160), r=8, bevel=8, shadow=False)
        c.ell(270, 700, 70, 40, (250, 230, 120), shadow=False)
        grandma(c, 380, 1010, 1.25, t, speak(t, 'gran') and e or 0, look=(1, 0.4), shock=(sc == 'laptop2' and t > ln['start'] + 1.8) or (sc == 'end' and t > tl[-1]['end'] + 0.1))
        c.rect(40, 1420, W - 20, 1520, (170, 110, 70), r=20, bevel=20)  # mesa
        c.rect(560, 1060, 960, 1330, (70, 74, 84), r=18, bevel=12)       # portátil
        c.rect(590, 1090, 930, 1300, (200, 230, 250), r=8, bevel=6, shadow=False)
        c.poly([(540, 1330), (980, 1330), (1030, 1420), (500, 1420)], (90, 94, 104), bevel=10)
        if sc == 'laptop2' or (sc == 'end' and t > tl[-1]['end'] - 0.3):
            c.ell(520, 1400, 60, 40, WOOL)  # cotovelo no teclado
    elif sc == 'door':
        room(c, wall=(170, 200, 180), floor=(120, 120, 130))
        c.rect(330, 300, 760, 1340, (150, 60, 50), r=16, bevel=20)
        c.ell(700, 840, 22, 22, (240, 200, 80))
        for k in range(9):  # torre de caixas
            c.rect(560 + (k % 2) * 10, 1300 - k * 130, 900 + (k % 2) * 10, 1300 - k * 130 + 120, (205, 160, 100), r=8, bevel=10)
        courier(c, 300, 820, 1.2, t, speak(t, 'van') and e or 0)
    elif sc == 'flood':
        room(c)
        r2 = random.Random(9)
        prog = min(1, (t - ln['start']) / 2.5)
        for k in range(int(70 * prog) + 10):
            roll(c, r2.randint(0, W), 1760 - r2.randint(0, int(900 * prog + 200)), 0.95)
        grandma(c, 560, 820, 0.9, t, 0, look=(0, -1), shock=True, body=False)
        for k in range(14):
            roll(c, 80 + k * 72, 1100 + (k % 3) * 40, 0.9)
    elif sc in ('street',):
        c.rect(-40, -40, W + 40, 1100, (150, 200, 235), r=0, bevel=4, shadow=False)
        for k, x in enumerate((-40, 380, 760)):
            c.rect(x, 380, x + 380, 1160, [(200, 120, 90), (210, 170, 110), (170, 110, 90)][k], r=8, bevel=10)
            c.poly([(x - 10, 400), (x + 190, 230), (x + 390, 400)], (90, 60, 60), bevel=10)
            c.rect(x + 60, 560, x + 160, 680, (230, 240, 250), r=6, bevel=6)
            c.rect(x + 220, 560, x + 320, 680, (230, 240, 250), r=6, bevel=6)
        c.rect(-40, 1140, W + 40, H + 40, (150, 150, 155), r=0, bevel=4, shadow=False)
        for k in range(5):  # forte de rolos
            for j in range(8 - k):
                roll(c, 200 + j * 100 + k * 50, 1700 - k * 115, 0.85)
        grandma(c, 540, 860, 0.8, t, speak(t, 'gran') and e or 0, arms='up' if t > tl[6]['start'] - 0.3 else 'down')
        # câmara da TV
        c.rect(840, 1180, 1040, 1300, (40, 40, 46), r=16, bevel=12)
        c.ell(840, 1240, 46, 46, (70, 80, 110))
        c.worm([(940, 1300), (900, 1500)], (40, 40, 46), 12); c.worm([(940, 1300), (990, 1500)], (40, 40, 46), 12)
    img = c.to_image()
    d = ImageDraw.Draw(img)
    if sc in ('laptop', 'laptop2', 'end'):
        if sc == 'end':
            txt = 'TEABAGS  QTY: 1' + ('0000' if t > tl[-1]['end'] + 0.1 else '')
        elif sc == 'laptop2':
            n = min(4, int((t - ln['start']) * 3))
            txt = 'QTY: 1' + '0' * n
        else:
            txt = 'TOILET ROLL  QTY: 1' if t > tl[1]['start'] else 'TOILET ROLL'
        f = F_SCR if len(txt) < 12 else ImageFont.truetype(F_SCR.path, 44)
        tw = d.textlength(txt, font=f)
        d.text((760 - tw / 2, 1160), txt, font=f, fill=(20, 40, 70))
        if sc == 'end' and t > tl[-1]['end'] + 0.2:  # o camião chega pela janela
            d.rectangle([0, 0, W, H], outline=None)
    if sc == 'street':
        d.rounded_rectangle([40, 1040, 520, 1120], radius=12, fill=(210, 30, 40))
        d.text((60, 1046), 'LIVE · MILL LANE', font=F_TAG, fill=(255, 255, 255))
    # etiqueta + legenda
    tg = 'GRANDMA JOAN'; tw = d.textlength(tg, font=F_TAG)
    d.rounded_rectangle([W - tw - 80, 40, W - 40, 120], radius=16, fill=(255, 214, 10))
    d.text((W - tw - 60, 54), tg, font=F_TAG, fill=(30, 30, 30))
    for a, b, txt, who in caps:
        if a <= t < b:
            tw = d.textlength(txt, font=F_CAP); f = F_CAP
            if tw > 980: f = ImageFont.truetype(F_CAP.path, int(92 * 980 / tw)); tw = d.textlength(txt, font=f)
            d.text(((W - tw) / 2, 1560 if sc != 'street' else 1880 - 300), txt, font=f, fill=(255, 255, 255), stroke_width=9, stroke_fill=(40, 30, 30))
            break
    return img


if __name__ == '__main__':
    only = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else None
    fd = os.path.join(OUT, 'frames'); os.makedirs(fd, exist_ok=True)
    last = None; lastkey = None
    for i in (only or range(NF)):
        key = int(i / 2.5)
        if key != lastkey or only:
            last = frame(i); lastkey = key
        last.save(os.path.join(fd, 'f_%05d.png' % i))
    print('frames', NF, 'dur', round(dur, 2), [(l['scene'], l['start']) for l in tl])
