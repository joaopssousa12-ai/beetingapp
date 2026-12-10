# gridcheck.py OUT.jpg CAPA1.jpg CAPA2.jpg ... — pré-visualização das capas como aparecem na grelha do perfil
# (recorte 3:4 central, ~ tamanho de telemóvel) para testar legibilidade e coerência entre capas.
import sys
from PIL import Image
out, fs = sys.argv[1], sys.argv[2:]
tw, th = 180, 240
sheet = Image.new('RGB', (3 * tw + 8, ((len(fs) + 2) // 3) * (th + 4)), 'white')
for k, f in enumerate(fs):
    im = Image.open(f).convert('RGB').crop((0, 240, 1080, 1680)).resize((tw, th), Image.LANCZOS)
    sheet.paste(im, ((k % 3) * (tw + 4), (k // 3) * (th + 4)))
sheet.save(out, quality=90)
