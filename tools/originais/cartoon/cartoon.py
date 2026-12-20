"""Animação 2D plana estilo "cartoon de histórias" (personagens com cara, boca a falar, legendas grandes).
Desenhado em PIL a 2x e reduzido (contornos suaves). Personagens genéricos: nunca a cara de uma pessoa real.

Uso: python3 cartoon.py PASTA   (PASTA tem lines.json; gera voz Kokoro, frames e PASTA/out.mp4)
"""
import json, math, os, subprocess, sys
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont

K = 2                       # supersampling
W, H = 1080, 1920           # saída
FPS = 30
OUTL = (40, 32, 30)         # cor do contorno
OW = 5                      # espessura do contorno (unidades de 1080)
FONTS = '/home/user/beetingapp/tools/pipeline/brand/fonts/'
YEL = (255, 214, 10)


def P(v):  # unidades -> pixels do canvas 2x
    return int(round(v * K))


class Pen:
    def __init__(self, im):
        self.d = ImageDraw.Draw(im)

    def ell(self, cx, cy, rx, ry, fill, ow=OW, outline=OUTL):
        self.d.ellipse([P(cx - rx), P(cy - ry), P(cx + rx), P(cy + ry)], fill=fill,
                       outline=outline if ow else None, width=P(ow) if ow else 0)

    def rect(self, x0, y0, x1, y1, fill, r=0, ow=OW, outline=OUTL):
        self.d.rounded_rectangle([P(x0), P(y0), P(x1), P(y1)], radius=P(r), fill=fill,
                                 outline=outline if ow else None, width=P(ow) if ow else 0)

    def poly(self, pts, fill, ow=OW, outline=OUTL):
        q = [(P(x), P(y)) for x, y in pts]
        self.d.polygon(q, fill=fill)
        if ow:
            self.d.line(q + [q[0]], fill=outline, width=P(ow), joint='curve')

    def line(self, pts, col=OUTL, w=OW):
        self.d.line([(P(x), P(y)) for x, y in pts], fill=col, width=P(w), joint='curve')
        for x, y in (pts[0], pts[-1]):
            r = w / 2
            self.d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=col)

    def limb(self, pts, col, w):
        self.line(pts, OUTL, w + 2 * OW)
        self.line(pts, col, w)

    def arc(self, cx, cy, rx, ry, a0, a1, col=OUTL, w=OW):
        self.d.arc([P(cx - rx), P(cy - ry), P(cx + rx), P(cy + ry)], a0, a1, fill=col, width=P(w))


def bez(p0, p1, p2, n=16):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in [i / n for i in range(n + 1)]]


# ---------------- personagem ----------------
def face(pen, cx, cy, s, st, spec):
    """Cabeça centrada em (cx, cy); s = escala; st = estado (mouth 0..1, blink, brows, look)."""
    skin = spec['skin']
    hw, hh = 78 * s, 96 * s
    # pescoço
    pen.rect(cx - 26 * s, cy + 60 * s, cx + 26 * s, cy + 125 * s, skin, r=6 * s)
    # orelhas
    for sg in (-1, 1):
        pen.ell(cx + sg * hw * 0.98, cy + 8 * s, 15 * s, 22 * s, skin)
    # cabelo de trás (carrapito/cabelo comprido)
    if spec.get('hair') == 'bun':
        pen.ell(cx + 4 * s, cy - hh - 28 * s, 40 * s, 34 * s, spec['hair_col'])
    # cara (oval com queixo mais estreito)
    pts = []
    for i in range(48):
        a = 2 * math.pi * i / 48
        x, y = math.cos(a), math.sin(a)
        k = 1 - 0.18 * max(0, y) ** 2
        pts.append((cx + hw * x * k, cy + hh * y))
    pen.poly(pts, skin)
    # bochechas
    for sg in (-1, 1):
        pen.ell(cx + sg * 44 * s, cy + 34 * s, 14 * s, 8 * s, spec.get('cheek', (236, 150, 140)), ow=0)
    # olhos
    ey = cy - 4 * s; ex = 33 * s
    lx, ly = st.get('look', (0, 0))
    if spec.get('glasses'):
        for sg in (-1, 1):
            pen.rect(cx + sg * ex - 28 * s, ey - 18 * s, cx + sg * ex + 28 * s, ey + 18 * s, (22, 24, 30), r=12 * s)
            pen.line([(cx + sg * ex - 14 * s, ey - 9 * s), (cx + sg * ex - 2 * s, ey - 12 * s)], (120, 130, 150), 4 * s)
        pen.line([(cx - 6 * s, ey - 4 * s), (cx + 6 * s, ey - 4 * s)], OUTL, 4 * s)
        for sg in (-1, 1):
            pen.line([(cx + sg * (ex + 28 * s), ey - 6 * s), (cx + sg * hw * 0.98, ey - 2 * s)], OUTL, 4 * s)
    else:
        for sg in (-1, 1):
            exx = cx + sg * ex
            if st.get('blink'):
                pen.arc(exx, ey, 18 * s, 8 * s, 10, 170, OUTL, 5 * s)
                continue
            open_ = 1.25 if st.get('shock') else 1.0
            pen.ell(exx, ey, 20 * s * open_, 17 * s * open_, (255, 255, 255), ow=4 * s)
            pr = 10 * s * (0.85 if st.get('shock') else 1)
            pen.ell(exx + lx * 6 * s, ey + ly * 4 * s, pr, pr, spec.get('eye', (95, 70, 50)), ow=0)
            pen.ell(exx + lx * 6 * s, ey + ly * 4 * s, pr * 0.5, pr * 0.5, (20, 15, 15), ow=0)
            pen.ell(exx + lx * 6 * s + 3 * s, ey + ly * 4 * s - 4 * s, 3 * s, 3 * s, (255, 255, 255), ow=0)
            if spec.get('lashes'):
                for k_ in range(3):
                    x0 = exx + sg * (12 + k_ * 4) * s
                    pen.line([(x0, ey - 15 * s * open_), (x0 + sg * 7 * s, ey - 22 * s * open_)], OUTL, 3 * s)
    # sobrancelhas
    by = ey - (34 if st.get('shock') else 28) * s
    tilt = st.get('brow', 0)  # >0 zangado, <0 preocupado
    for sg in (-1, 1):
        x0, x1 = cx + sg * 16 * s, cx + sg * 50 * s
        pen.line([(x0, by - 2 * s + tilt * 8 * s), (x1, by + 2 * s - tilt * 4 * s)], spec['hair_col'], 7 * s)
    # nariz
    pen.line(bez((cx + 2 * s, cy + 8 * s), (cx + 12 * s, cy + 30 * s), (cx - 2 * s, cy + 32 * s), 8), OUTL, 4 * s)
    # boca
    m = st.get('mouth', 0.0); my = cy + 58 * s
    if m < 0.12:
        sm = st.get('smile', 0)
        pen.line(bez((cx - 20 * s, my), (cx, my + (4 + 10 * sm) * s), (cx + 20 * s, my), 10), OUTL, 4.5 * s)
    else:
        mw, mh = (16 + 6 * m) * s, (6 + 20 * m) * s
        pen.ell(cx, my + mh * 0.3, mw, mh, (120, 30, 40), ow=4 * s)
        pen.ell(cx, my + mh * 0.85, mw * 0.6, mh * 0.35, (225, 110, 120), ow=0)
        pen.rect(cx - mw * 0.6, my + mh * 0.3 - mh + 3 * s, cx + mw * 0.6, my + mh * 0.3 - mh + 9 * s, (255, 255, 255), ow=0)
    # cabelo da frente
    hc = spec['hair_col']
    if spec.get('hair') == 'slick':
        pts = bez((cx - hw * 1.02, cy - 10 * s), (cx - hw * 1.1, cy - hh * 1.25), (cx + 10 * s, cy - hh * 1.12), 14) + \
              bez((cx + 10 * s, cy - hh * 1.12), (cx + hw * 1.15, cy - hh * 1.1), (cx + hw * 1.02, cy - 10 * s), 14) + \
              bez((cx + hw * 1.02, cy - 10 * s), (cx + hw * 0.9, cy - hh * 0.62), (cx - 10 * s, cy - hh * 0.72), 12) + \
              bez((cx - 10 * s, cy - hh * 0.72), (cx - hw * 0.75, cy - hh * 0.68), (cx - hw * 1.02, cy - 10 * s), 12)
        pen.poly(pts, hc)
        pen.line(bez((cx - 30 * s, cy - hh * 1.05), (cx + 20 * s, cy - hh * 0.95), (cx + hw * 0.8, cy - hh * 0.75), 10), (90, 75, 65), 3 * s)
    elif spec.get('hair') == 'bun':
        pts = bez((cx - hw * 1.02, cy + 6 * s), (cx - hw * 1.12, cy - hh * 1.2), (cx, cy - hh * 1.08), 14) + \
              bez((cx, cy - hh * 1.08), (cx + hw * 1.12, cy - hh * 1.2), (cx + hw * 1.02, cy + 6 * s), 14) + \
              bez((cx + hw * 1.02, cy + 6 * s), (cx + hw * 0.7, cy - hh * 0.75), (cx, cy - hh * 0.78), 12) + \
              bez((cx, cy - hh * 0.78), (cx - hw * 0.7, cy - hh * 0.75), (cx - hw * 1.02, cy + 6 * s), 12)
        pen.poly(pts, hc)
        if spec.get('hat'):
            pen.rect(cx - 50 * s, cy - hh * 1.22, cx + 50 * s, cy - hh * 0.98, spec['hat'], r=10 * s)
            pen.rect(cx - 50 * s, cy - hh * 1.04, cx + 50 * s, cy - hh * 0.98, spec.get('trim', YEL), ow=0)


def body_suit(pen, cx, top, s, spec, pose):
    """Tronco de fato a partir dos ombros (top). pose: dict com braços."""
    jw = 120 * s
    shirt, jacket, tie = (245, 245, 240), spec['jacket'], spec.get('tie', (30, 30, 36))
    pts = [(cx - jw, top + 40 * s), (cx - jw * 0.95, top + 5 * s), (cx - 30 * s, top - 5 * s), (cx + 30 * s, top - 5 * s),
           (cx + jw * 0.95, top + 5 * s), (cx + jw, top + 40 * s), (cx + jw * 1.05, top + 420 * s), (cx - jw * 1.05, top + 420 * s)]
    pen.poly(pts, jacket)
    pen.poly([(cx - 30 * s, top - 4 * s), (cx + 30 * s, top - 4 * s), (cx, top + 130 * s)], shirt)
    pen.poly([(cx - 9 * s, top + 8 * s), (cx + 9 * s, top + 8 * s), (cx + 13 * s, top + 110 * s), (cx, top + 128 * s), (cx - 13 * s, top + 110 * s)], tie)
    for sg in (-1, 1):
        pen.poly([(cx + sg * 30 * s, top - 4 * s), (cx + sg * 62 * s, top + 4 * s), (cx + sg * 34 * s, top + 70 * s), (cx + sg * 4 * s, top + 140 * s)], jacket)


def body_dress(pen, cx, top, s, spec):
    jw = 105 * s
    pts = [(cx - jw, top + 40 * s), (cx - jw * 0.95, top + 5 * s), (cx - 28 * s, top - 5 * s), (cx + 28 * s, top - 5 * s),
           (cx + jw * 0.95, top + 5 * s), (cx + jw, top + 40 * s), (cx + jw * 0.85, top + 330 * s),
           (cx + jw * 1.2, top + 620 * s), (cx - jw * 1.2, top + 620 * s), (cx - jw * 0.85, top + 330 * s)]
    pen.poly(pts, spec['dress'])
    pen.poly([(cx - 28 * s, top - 4 * s), (cx + 28 * s, top - 4 * s), (cx, top + 60 * s)], spec['skin'])
    pen.rect(cx - jw * 0.86, top + 300 * s, cx + jw * 0.86, top + 322 * s, spec.get('trim', YEL), ow=3 * s)
    for sg in (-1, 1):  # pernas
        pen.limb([(cx + sg * 40 * s, top + 610 * s), (cx + sg * 42 * s, top + 820 * s)], spec['skin'], 34 * s)
        pen.ell(cx + sg * 46 * s, top + 836 * s, 34 * s, 16 * s, (30, 30, 36))


def arm(pen, sh, el, ha, col, skin, s, hand_open=False):
    pen.limb([sh, el, ha], col, 44 * s)
    pen.ell(ha[0], ha[1], 22 * s, 20 * s, skin)
    if hand_open:
        for k_ in range(4):
            a = -1.9 + k_ * 0.35
            pen.limb([ha, (ha[0] + 30 * s * math.cos(a), ha[1] + 30 * s * math.sin(a))], skin, 10 * s)


# ---------------- áudio ----------------
def build_voice(folder, lines):
    from kokoro_onnx import Kokoro
    M = '/home/user/beetingapp/tools/originais/models/'
    k = Kokoro(M + 'kokoro-v1.0.onnx', M + 'voices-v1.0.bin')
    sr = 24000; out = [np.zeros(int(sr * 0.3))]; t = 0.3; tl = []
    for ln in lines:
        a, sr = k.create(ln['text'], voice=ln.get('voice', 'am_echo'), speed=ln.get('speed', 1.25), lang=ln.get('lang', 'en-us'))
        tl.append(dict(ln, start=round(t, 3), end=round(t + len(a) / sr, 3)))
        gap = ln.get('gap', 0.3)
        out += [a, np.zeros(int(sr * gap))]; t += len(a) / sr + gap
    wav = np.concatenate(out); sf.write(os.path.join(folder, 'voice.wav'), wav, sr)
    json.dump(tl, open(os.path.join(folder, 'timeline.json'), 'w'), indent=1)
    # envelope por frame (para a boca)
    n = int(math.ceil(len(wav) / sr * FPS))
    env = np.array([np.sqrt(np.mean(wav[int(i * sr / FPS):int((i + 1) * sr / FPS)] ** 2) + 1e-9) for i in range(n)])
    env = np.clip(env / (np.percentile(env, 95) + 1e-9), 0, 1)
    return tl, env, len(wav) / sr


def caption_chunks(tl):
    """Legendas em blocos de 2–3 palavras, distribuídos pela duração de cada linha."""
    ch = []
    for ln in tl:
        words = ln['text'].replace('…', '… ').split()
        groups, cur = [], []
        for w in words:
            cur.append(w)
            if len(cur) == 3 or w[-1] in '.,?!…':
                groups.append(' '.join(cur)); cur = []
        if cur: groups.append(' '.join(cur))
        tot = sum(len(g) for g in groups); t = ln['start']; dur = ln['end'] - ln['start']
        for g in groups:
            d = dur * len(g) / tot
            ch.append((t, t + d, g.upper().strip(' ,'), ln.get('who', 'narr'))); t += d
    return ch


def draw_caption(im, text, font):
    d = ImageDraw.Draw(im)
    w = d.textlength(text, font=font)
    if w > P(980):
        font = ImageFont.truetype(font.path, int(font.size * P(980) / w)); w = d.textlength(text, font=font)
    x, y = (P(W) - w) / 2, P(1260)
    d.text((x, y), text, font=font, fill=(235, 255, 252), stroke_width=P(9), stroke_fill=(20, 22, 26))
