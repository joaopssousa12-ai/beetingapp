"""Cenas da história D. B. Cooper (1971). Silhuetas genéricas, sem caras reais."""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import render2d as R
from render2d import W, H, FONT, YEL, grad, clouds, person, plane, camera

L = {}
INK = (8, 10, 16, 255)


def suit(d, x, y, s, col=INK, hat=False, arm=0.0):
    """Homem de fato (silhueta), sem cara."""
    person(d, x, y, s, col, 0, arm)
    d.polygon([(x - 9 * s, y - 37 * s), (x + 9 * s, y - 37 * s), (x + 8 * s, y - 8 * s), (x - 8 * s, y - 8 * s)], fill=col)
    if hat:
        d.rectangle([x - 11 * s, y - 52 * s, x + 11 * s, y - 50 * s], fill=col)
        d.rectangle([x - 7 * s, y - 60 * s, x + 7 * s, y - 50 * s], fill=col)


def rain(t, n=110, a=110):
    r = random.Random(int(t * 30))
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for _ in range(n):
        x, y = r.randint(0, W), r.randint(0, H)
        d.line([(x, y), (x - 7, y + 24)], fill=(160, 170, 210, a), width=1)
    return im


def trees(seed, w, base, col, n=80, hmin=90, hmax=260):
    r = random.Random(seed)
    im = Image.new('RGBA', (w, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, base, w, H], fill=col + (255,))
    for _ in range(n):
        x = r.randint(-20, w + 20); h = r.randint(hmin, hmax); bw = h * 0.28
        for k in range(4):
            yy = base - h + k * h * 0.22
            ww = bw * (0.45 + k * 0.22)
            d.polygon([(x, yy), (x + ww, yy + h * 0.32), (x - ww, yy + h * 0.32)], fill=col + (255,))
        d.rectangle([x - 3, base - h * 0.2, x + 3, base + 4], fill=col + (255,))
    return im


def jet(d, x, y, s, col, stairs=0.0):
    """Boeing 727 estilizado (3 motores na cauda) visto de lado; stairs 0..1 = escada traseira em baixo."""
    d.polygon([(x - 120 * s, y - 8 * s), (x + 95 * s, y - 10 * s), (x + 125 * s, y), (x + 95 * s, y + 10 * s), (x - 120 * s, y + 8 * s)], fill=col)
    d.polygon([(x - 95 * s, y - 8 * s), (x - 70 * s, y - 8 * s), (x - 112 * s, y - 50 * s), (x - 124 * s, y - 50 * s)], fill=col)
    d.rectangle([x - 128 * s, y - 52 * s, x - 96 * s, y - 46 * s], fill=col)
    d.ellipse([x - 110 * s, y - 16 * s, x - 78 * s, y - 4 * s], fill=col)
    d.polygon([(x - 10 * s, y + 2 * s), (x + 20 * s, y + 2 * s), (x - 30 * s, y + 34 * s), (x - 48 * s, y + 34 * s)], fill=col)
    if stairs > 0:
        L_ = 50 * s * stairs
        d.line([(x - 118 * s, y + 8 * s), (x - 118 * s - L_ * 0.5, y + 8 * s + L_)], fill=col, width=max(3, int(6 * s)))


def money_bill(im, x, y, ang, s=1.0, rot=0.0, alpha=255):
    b = Image.new('RGBA', (int(150 * s), int(64 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
    d.rectangle([0, 0, b.width - 1, b.height - 1], fill=(120 + int(30 * rot), int(150 * (1 - rot) + 120 * rot), 100, alpha), outline=(40, 70, 40, alpha), width=3)
    d.ellipse([b.width / 2 - 18 * s, b.height / 2 - 18 * s, b.width / 2 + 18 * s, b.height / 2 + 18 * s], outline=(40, 70, 40, alpha), width=3)
    f = ImageFont.truetype(FONT, int(22 * s))
    d.text((8 * s, 4 * s), '20', font=f, fill=(30, 60, 30, alpha)); d.text((b.width - 34 * s, b.height - 30 * s), '20', font=f, fill=(30, 60, 30, alpha))
    b = b.rotate(ang, expand=True, resample=Image.BICUBIC)
    im.alpha_composite(b, (int(x - b.width / 2), int(y - b.height / 2)))


def prep():
    L['night'] = grad((6, 8, 20), (25, 30, 55))
    L['cl_far'] = clouds(21, W * 3, H, (55, 62, 90), 40, 22, 170)
    L['cl_near'] = clouds(22, W * 3, H, (22, 26, 40), 30, 14, 230)
    L['forest_n'] = trees(23, W * 2, 820, (6, 10, 12), 90)
    L['forest_n2'] = trees(24, W * 2, 720, (14, 20, 26), 70, 60, 180)
    L['forest_d'] = trees(25, W * 2, 760, (40, 58, 52), 80)
    L['forest_d2'] = trees(26, W * 2, 680, (80, 100, 96), 60, 50, 150)
    L['grey'] = grad((120, 130, 140), (175, 180, 180))
    L['amber'] = grad((40, 26, 18), (120, 80, 45))


def sky_night(t, k=1.0):
    im = L['night'].copy().convert('RGBA')
    im.alpha_composite(L['cl_far'].crop((int(t * 12 * k), 0, int(t * 12 * k) + W, H)))
    return im


def sc_jump(t, dur):
    im = sky_night(t); d = ImageDraw.Draw(im)
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dg = ImageDraw.Draw(glow)
    dg.ellipse([W * 0.5 - 230, 150, W * 0.5 + 230, 610], fill=(120, 130, 170, 120))
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(60)))
    d = ImageDraw.Draw(im)
    d.ellipse([W * 0.5 - 95, 285, W * 0.5 + 95, 475], fill=(225, 225, 210, 255))
    jx = W * 0.62 - t * 22
    jet(d, jx, 380, 1.6, INK, stairs=1)
    if t > 0.5:
        tt = t - 0.5
        px, py = jx - 150 - tt * 10, 470 + tt * 110
        if tt > 0.9:
            d.chord([px - 60, py - 120, px + 60, py - 20], 180, 360, fill=(200, 200, 212, 255))
            for k in (-55, 0, 55):
                d.line([(px + k, py - 70), (px, py)], fill=(200, 200, 212, 255), width=2)
        suit(d, px, py + 40, 1.1)
    im.alpha_composite(L['cl_near'].crop((int(t * 40), 0, int(t * 40) + W, H)))
    im.alpha_composite(rain(t))
    return camera(im.convert('RGB'), t, dur, 1.0, 1.08)


def sc_gone(t, dur):
    im = sky_night(t + 5, 0.5)
    im.alpha_composite(L['forest_n2'].crop((int(t * 6), 0, int(t * 6) + W, H)))
    im.alpha_composite(L['forest_n'].crop((int(t * 14), 0, int(t * 14) + W, H)))
    im.alpha_composite(rain(t, 140))
    return camera(im.convert('RGB'), t, dur, 1.12, 1.0)


def sc_ticket(t, dur):
    im = L['amber'].copy().convert('RGBA'); d = ImageDraw.Draw(im)
    d.rectangle([40, 120, W - 40, 520], fill=(160, 150, 140, 255))
    for k in range(1, 4):
        d.line([(40 + k * (W - 80) / 4, 120), (40 + k * (W - 80) / 4, 520)], fill=(60, 45, 30, 255), width=6)
    jet(d, W / 2 + 40 - t * 15, 420, 0.8, (90, 85, 80, 255))
    d.rectangle([0, 640, W, 700], fill=(70, 45, 30, 255)); d.rectangle([0, 700, W, H], fill=(25, 18, 14, 255))
    f = ImageFont.truetype(FONT, 34)
    d.rectangle([W / 2 - 150, 560, W / 2 + 150, 610], fill=(15, 12, 10, 255))
    d.text((W / 2, 585), 'PORTLAND  →  SEATTLE', font=f, fill=YEL, anchor='mm')
    suit(d, W * 0.32, 800, 2.6, INK)
    d.text((W / 2, 70), 'NOV 24, 1971', font=ImageFont.truetype(FONT, 46), fill=YEL, anchor='mm')
    return camera(im.convert('RGB'), t, dur, 1.0, 1.08, dx=20)


def sc_drink(t, dur):
    im = grad((70, 68, 76), (40, 38, 46)).convert('RGBA'); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 90], fill=(95, 92, 100, 255))
    for k in range(4):
        x = 40 + k * 130 - (t * 6)
        d.rounded_rectangle([x, 200, x + 70, 310], 30, fill=(20, 24, 48, 255), outline=(120, 118, 126, 255), width=6)
        d.ellipse([x + 45, 220, x + 55, 230], fill=(200, 200, 220, 255))
    d.rectangle([0, 520, W, H], fill=(48, 40, 44, 255))
    d.rounded_rectangle([W * 0.55, 330, W * 0.98, 760], 40, fill=(30, 40, 70, 255))
    suit(d, W * 0.72, 900, 3.0, INK)
    gx, gy = W * 0.32, 700
    d.rectangle([gx - 120, gy, gx + 120, gy + 16], fill=(25, 25, 28, 255))
    d.polygon([(gx - 26, gy - 80), (gx + 26, gy - 80), (gx + 21, gy), (gx - 21, gy)], fill=(200, 140, 60, 235))
    if t > dur * 0.5:
        nx = gx + 110 - min(1, (t - dur * 0.5) / 0.8) * 90
        d.rectangle([nx - 55, gy - 46, nx + 55, gy + 12], fill=(240, 236, 222, 255))
    return camera(im.convert('RGB'), t, dur, 1.0, 1.08)


def sc_note(t, dur):
    im = Image.new('RGBA', (W, H), (25, 22, 26, 255)); d = ImageDraw.Draw(im)
    pw, ph = 420, 300
    paper = Image.new('RGBA', (pw, ph), (240, 236, 222, 255)); dp = ImageDraw.Draw(paper)
    f = ImageFont.truetype(FONT, 40)
    words = ['MISS —', 'I HAVE A BOMB', 'IN MY BRIEFCASE']
    shown = min(3, int(t / max(dur, 0.1) * 4.5) + 1)
    for i, w in enumerate(words[:shown]):
        dp.text((30, 40 + i * 75), w, font=f, fill=(25, 25, 40))
    paper = paper.rotate(-4, expand=True, resample=Image.BICUBIC)
    im.alpha_composite(paper, (int(W / 2 - paper.width / 2), 330))
    return camera(im.convert('RGB'), t, dur, 1.0, 1.15)


def sc_briefcase(t, dur):
    im = grad((30, 22, 18), (10, 8, 8)).convert('RGBA'); d = ImageDraw.Draw(im)
    bx, by = W / 2, 560
    d.rectangle([bx - 220, by - 40, bx + 220, by + 200], fill=(70, 40, 25, 255), outline=(20, 10, 5, 255), width=6)
    ang = min(1, t / 0.8)
    d.polygon([(bx - 220, by - 40), (bx + 220, by - 40), (bx + 220, by - 40 - 230 * ang), (bx - 220, by - 40 - 230 * ang)], fill=(85, 50, 30, 255))
    for row in range(2):
        for k in range(4):
            x = bx - 150 + k * 60; y = by + 10 + row * 70
            d.rounded_rectangle([x, y, x + 40, y + 55], 10, fill=(200, 40, 35, 255))
    d.rectangle([bx + 110, by + 20, bx + 190, by + 150], fill=(40, 40, 45, 255))
    for k in range(5):
        d.line([(bx + 110, by + 40 + k * 20), (bx - 150 + (k % 4) * 60 + 20, by + 10 + (k % 2) * 70)], fill=(230, 200, 60, 255), width=3)
    if t > dur * 0.5:
        f = ImageFont.truetype(FONT, 66)
        d.text((W / 2, 170), '$200,000', font=f, fill=YEL, anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0))
        d.text((W / 2, 245), '+ 4 PARACHUTES', font=ImageFont.truetype(FONT, 40), fill=(255, 255, 255), anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0))
    return camera(im.convert('RGB'), t, dur, 1.05, 1.0)


def sc_seattle(t, dur):
    im = grad((10, 12, 26), (45, 40, 60)).convert('RGBA'); d = ImageDraw.Draw(im)
    d.rectangle([0, 700, W, H], fill=(20, 20, 24, 255))
    for k in range(10):
        x = (k * 70 + 20) % W
        d.ellipse([x - 4, 696, x + 4, 704], fill=(255, 210, 120, 255))
    jet(d, W * 0.55, 600, 1.4, INK)
    d.line([(W * 0.55 + 70, 610), (W * 0.55 + 110, 700)], fill=INK, width=8)
    for k in range(4):
        x = W * 0.55 + 130 + k * 45 + t * 30
        person(d, x, 760, 1.2, (40, 42, 52, 255), t * 5 + k)
    money_bill(im, W * 0.25, 800 - min(1, t / 1.2) * 60, -8, 1.1)
    money_bill(im, W * 0.28, 820 - min(1, t / 1.2) * 60, 6, 1.1)
    return camera(im.convert('RGB'), t, dur, 1.0, 1.06)


def sc_night(t, dur):
    im = sky_night(t, 2); d = ImageDraw.Draw(im)
    jet(d, -150 + t / dur * (W + 250), 470 + 10 * math.sin(t), 1.0, INK)
    im.alpha_composite(L['cl_near'].crop((int(t * 70), 0, int(t * 70) + W, H)))
    f = ImageFont.truetype(FONT, 42)
    d = ImageDraw.Draw(im)
    d.text((W / 2, 110), '10,000 FT  ·  100 KNOTS', font=f, fill=YEL, anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0))
    im.alpha_composite(rain(t, 80, 90))
    return im.convert('RGB')


def sc_stairs(t, dur):
    im = sky_night(t, 3); d = ImageDraw.Draw(im)
    tail = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dt = ImageDraw.Draw(tail)
    dt.polygon([(W, 220), (60, 300), (40, 360), (W, 420)], fill=INK)
    dt.polygon([(140, 300), (90, 120), (40, 110), (60, 320)], fill=INK)
    st = min(1, t / 1.5)
    dt.polygon([(150, 380), (210, 380), (210 - 80 * st, 380 + 340 * st), (150 - 80 * st, 380 + 340 * st)], fill=(30, 32, 40, 255))
    for k in range(1, 9):
        y = 380 + 340 * st * k / 9; x = 150 - 80 * st * k / 9
        dt.line([(x, y), (x + 60, y)], fill=(70, 72, 84, 255), width=3)
    im.alpha_composite(tail)
    d = ImageDraw.Draw(im)
    if t < dur * 0.75:
        k = min(1, t / (dur * 0.6))
        suit(d, 180 - 80 * st * k, 380 + 340 * st * k, 1.6, INK)
    im.alpha_composite(rain(t, 160, 140))
    return camera(im.convert('RGB'), t, dur, 1.0, 1.12, dy=60)


def sc_search(t, dur):
    im = L['grey'].copy().convert('RGBA')
    im.alpha_composite(L['forest_d2'].crop((int(t * 8), 0, int(t * 8) + W, H)))
    im.alpha_composite(L['forest_d'].crop((int(t * 16), 0, int(t * 16) + W, H)))
    d = ImageDraw.Draw(im)
    for k in range(6):
        person(d, 40 + k * 90 + t * 10, 840, 1.5, (25, 32, 30, 255), t * 4 + k)
    yr = 1971 + min(9, int(t / dur * 10))
    d.text((W / 2, 90), str(yr), font=ImageFont.truetype(FONT, 70), fill=YEL, anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0))
    return im.convert('RGB')


def sc_river(t, dur):
    im = grad((150, 165, 175), (205, 200, 185)).convert('RGBA'); d = ImageDraw.Draw(im)
    im.alpha_composite(L['forest_d2'].crop((100, -140, 100 + W, H - 140)))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 600, W, 700], fill=(90, 120, 130, 255))
    r = random.Random(3)
    for _ in range(60):
        x = (r.randint(0, W) + t * 20) % W; y = r.randint(605, 695)
        d.line([(x, y), (x + 25, y)], fill=(170, 195, 200, 200), width=2)
    d.rectangle([0, 700, W, H], fill=(196, 176, 140, 255))
    person(d, W * 0.45, 880, 1.25, INK, 0, 0.8 + 0.4 * math.sin(t * 4))
    for k in range(3):
        money_bill(im, W * 0.62 + k * 24, 890 - k * 10, -10 + k * 12, 0.8, rot=0.6)
    out = camera(im.convert('RGB'), t, dur, 1.0, 1.12, dy=80)
    ImageDraw.Draw(out).text((W / 2, 90), '1980', font=ImageFont.truetype(FONT, 70), fill=YEL, anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0))
    return out


def sc_money(t, dur):
    im = Image.new('RGBA', (W, H), (18, 20, 18, 255))
    r = random.Random(5)
    for k in range(12):
        money_bill(im, r.randint(80, W - 80), r.randint(260, 760), r.randint(-40, 40), 1.4, rot=0.7)
    d = ImageDraw.Draw(im)
    if t > dur * 0.35:
        d.text((W / 2, 150), '$5,800', font=ImageFont.truetype(FONT, 90), fill=YEL, anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0))
        d.text((W / 2, 235), 'SERIAL NUMBERS MATCH', font=ImageFont.truetype(FONT, 40), fill=(255, 255, 255), anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0))
    return camera(im.convert('RGB'), t, dur, 1.0, 1.1)


def sc_end(t, dur):
    im = sky_night(t + 9, 0.4); d = ImageDraw.Draw(im)
    d.ellipse([W * 0.7 - 40, 170, W * 0.7 + 40, 250], fill=(220, 220, 200, 255))
    im = im.filter(ImageFilter.GaussianBlur(1)).convert('RGBA')
    im.alpha_composite(L['forest_n2'].crop((40, 0, 40 + W, H)))
    d = ImageDraw.Draw(im)
    px, py = W * 0.45, 330 + t * 55
    d.chord([px - 60, py - 120, px + 60, py - 20], 180, 360, fill=(170, 170, 185, 255))
    for k in (-55, 0, 55):
        d.line([(px + k, py - 70), (px, py)], fill=(170, 170, 185, 255), width=2)
    suit(d, px, py + 40, 1.0, INK)
    im.alpha_composite(L['forest_n'].crop((200, 0, 200 + W, H)))
    if t > dur * 0.6:
        d = ImageDraw.Draw(im)
        d.text((W / 2, 120), '?', font=ImageFont.truetype(FONT, 140), fill=YEL, anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0))
    im.alpha_composite(rain(t, 90, 90))
    return camera(im.convert('RGB'), t, dur, 1.0, 1.08)


SCENES = {'jump': sc_jump, 'gone': sc_gone, 'ticket': sc_ticket, 'drink': sc_drink, 'note': sc_note, 'briefcase': sc_briefcase,
          'seattle': sc_seattle, 'night': sc_night, 'stairs': sc_stairs, 'search': sc_search, 'river': sc_river,
          'money': sc_money, 'end': sc_end}
