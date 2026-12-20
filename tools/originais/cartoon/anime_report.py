"""Teste anime (grátis): "The Report" — história caricata com a estrutura de 4 passos
(alguém por quem torcer + o que perde + tempo; o que acontece a seguir?; detalhe que muda tudo; nova pergunta).
Uso: python3 anime_report.py OUT_DIR [frames]"""
import os, sys, math
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cartoon import FPS, FONTS, build_voice, caption_chunks
from anime import (W, H, TOM, BOSS, character, bg_corridor, bg_boss, desk_fg, speed_lines, impact, camera, grad)

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
V = dict(voice='am_echo', speed=1.3, lang='en-gb')
LINES = [
    dict(V, text="This is Tom. If this report isn't on his boss's desk by nine o'clock, he's fired.", scene='intro', gap=0.3),
    dict(V, text="It's eight fifty-one.", scene='clock', gap=0.35),
    dict(V, text="The lift is broken. His boss is on the fourteenth floor. So Tom runs.", scene='run', gap=0.2),
    dict(V, text="Floor six. Floor ten. His legs are on fire.", scene='run2', gap=0.3),
    dict(V, text="Eight fifty-nine. He bursts through the door and slams the report on the desk.", scene='slam', gap=0.35),
    dict(V, text="His boss slowly looks up, and says three words.", scene='boss', gap=0.45),
    dict(V, text="Tom. It's Saturday.", scene='reveal', gap=0.6),
    dict(V, text="So why was his boss in the office on a Saturday? Part two, tomorrow.", scene='end', gap=1.0),
]
tl, env, dur = build_voice(OUT, LINES)
caps = caption_chunks(tl)
NF = int(dur * FPS)
TL = {ln['scene']: ln for ln in tl}

F_CAP = ImageFont.truetype(FONTS + 'ArchivoBlack-Regular.ttf', 76)
F_TAG = ImageFont.truetype(FONTS + 'Anton.ttf', 50)
F_TIME = ImageFont.truetype(FONTS + 'Anton.ttf', 120)
F_FLOOR = ImageFont.truetype(FONTS + 'Anton.ttf', 200)
F_Q = ImageFont.truetype(FONTS + 'Anton.ttf', 96)
BG = {'corr': bg_corridor(), 'boss': bg_boss(True), 'boss0': bg_boss(False)}
DESK = desk_fg(); DESK_P = desk_fg(papers=True)


def scene_at(t):
    cur = tl[0]
    for ln in tl:
        if t >= ln['start'] - 0.1: cur = ln
    return cur


def tag(d, txt, x, y, f, bg, fg=(25, 25, 25), pad=16):
    tw = d.textlength(txt, font=f)
    d.rounded_rectangle([x, y, x + tw + 2 * pad, y + f.size + 2 * pad - 6], radius=14, fill=bg)
    d.text((x + pad, y + pad - 8), txt, font=f, fill=fg)


def clock(d, cx, cy, r, minutes):
    d.ellipse([cx - r - 8, cy - r - 8, cx + r + 8, cy + r + 8], fill=(150, 110, 70))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(252, 248, 236))
    for k in range(12):
        a = k * math.pi / 6; d.line([(cx + math.cos(a) * r * 0.82, cy + math.sin(a) * r * 0.82), (cx + math.cos(a) * r * 0.95, cy + math.sin(a) * r * 0.95)], fill=(60, 50, 40), width=5)
    am = math.radians(minutes * 6 - 90); ah = math.radians((8 + minutes / 60) * 30 - 90)
    d.line([(cx, cy), (cx + math.cos(ah) * r * 0.5, cy + math.sin(ah) * r * 0.5)], fill=(40, 30, 30), width=10)
    d.line([(cx, cy), (cx + math.cos(am) * r * 0.78, cy + math.sin(am) * r * 0.78)], fill=(200, 40, 50), width=6)


def frame(i):
    held = (i // 2) * 2  # "on twos"
    t = held / FPS
    ln = scene_at(t); sc = ln['scene']; lt = t - ln['start']
    shake = (0, 0)
    if sc in ('intro', 'clock'):
        z = 1.0 + 0.02 * lt if sc == 'intro' else 1.12 + 0.03 * lt
        ex = dict(mouth='smile', eyes='normal') if sc == 'intro' else dict(mouth='shock', eyes='wide', brows='worried', sweat=True, sweat_dy=lt * 20)
        bob = math.sin(t * 3) * 4
        ch = character(TOM, 540, 760 + bob, 1.45, ex, pose='hold')
        im = BG['corr'].copy(); im.paste(ch, (0, 0), ch)
        im = camera(im, z, 0.5, 0.42)
        d = ImageDraw.Draw(im)
        if sc == 'clock' or (sc == 'intro' and lt > 2.2):
            clock(d, 190, 300, 110, 51 if sc == 'clock' else 50)
            if sc == 'clock':
                tag(d, '8:51 AM', 330, 230, F_TIME, (255, 214, 10))
    elif sc in ('run', 'run2'):
        im = speed_lines(held // 4)
        ph = t * 14
        ch = character(TOM, 540, 720 + abs(math.sin(ph)) * 22, 1.35, dict(mouth='pant', eyes='normal', brows='angry', sweat=True, sweat_dy=(t * 60) % 60), pose='run', phase=ph, lean=-8)
        im.paste(ch, (0, 0), ch)
        d = ImageDraw.Draw(im)
        a, b = TL['run']['start'], TL['run2']['end']
        fl = 1 + int(13 * min(1, max(0, (t - a) / (b - a))))
        txt = f'FLOOR {fl}'; tw = d.textlength(txt, font=F_FLOOR)
        d.text(((W - tw) / 2 + (held % 4) * 2, 140), txt, font=F_FLOOR, fill=(255, 214, 10), stroke_width=10, stroke_fill=(20, 24, 50))
        shake = ((held % 6) - 3, 0)
    elif sc in ('slam', 'boss', 'reveal'):
        im = (BG['boss'] if sc == 'reveal' else BG['boss0']).copy()
        bex = dict(mouth='flat', eyes='normal' if sc != 'boss' or lt > 1.2 else 'closed', look=-1)
        boss = character(BOSS, 770, 880, 1.32, bex, pose='desk')
        im.paste(boss, (0, 0), boss)
        if sc == 'slam':
            tex = dict(mouth='pant', eyes='normal', brows='angry', sweat=True)
            pose = 'slam' if lt > 2.6 else 'hold'
        elif sc == 'boss':
            tex = dict(mouth='flat', eyes='normal', brows='worried', sweat=True, sweat_dy=lt * 14, look=1)
            pose = 'down'
        else:
            tex = dict(mouth='shock', eyes='white', gloom=True, sweat=True)
            pose = 'up'
        tom = character(TOM, 290, 820, 1.3, tex, pose=pose)
        im.paste(tom, (0, 0), tom)
        dk = DESK_P if (sc != 'slam' or lt > 2.6) else DESK
        im.paste(dk, (0, 0), dk)
        if sc == 'slam' and 2.6 < lt < 3.1:
            ip = impact(held); im.paste(ip, (0, 0), ip); shake = ((held % 4) * 6 - 9, (held % 3) * 5 - 5)
        if sc == 'reveal':
            k = min(1, lt / 0.6)
            im = camera(im, 1 + 0.9 * k, 0.5 + 0.31 * k, 0.4 - 0.16 * k)
            if lt > 0.7:
                z = 1.9; ww, hh = W / z, H / z
                x0 = min(max(0, 0.81 * W - ww / 2), W - ww); y0 = min(max(0, 0.24 * H - hh / 2), H - hh)
                M = lambda x, y: ((x - x0) * z, (y - y0) * z)
                d = ImageDraw.Draw(im); d.ellipse([*M(735, 300), *M(1025, 620)], outline=(220, 30, 40), width=14)
        else:
            im = camera(im, 1.04 + 0.015 * lt, 0.5, 0.5)
        d = ImageDraw.Draw(im)
        if sc == 'slam':
            tag(d, '8:59 AM', 60, 200, F_TIME, (230, 50, 60), fg=(255, 255, 255))
    else:  # end: grande plano do Tom em desânimo + pergunta
        im = grad(W, H, (60, 56, 90), (30, 28, 50))
        ch = character(TOM, 540, 980, 2.3, dict(mouth='frown', eyes='white', gloom=True, sweat=True), pose='down')
        im.paste(ch, (0, 0), ch)
        d = ImageDraw.Draw(im)
        for k, line in enumerate(['WHY WAS THE BOSS', 'THERE ON A SATURDAY?']):
            tw = d.textlength(line, font=F_Q)
            d.text(((W - tw) / 2, 160 + k * 120), line, font=F_Q, fill=(255, 214, 10) if k else (255, 255, 255), stroke_width=8, stroke_fill=(20, 20, 30))
        if lt > 2.4:
            tag(d, 'PART 2 →', 760, 420, F_TAG, (255, 214, 10))
    if shake != (0, 0):
        im = camera(im, 1.03, 0.5, 0.5, shake[0], shake[1])
    d = ImageDraw.Draw(im)
    tag(d, 'THE REPORT', W - 270, 40, F_TAG, (255, 214, 10))
    for a, b, txt, who in caps:
        if a <= t < b:
            f = F_CAP; tw = d.textlength(txt, font=f)
            if tw > 980: f = ImageFont.truetype(F_CAP.path, int(76 * 980 / tw)); tw = d.textlength(txt, font=f)
            d.text(((W - tw) / 2, 1500), txt, font=f, fill=(255, 255, 255), stroke_width=9, stroke_fill=(30, 24, 30))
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
