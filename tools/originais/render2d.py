"""Render de histórias originais em animação 2D ilustrada (Mic Drop).

Uso: python3 render2d.py PASTA   (PASTA tem timeline.json e voice.wav)
Cenas desenhadas com PIL (silhuetas estilizadas, sem caras reais), parallax e
movimento de câmara; legendas grandes; saída PASTA/out.mp4 (1080x1920, 30 fps).
"""
import json, math, os, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 540, 960          # cenas desenhadas a meia resolução (estilo suave)
FW, FH = 1080, 1920
FPS = 30
FONT = '/home/user/beetingapp/tools/pipeline/brand/fonts/Anton.ttf'
YEL = (255, 214, 10)


def grad(top, bot, w=W, h=H):
    im = Image.new('RGB', (w, h))
    d = ImageDraw.Draw(im)
    for y in range(h):
        f = y / (h - 1)
        d.line([(0, y), (w, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3)))
    return im


def clouds(seed, w, h, col, n=18, blur=18, alpha=200):
    r = random.Random(seed)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for _ in range(n):
        cx, cy = r.randint(0, w), r.randint(0, h)
        for _ in range(5):
            rx, ry = r.randint(40, 110), r.randint(20, 50)
            ox, oy = r.randint(-60, 60), r.randint(-15, 15)
            d.ellipse([cx + ox - rx, cy + oy - ry, cx + ox + rx, cy + oy + ry], fill=col + (alpha,))
    return im.filter(ImageFilter.GaussianBlur(blur))


def foliage(seed, w, h, col, base, n=60, size=(30, 90)):
    """Camada de folhagem (silhuetas de folhas e troncos) com a base em y=base."""
    r = random.Random(seed)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, base, w, h], fill=col + (255,))
    for _ in range(n // 6):
        x = r.randint(0, w)
        tw = r.randint(6, 16)
        d.rectangle([x, base - r.randint(150, 420), x + tw, base + 5], fill=col + (255,))
    for _ in range(n):
        x = r.randint(-20, w + 20)
        y = base - r.randint(0, 380)
        s = r.randint(*size)
        a = r.uniform(0, math.pi)
        pts = []
        for k in range(12):
            t = k / 12 * 2 * math.pi
            rr = s * (0.55 + 0.45 * abs(math.cos(t)))
            pts.append((x + rr * math.cos(t + a), y + rr * 0.45 * math.sin(t + a)))
        d.polygon(pts, fill=col + (255,))
    return im


def person(d, x, y, s, col, walk=0.0, arm=0.0):
    """Silhueta genérica (sem cara)."""
    d.ellipse([x - 7 * s, y - 52 * s, x + 7 * s, y - 38 * s], fill=col)
    d.polygon([(x - 8 * s, y - 37 * s), (x + 8 * s, y - 37 * s), (x + 6 * s, y - 12 * s), (x - 6 * s, y - 12 * s)], fill=col)
    lw = max(2, int(4 * s))
    d.line([(x - 3 * s, y - 13 * s), (x - 3 * s + 8 * s * math.sin(walk), y)], fill=col, width=lw)
    d.line([(x + 3 * s, y - 13 * s), (x + 3 * s - 8 * s * math.sin(walk), y)], fill=col, width=lw)
    d.line([(x - 7 * s, y - 34 * s), (x - 10 * s - 6 * s * math.sin(walk + arm), y - 20 * s)], fill=col, width=lw)
    d.line([(x + 7 * s, y - 34 * s), (x + 10 * s + 6 * s * math.sin(walk + arm), y - 20 * s)], fill=col, width=lw)


def plane(d, x, y, s, col, part=None):
    body = [(x - 70 * s, y), (x + 60 * s, y - 6 * s), (x + 80 * s, y), (x + 60 * s, y + 6 * s), (x - 70 * s, y + 5 * s)]
    wing = [(x - 5 * s, y), (x + 15 * s, y), (x - 25 * s, y + 45 * s), (x - 40 * s, y + 45 * s)]
    wing2 = [(x - 5 * s, y), (x + 15 * s, y), (x - 25 * s, y - 40 * s), (x - 40 * s, y - 40 * s)]
    tail = [(x - 60 * s, y), (x - 70 * s, y), (x - 85 * s, y - 25 * s), (x - 75 * s, y - 25 * s)]
    if part is None:
        for p in (body, wing, wing2, tail):
            d.polygon(p, fill=col)
    return body, wing, wing2, tail


def seat(d, x, y, s, col, girl=True):
    d.rectangle([x - 36 * s, y - 8 * s, x + 36 * s, y + 4 * s], fill=col)
    for k in (-24, 0, 24):
        d.rectangle([x + (k - 11) * s, y - 40 * s, x + (k + 11) * s, y - 6 * s], fill=col)
    if girl:
        d.ellipse([x + 15 * s, y - 56 * s, x + 31 * s, y - 40 * s], fill=col)


def bolt(d, x, y, h, col, seed):
    r = random.Random(seed)
    pts = [(x, y)]
    cx, cy = x, y
    while cy < y + h:
        cx += r.randint(-28, 28)
        cy += r.randint(25, 55)
        pts.append((cx, cy))
    d.line(pts, fill=col, width=6)
    d.line(pts, fill=(255, 255, 255), width=2)


def camera(im, t, dur, z0=1.0, z1=1.12, dx=0, dy=0):
    f = min(1, max(0, t / max(dur, 0.01)))
    f = f * f * (3 - 2 * f)
    z = z0 + (z1 - z0) * f
    w, h = int(W / z), int(H / z)
    x = (W - w) / 2 + dx * f
    y = (H - h) / 2 + dy * f
    return im.crop((int(x), int(y), int(x) + w, int(y) + h)).resize((W, H), Image.BICUBIC)


# ---------- camadas pré-desenhadas ----------
L = {}


def prep():
    L['night'] = grad((8, 12, 30), (30, 40, 70))
    L['cl_far'] = clouds(1, W * 3, H, (60, 70, 100), 40, 22, 170)
    L['cl_near'] = clouds(2, W * 3, H, (25, 30, 50), 30, 14, 230)
    L['cl_fall'] = clouds(3, W, H * 4, (90, 100, 130), 70, 16, 190)
    L['jg_sky'] = grad((20, 60, 40), (90, 140, 90))
    L['jg3'] = foliage(4, W * 2, H, (40, 90, 55), 560, 90)
    L['jg2'] = foliage(5, W * 2, H, (22, 60, 35), 680, 70, (40, 100))
    L['ground'] = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(L['ground']).rectangle([0, 760, W, H], fill=(14, 36, 20, 255))
    L['jg1'] = frame_leaves(6, W * 2, (8, 28, 16))
    L['dusk'] = grad((40, 30, 60), (200, 110, 60))
    L['dawn'] = grad((30, 60, 90), (250, 190, 110))
    r = random.Random(7)
    top = Image.new('RGB', (W * 2, H * 2), (30, 80, 40))
    d = ImageDraw.Draw(top)
    for _ in range(2600):
        x, y, s = r.randint(0, W * 2), r.randint(0, H * 2), r.randint(8, 30)
        g = r.randint(55, 120)
        d.ellipse([x - s, y - s, x + s, y + s], fill=(20, g, 35))
    pts = [(W * 0.2 + 120 * math.sin(k / 9), k * 18) for k in range(0, 110)]
    d.line(pts, fill=(140, 120, 80), width=26)
    L['topdown'] = top.filter(ImageFilter.GaussianBlur(1.5))


def frame_leaves(seed, w, col):
    r = random.Random(seed)
    im = Image.new('RGBA', (w, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, H - 40, w, H], fill=col + (255,))
    for _ in range(int(w / 25)):
        x = r.randint(-40, w + 40)
        y = H - r.randint(0, 90)
        s = r.randint(40, 90)
        a = r.uniform(0, math.pi)
        pts = [(x + s * (0.55 + 0.45 * abs(math.cos(k / 12 * 6.283))) * math.cos(k / 12 * 6.283 + a),
                y + s * 0.45 * (0.55 + 0.45 * abs(math.cos(k / 12 * 6.283))) * math.sin(k / 12 * 6.283 + a)) for k in range(12)]
        d.polygon(pts, fill=col + (255,))
    for side in (0, 1):
        for _ in range(7):
            x = (r.randint(-60, 40) if side == 0 else r.randint(W - 40, W + 60)) + (0 if side == 0 else 0)
            y = r.randint(0, 260)
            s = r.randint(50, 110)
            a = r.uniform(0, math.pi)
            pts = [(x + s * math.cos(k / 12 * 6.283 + a), y + s * 0.4 * math.sin(k / 12 * 6.283 + a)) for k in range(12)]
            for rep_x in range(0, w, W):
                d.polygon([(px + rep_x, py) for px, py in pts], fill=col + (255,))
    return im


def river_layer(t, w=W * 2):
    im = Image.new('RGBA', (w, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 800, w, H], fill=(60, 95, 90, 255))
    r = random.Random(11)
    for _ in range(120):
        x = (r.randint(0, w) + t * 25) % w
        y = r.randint(810, H)
        d.line([(x, y), (x + r.randint(10, 40), y)], fill=(130, 170, 160, 180), width=2)
    return im


# ---------- cenas ----------
def sc_storm(t, dur, flash=True):
    im = L['night'].copy()
    im.alpha_composite if False else None
    im = im.convert('RGBA')
    im.alpha_composite(L['cl_far'].crop((int(t * 15), 0, int(t * 15) + W, H)))
    d = ImageDraw.Draw(im)
    plane(d, -100 + t * 120, 420, 1.1, (5, 5, 10))
    im.alpha_composite(L['cl_near'].crop((int(t * 40), 0, int(t * 40) + W, H)))
    r = random.Random(int(t * 30))
    rain = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(rain)
    for _ in range(90):
        x, y = r.randint(0, W), r.randint(0, H)
        dr.line([(x, y), (x - 6, y + 22)], fill=(150, 160, 200, 110), width=1)
    im.alpha_composite(rain)
    if flash and (int(t * 10) % 37 in (0, 1)):
        im = Image.blend(im.convert('RGB'), Image.new('RGB', (W, H), (230, 230, 255)), 0.55).convert('RGBA')
    return camera(im.convert('RGB'), t, dur, 1.0, 1.08)


def sc_fall(t, dur):
    im = grad((70, 80, 110), (140, 150, 170)).convert('RGBA')
    off = int((t * 520) % (H * 3))
    im.alpha_composite(L['cl_fall'].crop((0, H * 3 - off, W, H * 4 - off)))
    d = ImageDraw.Draw(im)
    sx, sy = W / 2 + 18 * math.sin(t * 1.7), H / 2
    tmp = Image.new('RGBA', (220, 220), (0, 0, 0, 0))
    seat(ImageDraw.Draw(tmp), 110, 130, 1.3, (10, 10, 15, 255))
    tmp = tmp.rotate(15 * math.sin(t * 2.1), resample=Image.BICUBIC)
    im.alpha_composite(tmp, (int(sx - 110), int(sy - 110)))
    st = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
    for k in range(25):
        r = random.Random(k)
        x = r.randint(0, W)
        y = (r.randint(0, H) - t * 900) % H
        ds.line([(x, y), (x, y + 60)], fill=(255, 255, 255, 80), width=2)
    im.alpha_composite(st)
    return camera(im.convert('RGB'), t, dur, 1.05, 1.15)


def sc_map(t, dur):
    f = t / dur
    big = L['topdown']
    crop = big.crop((int(200 + 300 * f), int(300 + 500 * f), int(200 + 300 * f) + W, int(300 + 500 * f) + H))
    im = crop.convert('RGBA')
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 90))
    im.alpha_composite(ov)
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 80, 820, 460, 180
    for k in range(0, 40, 2):
        a, b = k / 40, (k + 1) / 40
        d.line([(x0 + (x1 - x0) * a, y0 + (y1 - y0) * a), (x0 + (x1 - x0) * b, y0 + (y1 - y0) * b)], fill=(255, 255, 255, 220), width=4)
    p = min(1, f * 1.3)
    px, py = x0 + (x1 - x0) * p, y0 + (y1 - y0) * p
    tmp = Image.new('RGBA', (200, 200), (0, 0, 0, 0))
    plane(ImageDraw.Draw(tmp), 100, 100, 0.7, YEL + (255,))
    tmp = tmp.rotate(math.degrees(math.atan2(-(y1 - y0), x1 - x0)), resample=Image.BICUBIC)
    im.alpha_composite(tmp, (int(px - 100), int(py - 100)))
    fnt = ImageFont.truetype(FONT, 30)
    d.text((x0 - 30, y0 + 20), 'LIMA', font=fnt, fill=(255, 255, 255))
    d.text((x1 - 90, y1 - 60), 'PUCALLPA', font=fnt, fill=(255, 255, 255))
    d.text((30, 40), '24 DEC 1971', font=ImageFont.truetype(FONT, 40), fill=YEL)
    if f > 0.7:
        bolt(d, px + 10, py - 260, 250, (255, 255, 200), 3)
    return im.convert('RGB')


def sc_break(t, dur):
    im = L['night'].copy().convert('RGBA')
    im.alpha_composite(L['cl_far'].crop((300, 0, 300 + W, H)))
    d = ImageDraw.Draw(im)
    sep = t * 60
    rot = t * 25
    for i, (dx, sgn) in enumerate(((-sep, -1), (sep, 1))):
        tmp = Image.new('RGBA', (320, 320), (0, 0, 0, 0))
        dd = ImageDraw.Draw(tmp)
        body, wing, wing2, tail = plane(dd, 160, 160, 1.4, None, part=True)
        if i == 0:
            dd.polygon([(160 - 98, 160 - 10), (160, 160 - 10), (160, 160 + 10), (160 - 98, 160 + 10)], fill=(5, 5, 10, 255))
            dd.polygon(tail, fill=(5, 5, 10, 255))
        else:
            dd.polygon([(160, 160 - 9), (160 + 112, 160), (160, 160 + 9)], fill=(5, 5, 10, 255))
            dd.polygon(wing, fill=(5, 5, 10, 255)); dd.polygon(wing2, fill=(5, 5, 10, 255))
        tmp = tmp.rotate(sgn * rot, resample=Image.BICUBIC)
        im.alpha_composite(tmp, (int(W / 2 - 160 + dx), int(380 + t * 90)))
    if t < 0.5:
        bolt(d, W / 2 + 20, 0, 400, (255, 255, 210), 9)
        im = Image.blend(im.convert('RGB'), Image.new('RGB', (W, H), (255, 255, 255)), 0.7 * (1 - t / 0.5)).convert('RGBA')
    return camera(im.convert('RGB'), t, dur, 1.1, 1.0)


def jungle(t, speed=8, extra=None):
    im = L['jg_sky'].copy().convert('RGBA')
    rays = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(rays)
    for k in range(5):
        x = 60 + k * 100 + 20 * math.sin(t * 0.3 + k)
        dr.polygon([(x, 0), (x + 30, 0), (x + 140, H), (x + 60, H)], fill=(255, 255, 200, 28))
    im.alpha_composite(rays.filter(ImageFilter.GaussianBlur(8)))
    im.alpha_composite(L['jg3'].crop((int(t * speed * 0.3), 0, int(t * speed * 0.3) + W, H)))
    im.alpha_composite(L['jg2'].crop((int(t * speed * 0.6), 0, int(t * speed * 0.6) + W, H)))
    im.alpha_composite(L['ground'])
    if extra:
        extra(im, ImageDraw.Draw(im))
    im.alpha_composite(L['jg1'].crop((int(t * speed), 0, int(t * speed) + W, H)))
    return im


def sc_seat(t, dur, z=(1.0, 1.1)):
    def ex(im, d):
        seat(d, W / 2, 790, 2.3, (6, 12, 8, 255))
    return camera(jungle(t, 4, ex).convert('RGB'), t, dur, *z, dy=60)


def sc_seat2(t, dur):
    return sc_seat(t + 3, dur, (1.15, 1.35))


def sc_rule(t, dur):
    def ex(im, d):
        im.alpha_composite(river_layer(t), (0, 0)) if False else im.alpha_composite(river_layer(t).crop((0, 0, W, H)))
        person(d, W * 0.28, 795, 2.2, (6, 12, 8, 255), 0)
        for k in range(3):
            x = W * 0.5 + k * 60 + (t * 40) % 60
            d.polygon([(x, 760), (x + 26, 772), (x, 784)], fill=YEL + (255,))
    return camera(jungle(t, 6, ex).convert('RGB'), t, dur, 1.0, 1.08)


def sc_river(t, dur):
    day = 1 + min(8, int(t / dur * 9))
    def ex(im, d):
        im.alpha_composite(river_layer(t * 3).crop((int(t * 20) % W, 0, int(t * 20) % W + W, H)))
        person(d, W * 0.45, 798, 2.2, (6, 12, 8, 255), t * 6)
    im = jungle(t, 40, ex)
    d = ImageDraw.Draw(im)
    d.text((W / 2, 70), f'DAY {day}', font=ImageFont.truetype(FONT, 56), fill=YEL, anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0))
    return im.convert('RGB')


def sc_hut(t, dur):
    im = L['dusk'].copy().convert('RGBA')
    im.alpha_composite(L['jg3'].crop((100, 0, 100 + W, H)))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 760, W, H], fill=(50, 50, 70, 255))
    hx, hy = 300, 740
    d.polygon([(hx - 110, hy - 110), (hx, hy - 190), (hx + 110, hy - 110)], fill=(15, 12, 18, 255))
    d.rectangle([hx - 90, hy - 110, hx + 90, hy], fill=(15, 12, 18, 255))
    for k in (-80, 80):
        d.rectangle([hx + k - 5, hy, hx + k + 5, hy + 40], fill=(15, 12, 18, 255))
    person(d, 140, 760, 1.9, (15, 12, 18, 255))
    im.alpha_composite(L['jg1'].crop((300, 0, 300 + W, H)))
    return camera(im.convert('RGB'), t, dur, 1.0, 1.1, dx=30)


def sc_canoe(t, dur):
    im = L['dusk'].copy().convert('RGBA')
    im.alpha_composite(L['jg3'].crop((200, 0, 200 + W, H)))
    im.alpha_composite(river_layer(t).crop((0, 0, W, H)))
    d = ImageDraw.Draw(im)
    cx = -150 + t / dur * (W + 200)
    d.polygon([(cx - 120, 790), (cx + 120, 790), (cx + 90, 815), (cx - 90, 815)], fill=(15, 12, 18, 255))
    for k, off in enumerate((-70, -10, 50)):
        person(d, cx + off, 792, 1.0, (15, 12, 18, 255), 0)
    im.alpha_composite(L['jg1'].crop((100, 0, 100 + W, H)))
    return camera(im.convert('RGB'), t, dur, 1.05, 1.0)


def sc_survivor(t, dur):
    im = Image.new('RGB', (W, H), (10, 10, 14))
    d = ImageDraw.Draw(im)
    cols, rows = 8, 12
    f = min(1, t / (dur * 0.6))
    for i in range(92):
        c, r = i % cols, i // cols
        x, y = 70 + c * 57, 170 + r * 58
        survivor = i == 45
        col = YEL if survivor else tuple(int(230 - (230 - 70) * f) for _ in range(3))
        person(d, x, y + 45, 0.85, col)
    d.text((W / 2, 90), '1 OF 92', font=ImageFont.truetype(FONT, 70), fill=YEL, anchor='mm')
    return camera(im, t, dur, 1.0, 1.05)


def sc_today(t, dur):
    im = L['dawn'].copy().convert('RGBA')
    d = ImageDraw.Draw(im)
    sy = 520 - t / dur * 160
    d.ellipse([W / 2 - 70, sy - 70, W / 2 + 70, sy + 70], fill=(255, 230, 160, 255))
    im = im.filter(ImageFilter.GaussianBlur(2)).convert('RGBA')
    im.alpha_composite(L['jg3'].crop((50, 60, 50 + W, 60 + H)))
    im.alpha_composite(L['ground'])
    d = ImageDraw.Draw(im)
    person(d, W * 0.62, 800, 2.2, (6, 12, 8, 255))
    im.alpha_composite(L['jg1'].crop((260, 0, 260 + W, H)))
    return camera(im.convert('RGB'), t, dur, 1.0, 1.1, dy=-40)


SCENES = {'storm': sc_storm, 'fall': sc_fall, 'map': sc_map, 'break': sc_break, 'seat': sc_seat, 'seat2': sc_seat2,
          'rule': sc_rule, 'river': sc_river, 'hut': sc_hut, 'canoe': sc_canoe, 'survivor': sc_survivor, 'today': sc_today}


# ---------- legendas ----------
def chunks(tl):
    out = []
    for ln in tl:
        words = ln['text'].split()
        tot = sum(len(w) + 2 for w in words)
        t = ln['start']
        span = ln['end'] - ln['start']
        cur, ct = [], t
        for w in words:
            dt_ = span * (len(w) + 2) / tot
            cur.append(w)
            if len(cur) == 3 or w[-1] in '.,?!':
                out.append((ct, t + dt_, ' '.join(cur)))
                cur, ct = [], t + dt_
            t += dt_
        if cur:
            out.append((ct, t, ' '.join(cur)))
    return out


def main():
    folder = sys.argv[1]
    tl = json.load(open(os.path.join(folder, 'timeline.json')))
    total = tl[-1]['end'] + 1.2
    prep()
    global SCENES
    sp = os.path.join(folder, 'scenes.py')
    if os.path.exists(sp):   # cenas próprias da história (ex. cooper/scenes.py)
        import importlib.util
        spec = importlib.util.spec_from_file_location('story_scenes', sp)
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        mod.prep()
        SCENES = mod.SCENES
    caps = chunks(tl)
    fnt = ImageFont.truetype(FONT, 104)
    out = os.path.join(folder, 'video_noaudio.mp4')
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{FW}x{FH}', '-r', str(FPS),
                           '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    n = int(total * FPS)
    for i in range(n):
        t = i / FPS
        k = 0
        for j, ln in enumerate(tl):
            if t >= ln['start'] - 0.15:
                k = j
        a = tl[k]['start'] - 0.15 if k else 0
        b = tl[k + 1]['start'] - 0.15 if k + 1 < len(tl) else total
        im = SCENES[tl[k]['scene']](t - a, b - a)
        if t - a < 0.25 and k:
            prev = SCENES[tl[k - 1]['scene']](a - (tl[k - 1]['start'] - 0.15 if k > 1 else 0), a - (tl[k - 1]['start'] - 0.15 if k > 1 else 0))
            im = Image.blend(prev, im, (t - a) / 0.25)
        im = im.resize((FW, FH), Image.BICUBIC)
        d = ImageDraw.Draw(im)
        for c0, c1, txt in caps:
            if c0 <= t < c1:
                f2 = fnt
                while d.textlength(txt.upper(), font=f2) > FW - 120:
                    f2 = ImageFont.truetype(FONT, f2.size - 6)
                d.text((FW / 2, 1330), txt.upper(), font=f2, fill=(255, 255, 255), anchor='mm', stroke_width=9, stroke_fill=(0, 0, 0), align='center')
                break
        ff.stdin.write(im.tobytes())
    ff.stdin.close()
    ff.wait()
    print('ok', out, round(total, 1))


if __name__ == '__main__':
    main()
