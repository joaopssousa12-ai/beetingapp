"""test_covers.py ID:CAPA_APROVADA.jpg ... — regera a capa de cada clip com o pipeline (mesma chamada que o prod.py)
e compara pixel a pixel com a capa aprovada. Não altera nada: escreve só em prod/work/test_covers/."""
import sys, os, json, subprocess
from PIL import Image, ImageChops
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(f'{R}/prod/clips.json')); out = f'{R}/prod/work/test_covers'; os.makedirs(out, exist_ok=True); bad = 0
for arg in sys.argv[1:]:
    cid, ref = arg.split(':', 1); c = C[cid]; cv = c['cover']
    style = {'name': 'PermanentMarker.ttf', 'tf': 'Anton.ttf', 'ts': 190}
    for k in ('z', 'y0', 'y', 'ns', 'ts', 'zoom', 'fx', 'fy', 'ac', 'cool', 'sat'):
        if k in cv: style[k] = cv[k]
    style['v'] = cv.get('v', 2); f = f'{out}/{cid}.jpg'
    subprocess.run([sys.executable, '-I', f'{R}/tools/cover2.py', os.path.join(R, c['src']), str(cv['t']), str(cv['xs']), f,
                    cv['name'], cv['title'], json.dumps(style)], cwd=R, check=True, capture_output=True)
    a, b = Image.open(f).convert('RGB'), Image.open(ref).convert('RGB')
    if a.size != b.size: print(f'{cid}: TAMANHO DIFERENTE {a.size} vs {b.size}'); bad += 1; continue
    d = ImageChops.difference(a, b).convert('L'); h = d.histogram(); n = sum(h)
    mean = sum(i * v for i, v in enumerate(h)) / n; p99 = next(i for i in range(256) if sum(h[:i + 1]) >= 0.99 * n)
    ok = mean < 1.0 and p99 <= 8   # só ruído de recompressão JPEG
    bad += not ok; print(f'{cid}: diferença média {mean:.2f}, p99 {p99} -> {"IGUAL" if ok else "DIFERENTE"}')
sys.exit(1 if bad else 0)
