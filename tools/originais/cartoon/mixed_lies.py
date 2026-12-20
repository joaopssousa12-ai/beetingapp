"""Teste B — estilo MIXED MEDIA: bonecos "autocolante" (contorno branco) sobre fotografias reais CC0 (Poly Haven).
História: "E se cada mentira aparecesse por cima da tua cabeça?"  Uso: python3 mixed_lies.py OUT_DIR [frames]"""
import math, os, sys
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cartoon import P, Pen, W, H, FPS, FONTS, OUTL, build_voice, caption_chunks, draw_caption, bez
from pano import view

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
MM = '/tmp/claude-0/s/026715669720/scratchpad/mm/'
LINES = [
    dict(who='narr', voice='am_echo', text="What if every lie you told… popped up above your head?", scene='street', gap=0.3),
    dict(who='girl1', voice='af_nicole', speed=1.15, text="Morning! How are you today?", scene='cafe', gap=0.2),
    dict(who='guy', voice='am_puck', speed=1.15, text="Great, thanks!", scene='cafe', lie=True, gap=0.7),
    dict(who='guy', voice='am_puck', speed=1.15, text="Sorry boss, I'm stuck in traffic.", scene='street2', lie=True, gap=0.7),
    dict(who='mum', voice='bf_isabella', speed=1.1, text="Do you like the jumper I knitted you?", scene='home', gap=0.2),
    dict(who='guy', voice='am_puck', speed=1.15, text="I love it, Mum!", scene='home', lie=True, gap=0.8),
    dict(who='gf', voice='af_heart', speed=1.05, text="Do you… actually love me?", scene='date', gap=0.6),
    dict(who='narr', voice='am_echo', text="What popped up? Comment below. Part two tomorrow.", scene='date', gap=0.8),
]
tl, env, dur = build_voice(OUT, LINES)
caps = caption_chunks(tl)
NF = int(dur * FPS)

# som "pop" sintetizado nas mentiras
def add_pops():
    v, sr = sf.read(os.path.join(OUT, 'voice.wav'))
    for ln in tl:
        if ln.get('lie'):
            t0 = ln['end'] + 0.05; n = int(sr * 0.35); tt = np.arange(n) / sr
            pop = 0.5 * np.sin(2 * np.pi * (880 - 500 * tt / 0.35) * tt) * np.exp(-tt * 14)
            buzz = 0.25 * np.sign(np.sin(2 * np.pi * 140 * tt)) * np.exp(-tt * 9)
            i0 = int(t0 * sr); v[i0:i0 + n] += (pop + buzz)[:len(v[i0:i0 + n])]
    sf.write(os.path.join(OUT, 'voice.wav'), np.clip(v, -1, 1), sr)
add_pops()

BG = {
    'street': view(MM + 'bethnal_green_entrance.jpg', 135, 2, 72),
    'street2': view(MM + 'bethnal_green_entrance.jpg', 45, 2, 72),
    'cafe': view(MM + 'comfy_cafe.jpg', 92, 0, 74),
    'home': view(MM + 'glasshouse_interior.jpg', 118, -2, 74),
    'date': view(MM + 'comfy_cafe.jpg', 150, 0, 74),
}
BG = {k: v.resize((P(W), P(H)), Image.BICUBIC) for k, v in BG.items()}
F_CAP = ImageFont.truetype(FONTS + 'ArchivoBlack-Regular.ttf', P(76))
F_LIE = ImageFont.truetype(FONTS + 'Anton.ttf', P(120))
F_TAG = ImageFont.truetype(FONTS + 'Anton.ttf', P(52))

SPEC = {
    'guy': dict(skin=(246, 204, 170), hair=(70, 46, 30), shirt=(60, 130, 220), pants=(40, 44, 60), style='spiky'),
    'girl1': dict(skin=(200, 140, 100), hair=(30, 22, 20), shirt=(230, 90, 70), pants=(50, 40, 40), style='pony', apron=(240, 240, 235)),
    'mum': dict(skin=(244, 206, 176), hair=(200, 200, 205), shirt=(150, 90, 160), pants=(90, 70, 110), style='curly'),
    'gf': dict(skin=(236, 190, 150), hair=(150, 70, 40), shirt=(250, 200, 60), pants=(60, 60, 90), style='long'),
}


def draw_char(name, st, flip=False):
    """Desenha o boneco numa camada própria (unidades 600x1200, pés em (300,1150))."""
    sp = SPEC[name]; cw, ch = 600, 1200
    lay = Image.new('RGBA', (P(cw), P(ch)), (0, 0, 0, 0)); pen = Pen(lay)
    cx = 300; base = 1150; bob = st.get('bob', 0)
    # pernas
    for sg in (-1, 1):
        pen.limb([(cx + sg * 40, 820 + bob), (cx + sg * 48, base - 30)], sp['pants'], 26)
        pen.ell(cx + sg * 58, base - 18, 40, 20, (30, 30, 34))
    # corpo (feijão)
    pen.rect(cx - 120, 520 + bob, cx + 120, 860 + bob, sp['shirt'], r=100)
    if sp.get('apron'):
        pen.rect(cx - 80, 640 + bob, cx + 80, 860 + bob, sp['apron'], r=30)
    if name == 'mum':  # camisola de malha (riscas)
        for y in range(600, 840, 50):
            pen.line([(cx - 105, y + bob), (cx + 105, y + bob)], (180, 120, 190), 8)
    # braços
    for sg in (-1, 1):
        pose = st.get('arm_r' if sg > 0 else 'arm_l', 'down')
        sh = (cx + sg * 110, 580 + bob)
        if pose == 'phone':
            el, ha = (cx + sg * 190, 690 + bob), (cx + sg * 95, 430 + bob)
        elif pose == 'up':
            el, ha = (cx + sg * 200, 470 + bob), (cx + sg * 230, 330 + bob)
        elif pose == 'hip':
            el, ha = (cx + sg * 200, 660 + bob), (cx + sg * 120, 740 + bob)
        else:
            el, ha = (cx + sg * 160, 700 + bob), (cx + sg * 170, 820 + bob)
        pen.limb([sh, el, ha], sp['shirt'], 34)
        pen.ell(ha[0], ha[1], 26, 26, sp['skin'])
        if pose == 'phone':
            pen.rect(ha[0] - 16, ha[1] - 70, ha[0] + 24, ha[1] + 10, (30, 30, 36), r=8)
    # cabeça
    hx, hy = cx, 360 + bob
    if sp['style'] == 'long':
        pen.rect(hx - 150, hy - 90, hx + 150, hy + 230, sp['hair'], r=90)
    if sp['style'] == 'pony':
        pen.ell(hx + 150, hy - 20, 60, 90, sp['hair'])
    pen.ell(hx, hy, 140, 150, sp['skin'])
    # cabelo
    hc = sp['hair']
    if sp['style'] == 'spiky':
        pts = [(hx - 145, hy - 30)]
        for k in range(7):
            x = hx - 140 + k * 46
            pts += [(x + 10, hy - 150 - 30 * (k % 2)), (x + 40, hy - 120)]
        pts += [(hx + 145, hy - 30), (hx + 100, hy - 90), (hx - 100, hy - 90)]
        pen.poly(pts, hc)
    elif sp['style'] == 'curly':
        for k in range(9):
            a = math.pi + k * math.pi / 8
            pen.ell(hx + 130 * math.cos(a), hy - 40 + 110 * math.sin(a), 50, 50, hc)
    else:
        pen.poly(bez((hx - 145, hy + 10), (hx - 120, hy - 190), (hx + 20, hy - 150), 14) + bez((hx + 20, hy - 150), (hx + 160, hy - 150), (hx + 145, hy + 10), 14) +
                 [(hx + 110, hy - 70), (hx - 40, hy - 100), (hx - 110, hy - 60)], hc)
    # cara
    lk = st.get('look', 0)
    for sg in (-1, 1):
        ex, ey = hx + sg * 48 + lk * 12, hy + 5
        if st.get('blink'):
            pen.line([(ex - 16, ey), (ex + 16, ey)], OUTL, 7)
        else:
            r = 22 if st.get('shock') else 16
            pen.ell(ex, ey, r, r * 1.15, (255, 255, 255), ow=5)
            pen.ell(ex + lk * 5, ey + 3, r * 0.5, r * 0.55, (25, 20, 20), ow=0)
        b = st.get('brow', 0)
        pen.line([(ex - 22, ey - 40 - (10 if st.get('shock') else 0) + sg * b * 8), (ex + 22, ey - 44 - (10 if st.get('shock') else 0) - sg * b * 8)], OUTL, 8)
    m = st.get('mouth', 0); my = hy + 75
    if m > 0.12:
        pen.ell(hx, my, 22 + 6 * m, 8 + 26 * m, (110, 30, 40), ow=5)
    elif st.get('smile'):
        pen.line(bez((hx - 40, my - 6), (hx, my + 30), (hx + 40, my - 6), 10), OUTL, 7)
    elif st.get('sweat') or st.get('nervous'):
        pen.line([(hx - 30, my), (hx - 15, my - 8), (hx, my), (hx + 15, my - 8), (hx + 30, my)], OUTL, 6)
    else:
        pen.line([(hx - 26, my), (hx + 26, my)], OUTL, 7)
    pen.ell(hx - 80, hy + 50, 18, 10, (240, 150, 150), ow=0); pen.ell(hx + 80, hy + 50, 18, 10, (240, 150, 150), ow=0)
    if st.get('sweat'):
        pen.poly([(hx + 150, hy - 60), (hx + 168, hy - 20), (hx + 150, hy - 5), (hx + 132, hy - 20)], (140, 200, 255), ow=4)
    if flip:
        lay = lay.transpose(Image.FLIP_LEFT_RIGHT)
    # contorno branco "autocolante"
    a = lay.split()[3]
    small = a.resize((a.width // 4, a.height // 4))
    border = small.filter(ImageFilter.MaxFilter(5)).resize(a.size, Image.BILINEAR).point(lambda v: 255 if v > 90 else 0)
    stick = Image.new('RGBA', lay.size, (255, 255, 255, 0)); stick.putalpha(border)
    stick.alpha_composite(lay)
    return stick


def place(im, sticker, fx, fy, scale):
    """Coloca o boneco com os pés em (fx, fy) (unidades) com sombra no chão."""
    s = sticker.resize((int(sticker.width * scale), int(sticker.height * scale)), Image.BICUBIC)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    sd.ellipse([P(fx - 150 * scale), P(fy - 25 * scale), P(fx + 150 * scale), P(fy + 25 * scale)], fill=(0, 0, 0, 110))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(P(10))))
    im.alpha_composite(s, (int(P(fx) - s.width / 2), int(P(fy) - s.height * (1150 / 1200))))


def lie_sign(im, cx, cy, k, big=1.0):
    """Placa 'LIE' que salta (k = 0..1 da animação)."""
    if k <= 0: return
    pop = 1 + 0.35 * math.sin(min(1, k * 3) * math.pi) if k < 0.34 else 1
    s = big * pop * min(1, k * 4)
    pen = Pen(im); w, h = 300 * s, 150 * s
    pen.poly([(cx - 30 * s, cy + h / 2 - 4), (cx, cy + h / 2 + 50 * s), (cx + 30 * s, cy + h / 2 - 4)], (230, 40, 50), ow=6)
    pen.rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, (230, 40, 50), r=26 * s, ow=8)
    f = ImageFont.truetype(F_LIE.path, max(8, int(F_LIE.size * s)))
    d = ImageDraw.Draw(im); tw = d.textlength('LIE', font=f)
    d.text((P(cx) - tw / 2, P(cy) - f.size * 0.62), 'LIE', font=f, fill=(255, 255, 255))


def speak(t, who):
    for ln in tl:
        if ln['who'] == who and ln['start'] <= t <= ln['end']: return True
    return False


def scene_at(t):
    cur = tl[0]
    for ln in tl:
        if t >= ln['start'] - 0.15: cur = ln
    return cur


def lie_k(t, idx):
    t0 = tl[idx]['end'] + 0.05
    return max(0, min(1, (t - t0) / 0.6)) if t >= t0 else 0


def frame(i):
    t = i / FPS; e = float(env[min(i, len(env) - 1)])
    ln = scene_at(t); sc = ln['scene']
    im = BG[sc].convert('RGBA')
    st = lambda who, **kw: dict(dict(mouth=e if speak(t, who) else 0, blink=((t + len(who) * 0.7) % 3.8) < 0.12, bob=math.sin(t * 3 + len(who)) * 4), **kw)
    if sc in ('street', 'street2'):
        if sc == 'street':
            place(im, draw_char('guy', st('guy', smile=True)), 540, 1700, 1.05)
            k = max(0, min(1, (t - (tl[0]['start'] + 2.3)) / 0.6))
            lie_sign(im, 540, 380, k)
        else:
            k = lie_k(t, 3)
            place(im, draw_char('guy', st('guy', arm_r='phone', sweat=k > 0, nervous=k > 0, look=-1 if k > 0 else 0)), 520, 1700, 1.05)
            lie_sign(im, 540, 380, k)
            if k > 0.4:  # transeunte que olha
                place(im, draw_char('mum', st('x', shock=True, look=-1)), 900, 1450, 0.6)
    elif sc == 'cafe':
        k = lie_k(t, 2)
        place(im, draw_char('girl1', st('girl1', smile=k == 0, brow=1 if k > 0 else 0, look=-1, arm_r='hip' if k > 0 else 'down')), 790, 1640, 0.95)
        place(im, draw_char('guy', st('guy', smile=k == 0 and not speak(t, 'guy'), sweat=k > 0, look=1)), 300, 1720, 1.0)
        lie_sign(im, 300, 420, k)
    elif sc == 'home':
        k = lie_k(t, 5)
        place(im, draw_char('mum', st('mum', smile=k == 0, shock=k > 0, look=-1, arm_l='up' if k > 0 else 'down')), 790, 1680, 0.95)
        place(im, draw_char('guy', st('guy', smile=k == 0 and not speak(t, 'guy'), sweat=k > 0, look=1)), 300, 1720, 1.0)
        lie_sign(im, 300, 420, k, big=1.6)
    elif sc == 'date':
        place(im, draw_char('gf', st('gf', look=-1, smile=not speak(t, 'gf'))), 790, 1660, 0.95)
        g = draw_char('guy', st('guy', mouth=0.5 if t > tl[6]['end'] else 0, sweat=True, shock=t > tl[6]['end'], look=1))
        place(im, g, 300, 1720, 1.0)
        if t > tl[7]['start']:  # a placa começa a aparecer... e corta
            k = max(0, min(1, (t - tl[7]['start']) / 0.6))
            pen = Pen(im); s = k
            pen.rect(300 - 150 * s, 420 - 75 * s, 300 + 150 * s, 420 + 75 * s, (255, 255, 255), r=26 * s, ow=8)
            f = ImageFont.truetype(F_LIE.path, max(8, int(F_LIE.size * s)))
            d = ImageDraw.Draw(im); tw = d.textlength('???', font=f)
            d.text((P(300) - tw / 2, P(420) - f.size * 0.62), '???', font=f, fill=(20, 20, 24))
    # etiqueta da série
    d = ImageDraw.Draw(im)
    txt = 'WHAT IF… EP.1'; tw = d.textlength(txt, font=F_TAG)
    d.rounded_rectangle([P(40), P(40), P(80) + tw, P(126)], radius=P(14), fill=(20, 20, 24))
    d.text((P(60), P(46)), txt, font=F_TAG, fill=(255, 214, 10))
    for a, b, txt, who in caps:
        if a <= t < b:
            draw_caption(im, txt, F_CAP); break
    # micro zoom
    z = 1 + 0.04 * min(1, (t - ln['start']) / 3)
    im = im.convert('RGB')
    big = im.resize((int(P(W) * z), int(P(H) * z)), Image.BILINEAR)
    ox, oy = (big.width - P(W)) // 2, (big.height - P(H)) // 2
    return big.crop((ox, oy, ox + P(W), oy + P(H))).resize((W, H), Image.LANCZOS)


if __name__ == '__main__':
    only = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else None
    fd = os.path.join(OUT, 'frames'); os.makedirs(fd, exist_ok=True)
    for i in (only or range(NF)):
        frame(i).save(os.path.join(fd, 'f_%05d.png' % i))
    print('frames', NF, 'dur', round(dur, 2), [(l['scene'], l['start'], l['end']) for l in tl])
