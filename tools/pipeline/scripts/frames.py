# frames.py SRC T1 T2 ... OUT.jpg — folha de frames candidatos para a capa, com nitidez (variância do Laplaciano).
# Uso na verificação manual: escolher um frame nítido, sem motion blur, que represente o clip.
import sys, subprocess, io
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
src, ts, out = sys.argv[1], [float(x) for x in sys.argv[2:-1]], sys.argv[-1]
F = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf', 22)
tiles = []
for t in ts:
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', src, '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
    if not raw: continue
    im = Image.open(io.BytesIO(raw)).convert('RGB')
    g = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2GRAY); sh = cv2.Laplacian(g, cv2.CV_64F).var()
    th = im.resize((360, int(360 * im.height / im.width))); d = ImageDraw.Draw(th)
    d.rectangle((0, 0, 360, 30), fill=(0, 0, 0)); d.text((6, 3), f'{t:g}s  nitidez {sh:.0f}', font=F, fill=(255, 214, 10))
    tiles.append(th)
cols = 4; h = max(t.height for t in tiles); sheet = Image.new('RGB', (cols * 360, ((len(tiles) + cols - 1) // cols) * h))
for k, t in enumerate(tiles): sheet.paste(t, ((k % cols) * 360, (k // cols) * h))
sheet.save(out, quality=88)
