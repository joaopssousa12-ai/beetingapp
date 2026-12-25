"""Garante que cada clip final está no formato novo (C3/L23).
Uso: python3 scripts/check_c3.py ID [ID...]  -> sai com erro se algum clip não passou pelo c3fix
depois do último prod.py (nesse caso o ficheiro em prod/final/ ainda tem as legendas antigas amarelas)."""
import os, sys
W = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'prod', 'work')
bad = 0
for cid in sys.argv[1:]:
    p, c = f'{W}/{cid}.log', f'{W}/{cid}_c3.log'
    ok = os.path.exists(c) and open(c).read().strip().splitlines()[-1:][0:1] and open(c).read().strip().splitlines()[-1].startswith('ok ')
    fresh = ok and (not os.path.exists(p) or os.path.getmtime(c) >= os.path.getmtime(p))
    print(('OK   ' if fresh else 'FALHA'), cid, '' if fresh else '-> formato antigo: correr c3fix.py e voltar a verificar')
    bad += not fresh
sys.exit(1 if bad else 0)
