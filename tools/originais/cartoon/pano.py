"""Extrai uma vista em perspetiva (vertical 9:16) de um panorama equirretangular CC0 (Poly Haven)."""
import numpy as np, sys
from PIL import Image
def view(src, yaw, pitch=0, hfov=70, w=1080, h=1920):
    pano = np.asarray(Image.open(src).convert('RGB')); PH, PW = pano.shape[:2]
    f = (w / 2) / np.tan(np.radians(hfov) / 2)
    xs, ys = np.meshgrid(np.arange(w) - w / 2, np.arange(h) - h / 2)
    x, y, z = xs, -ys, np.full_like(xs, f, dtype=float)
    p = np.radians(pitch); y2 = y * np.cos(p) + z * np.sin(p); z2 = -y * np.sin(p) + z * np.cos(p)
    lon = np.arctan2(x, z2) + np.radians(yaw); lat = np.arctan2(y2, np.hypot(x, z2))
    u = ((lon / (2 * np.pi) + 0.5) % 1) * (PW - 1); v = (0.5 - lat / np.pi) * (PH - 1)
    return Image.fromarray(pano[v.astype(int).clip(0, PH - 1), u.astype(int).clip(0, PW - 1)])
if __name__ == '__main__':
    src, out = sys.argv[1], sys.argv[2]
    tiles = [view(src, yaw, -5, 75, 270, 480) for yaw in range(0, 360, 45)]
    sh = Image.new('RGB', (270 * 8, 480))
    for i, t in enumerate(tiles): sh.paste(t, (i * 270, 0))
    sh.save(out)
