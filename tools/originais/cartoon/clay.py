"""Motor 'plasticina' (claymation) 2D: cada forma ganha volume (normais a partir da distância à borda),
luz suave, textura de massa e sombra. Stop-motion a 12 fps com tremura. Tudo grátis, só CPU."""
import math
import numpy as np, cv2
from PIL import Image, ImageDraw

LIGHT = np.array([-0.45, -0.65, 0.62]); LIGHT = LIGHT / np.linalg.norm(LIGHT)
_rng = np.random.default_rng(5)
_NOISE = cv2.GaussianBlur(_rng.normal(0, 1, (4200, 2600)).astype(np.float32), (0, 0), 1.6)
_NOISE2 = cv2.GaussianBlur(_rng.normal(0, 1, (4200, 2600)).astype(np.float32), (0, 0), 7)


class Clay:
    def __init__(self, w, h, bg=(200, 190, 170)):
        self.w, self.h = w, h
        self.img = np.zeros((h, w, 3), np.float32); self.img[:] = np.array(bg, np.float32) / 255
        self.jit = (0, 0)

    def _shape(self, draw_fn, bbox, col, bevel=18, shadow=True, gloss=0.18, flat=False):
        x0, y0, x1, y1 = [int(v) for v in bbox]
        pad = int(bevel + 30); x0 -= pad; y0 -= pad; x1 += pad; y1 += pad
        jx, jy = self.jit; x0 += jx; x1 += jx; y0 += jy; y1 += jy
        w, h = x1 - x0, y1 - y0
        if w <= 2 or h <= 2: return
        m = Image.new('L', (w * 2, h * 2), 0)
        draw_fn(ImageDraw.Draw(m), lambda x, y: ((x + jx - x0) * 2, (y + jy - y0) * 2))
        m = np.asarray(m.resize((w, h), Image.BILINEAR), np.float32) / 255
        mb = (m > 0.5).astype(np.uint8)
        if mb.sum() == 0: return
        # recorte no ecrã
        sx0, sy0 = max(0, x0), max(0, y0); sx1, sy1 = min(self.w, x1), min(self.h, y1)
        if sx1 <= sx0 or sy1 <= sy0: return
        cx0, cy0 = sx0 - x0, sy0 - y0; cx1, cy1 = cx0 + (sx1 - sx0), cy0 + (sy1 - sy0)
        region = self.img[sy0:sy1, sx0:sx1]
        if shadow:  # sombra suave deslocada para baixo-direita
            sh = cv2.GaussianBlur(m, (0, 0), 9)
            sh = np.roll(np.roll(sh, 10, 0), 8, 1)[cy0:cy1, cx0:cx1]
            region *= (1 - 0.33 * sh)[..., None]
        if flat:
            z = np.ones_like(m)
        else:
            d = cv2.distanceTransform(mb, cv2.DIST_L2, 5)
            hgt = np.clip(d / bevel, 0, 1); z = np.sqrt(1 - (1 - hgt) ** 2) * bevel
        gx = cv2.Sobel(z, cv2.CV_32F, 1, 0, ksize=5) / 16; gy = cv2.Sobel(z, cv2.CV_32F, 0, 1, ksize=5) / 16
        n = np.dstack([-gx, -gy, np.ones_like(z)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
        diff = np.clip((n * LIGHT).sum(2), 0, 1)
        r = 2 * diff[..., None] * n - LIGHT; spec = np.clip(r[..., 2], 0, 1) ** 24 * gloss
        nz = _NOISE[y0 % 800:y0 % 800 + h, x0 % 600:x0 % 600 + w] * 0.035 + _NOISE2[y0 % 800:y0 % 800 + h, x0 % 600:x0 % 600 + w] * 0.06
        c = np.array(col, np.float32) / 255
        shade = (0.42 + 0.68 * diff)[..., None] * c * (1 + nz[..., None]) + spec[..., None]
        a = cv2.GaussianBlur(m, (0, 0), 0.8)[cy0:cy1, cx0:cx1][..., None]
        region[:] = region * (1 - a) + np.clip(shade[cy0:cy1, cx0:cx1], 0, 1) * a

    # primitivas (coordenadas de ecrã)
    def ell(self, cx, cy, rx, ry, col, bevel=None, **kw):
        bevel = bevel or min(rx, ry) * 0.9
        self._shape(lambda d, T: d.ellipse([*T(cx - rx, cy - ry), *T(cx + rx, cy + ry)], fill=255), (cx - rx, cy - ry, cx + rx, cy + ry), col, bevel, **kw)

    def rect(self, x0, y0, x1, y1, col, r=20, bevel=16, **kw):
        self._shape(lambda d, T: d.rounded_rectangle([*T(x0, y0), *T(x1, y1)], radius=r * 2, fill=255), (x0, y0, x1, y1), col, bevel, **kw)

    def poly(self, pts, col, bevel=14, **kw):
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        self._shape(lambda d, T: d.polygon([T(x, y) for x, y in pts], fill=255), (min(xs), min(ys), max(xs), max(ys)), col, bevel, **kw)

    def worm(self, pts, col, w, **kw):  # "salsicha" de plasticina (braços, pernas, óculos)
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]

        def fn(d, T):
            q = [T(x, y) for x, y in pts]
            d.line(q, fill=255, width=int(w * 2), joint='curve')
            for x, y in q:
                d.ellipse([x - w, y - w, x + w, y + w], fill=255)
        self._shape(fn, (min(xs) - w, min(ys) - w, max(xs) + w, max(ys) + w), col, w * 0.5, **kw)

    def ring(self, cx, cy, r, col, w, **kw):
        def fn(d, T):
            a, b = T(cx - r, cy - r), T(cx + r, cy + r)
            d.ellipse([*a, *b], outline=255, width=int(w * 2))
        self._shape(fn, (cx - r - w, cy - r - w, cx + r + w, cy + r + w), col, w * 0.5, **kw)

    def to_image(self):
        out = (np.clip(self.img, 0, 1) * 255).astype(np.uint8)
        return Image.fromarray(out)
