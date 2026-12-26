"""Render direto no formato aprovado C3/L23, sem gerar o vídeo antigo (legendas amarelas).
Uso (a partir de tools/pipeline):
  python3 scripts/render_l23.py ID CX "Nome" "Programa" [--keep-cut]
Faz: corte -> áudio (bips + loudness -18) e capa com o próprio código do prod.py -> c3fix -> prod/final/<file>.
CX = centro horizontal do enquadramento (0-1). --keep-cut reaproveita work/ID_cut.mkv (ex.: corte retocado à mão)."""
import json, os, subprocess, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); HERE = P + '/prod'
os.chdir(HERE); sys.path.insert(0, HERE)
cid, cx, name, show = sys.argv[1:5]; keep = '--keep-cut' in sys.argv
import prod
c = prod.CFG[cid]; out = f'{HERE}/final/{c["file"]}'; tmp = f'{HERE}/work/{cid}_l23.mp4'
_run = prod.run
def run(cmd, **kw):
    if cmd[0] == 'ffmpeg' and '-filter_complex' in cmd and cmd[-1] == out:   # só o áudio do render antigo
        i = cmd.index('-filter_complex'); fc = cmd[i + 1]; tail = '[cov][sil][main][mst]concat=n=2:v=1:a=1[ov][oa]'
        assert fc.endswith(tail) and '[0:a]volume=' in fc
        fc = fc[fc.index('[0:a]volume='):-len(tail)] + '[sil][mst]concat=n=2:v=0:a=1[oa]'
        cmd = cmd[:i] + ['-filter_complex', fc, '-map', '[oa]', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', out]
    return _run(cmd, **kw)
prod.run = run
prod.dur_ = prod.dur
log = open(f'{HERE}/work/{cid}.log', 'w')
print('render_l23', cid, file=log); log.flush()
if not keep: prod.stage_cut(cid, c)
fj = f'{HERE}/work/{cid}_frame.json'
if c['mode'] == 'crop': json.dump({'cw': 1200, 'first': 0}, open(fj, 'w'))   # o L23 usa CX fixo, não o tracking
prod.stage_final(cid, c); log.close()
with open(f'{HERE}/work/{cid}_c3.log', 'w') as f:
    subprocess.run([sys.executable, '/home/user/beetingapp/testes_design_v4/c3fix.py', cid, tmp, cx, name, show], stdout=f, stderr=f, check=True)
last = open(f'{HERE}/work/{cid}_c3.log').read().strip().splitlines()[-1:]
if not last or not last[0].startswith('ok '): sys.exit(f'FALHA c3fix {cid}: {last}')
os.replace(tmp, out); print('OK', out)
