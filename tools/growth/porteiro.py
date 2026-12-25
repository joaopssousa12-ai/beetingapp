"""Porteiro (25-12-2026, Oráculo): filtro antes de publicar.

Recebe caption, texto dos primeiros 10 s, pessoas, fonte, duração e hora; devolve
P(>=5k), P(<500) e uma decisão "publicar / melhorar / rejeitar" com as razões.

As probabilidades vêm do modelo do score.py (v4: pessoas, lendas, rodagem, talk show UK, hora...)
com o erro honesto do modelo (desvio-padrão dos resíduos leave-one-out, +15%).
Os sinais dos primeiros 10 s (nome dito, premissa do anfitrião) NÃO mexem nas probabilidades:
na validação temporal (n=44) não melhoraram as duas probabilidades ao mesmo tempo (Brier 0,226→0,217
para >=5k, mas 0,122→0,127 para <500). Aparecem como razões de "melhorar".

Uso:
  python3 tools/growth/porteiro.py validar                 # validação temporal (só o passado prevê o futuro)
  python3 tools/growth/porteiro.py agendados [DESDE]        # clips agendados no publicacoes.csv (data >= DESDE, AAAA-MM-DD)
  python3 tools/growth/porteiro.py backlog FICHEIRO...      # candidatos (lista JSON ou {"candidatos": [...]})
  python3 tools/growth/porteiro.py um '{"caption": "...", "t10": "...", "duracao_s": 60, "hora_utc": 19}'

Só avisa. Não muda agendamentos nem regras.
"""
import csv
import datetime as dt
import glob
import json
import math
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import score  # noqa: E402

PROD = os.path.join(HERE, '..', 'pipeline', 'prod')
L5, L500 = math.log10(5000), math.log10(500)
# limiares escolhidos na validação temporal de 25-12 (n=44): P(<500)>=0,4 travou 7 de 10 flops e 0 virais
REJ_P500 = 0.40
PUB_P5 = 0.30
WEAK_SRC = re.compile(r"club shay shay|clubshayshay|rogan|modern wisdom|modernwisdom|diary of a ceo|diaryofaceo|armchair", re.I)
PREMISE = re.compile(r"\b(is it true|i heard|is the story|tell (me|us)|the story (about|of)|what happened|you (were|was|turned|ever)|"
                     r"did (he|she|you)|there's a story|one of your)\b", re.I)
SETUP = re.compile(r"^\s*(i remember|my (father|dad|mother|mum|mom)|when i was|so i|i was thinking|i grew up)", re.I)


def _phi(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


_CACHE = {}


def _model():
    """Pesos do score.py treinados com todos os vídeos >=48 h + sigma honesto (LOO)."""
    if 'w' not in _CACHE:
        R = score.dataset()
        X = np.array([score.feats(r['title'], r['dur'], r.get('ts')) for r in R])
        y = np.array([math.log10((r['views'] or 0) + 1) for r in R])
        w = score._fit(X, y)
        loo = np.array([y[i] - X[i] @ score._fit(np.delete(X, i, 0), np.delete(y, i)) for i in range(len(y))])
        _CACHE.update(w=w, sigma=float(np.std(loo)) * 1.15, n=len(y))
    return _CACHE['w'], _CACHE['sigma']


def _ts_for_hour(hora_utc, dia=None):
    d = dia or dt.date(2026, 12, 29)
    return int(dt.datetime(d.year, d.month, d.day, int(hora_utc), 0, tzinfo=dt.timezone.utc).timestamp())


def avaliar(caption='', t10=None, pessoas='', fonte='', duracao_s=60, hora_utc=19, dia=None, w=None, sigma=None):
    """Devolve dict com p5, p500, previsao, decisao e razoes. t10=None quando ainda não há transcrição."""
    if w is None:
        w, sigma = _model()
    texto = f"{caption} {pessoas} {fonte}".strip()
    ts = _ts_for_hour(hora_utc, dia) if hora_utc is not None else None
    lp = float(np.array(score.feats(texto, duracao_s, ts)) @ w)
    p5 = 1 - _phi((L5 - lp) / sigma)
    p500 = _phi((L500 - lp) / sigma)
    found = score.people(texto)
    n_p = len(found)
    n_l = sum(1 for t in score.tier(found) if t == 2)
    razoes = []
    if n_p < 2:
        razoes.append(f"só {n_p} pessoa(s) famosa(s) reconhecida(s) na caption/hashtags (molde = lenda × lenda; nome completo + #nomeapelido)")
    elif n_l == 0:
        razoes.append("nenhuma lenda clássica (Hollywood/rock/TV UK) — o público 55+ reconhece menos")
    if WEAK_SRC.search(texto):
        razoes.append("fonte com mediana baixa (Club Shay Shay/Rogan/Modern Wisdom/DOAC/Armchair)")
    if duracao_s and float(duracao_s) > 95:
        razoes.append(f"duração {float(duracao_s):.0f} s > 95 s: cortar palha")
    if hora_utc is not None and not (17 <= int(hora_utc) <= 22):
        razoes.append(f"hora {int(hora_utc)}h UTC fora do pico 17–22")
    if t10 is not None:
        t = t10.strip()
        tl = t.lower()
        said = (score.people(t) & found) | {n for n in found if n in tl or n.split()[-1] in tl}
        if not said:
            razoes.append("ninguém famoso é nomeado nos primeiros 10 s")
        if not (PREMISE.search(t) or ('?' in t and said)):
            razoes.append("sem premissa nos primeiros 10 s (o anfitrião não diz qual é a história)")
        if SETUP.search(t):
            razoes.append("abre em setup ('I remember…', 'My father…'): abrir no acontecimento")
    if p500 >= REJ_P500:
        dec = 'rejeitar'
    elif p5 >= PUB_P5 and n_p >= 2 and not any(r.startswith('fonte') or r.startswith('abre em setup') for r in razoes):
        dec = 'publicar'
    else:
        dec = 'melhorar'
    return dict(p5=round(p5, 2), p500=round(p500, 2), previsao=int(10 ** lp), n_pessoas=n_p, n_lendas=n_l,
                decisao=dec, razoes=razoes)


# ---------------------------------------------------------------------------------------------
def validar(desde='2026-12-15', verbose=True):
    """Validação temporal: cada vídeo é previsto por um modelo treinado SÓ com vídeos anteriores."""
    R = sorted(score.dataset(), key=lambda r: int(r['ts']))
    X = np.array([score.feats(r['title'], r['dur'], r['ts']) for r in R])
    Y = np.array([math.log10(r['views'] + 1) for r in R])
    T = np.array([int(r['ts']) for r in R])
    s0 = dt.datetime.fromisoformat(desde).replace(tzinfo=dt.timezone.utc).timestamp()
    out = []
    for j in range(len(R)):
        if T[j] < s0:
            continue
        tr = T < T[j]
        w = score._fit(X[tr], Y[tr])
        sig = float(np.std(Y[tr] - X[tr] @ w)) * 1.15
        lp = float(X[j] @ w)
        out.append(dict(y=float(Y[j]), p5=1 - _phi((L5 - lp) / sig), p500=_phi((L500 - lp) / sig), cap=R[j]['title'][:50]))
    n = len(out)
    y5 = np.array([o['y'] >= L5 for o in out])
    y500 = np.array([o['y'] < L500 for o in out])
    p5 = np.array([o['p5'] for o in out])
    p500 = np.array([o['p500'] for o in out])

    def auc(p, k):
        pos, neg = p[k], p[~k]
        return float(np.mean([(a > neg).mean() + 0.5 * (a == neg).mean() for a in pos])) if len(pos) and len(neg) else float('nan')

    def wilson(k, m):
        if m == 0:
            return (float('nan'), float('nan'))
        p, z = k / m, 1.96
        c = (p + z * z / (2 * m)) / (1 + z * z / m)
        h = z * math.sqrt(p * (1 - p) / m + z * z / (4 * m * m)) / (1 + z * z / m)
        return (c - h, c + h)

    rej = p500 >= REJ_P500
    pub = (p5 >= PUB_P5) & ~rej
    res = dict(n=n, base_5k=float(y5.mean()), base_500=float(y500.mean()),
               brier_5k=float(np.mean((p5 - y5) ** 2)), brier_5k_base=float(np.mean((y5.mean() - y5) ** 2)),
               brier_500=float(np.mean((p500 - y500) ** 2)), brier_500_base=float(np.mean((y500.mean() - y500) ** 2)),
               auc_5k=auc(p5, y5), auc_500=auc(p500, y500),
               rejeitados=int(rej.sum()), flops_travados=int((rej & y500).sum()), virais_travados=int((rej & y5).sum()),
               publicar=int(pub.sum()), publicar_5k=int((pub & y5).sum()), publicar_500=int((pub & y500).sum()),
               nao_rejeitados=int((~rej).sum()), nao_rej_5k=int((~rej & y5).sum()), nao_rej_500=int((~rej & y500).sum()))
    res['ic_5k_publicar'] = wilson(res['publicar_5k'], res['publicar'])
    res['ic_5k_nao_rejeitados'] = wilson(res['nao_rej_5k'], res['nao_rejeitados'])
    if verbose:
        print(f"Validação temporal desde {desde}: n={n} vídeos (>=48 h)")
        print(f"  base rate: >=5k {res['base_5k']:.0%} · <500 {res['base_500']:.0%}")
        print(f"  P(>=5k): Brier {res['brier_5k']:.3f} vs base {res['brier_5k_base']:.3f} · AUC {res['auc_5k']:.2f}")
        print(f"  P(<500): Brier {res['brier_500']:.3f} vs base {res['brier_500_base']:.3f} · AUC {res['auc_500']:.2f}")
        print(f"  'rejeitar' (P(<500)>={REJ_P500}): {res['rejeitados']} vídeos = {res['flops_travados']} flops travados, "
              f"{res['virais_travados']} virais (>=5k) travados por engano")
        a, b = res['ic_5k_nao_rejeitados']
        print(f"  não rejeitados: {res['nao_rej_5k']}/{res['nao_rejeitados']} >=5k ({a:.0%}–{b:.0%} IC95), "
              f"{res['nao_rej_500']} <500")
        a, b = res['ic_5k_publicar']
        print(f"  'publicar' (P(>=5k)>={PUB_P5}): {res['publicar_5k']}/{res['publicar']} >=5k ({a:.0%}–{b:.0%} IC95), "
              f"{res['publicar_500']} <500")
        print("  Nota: limiares escolhidos nestes mesmos 44 vídeos -> números um pouco otimistas.")
    return res


# ---------------------------------------------------------------------------------------------
def _words(key):
    f = os.path.join(PROD, 'caps', key + '.tsv')
    if not os.path.exists(f):
        return None
    W = []
    for line in open(f):
        p = line.rstrip('\n').split('\t')
        if len(p) >= 3:
            try:
                W.append((float(p[0]), p[2]))
            except ValueError:
                pass
    clips = _clips()
    segs = (clips.get(key) or {}).get('segs') or []
    if W and segs and W[0][0] > 1.0 and segs[0][0] > 1.0:   # tempos da fonte -> tempos do clip
        out, off = [], 0.0
        for a, b in segs:
            out += [(t - a + off, w) for t, w in W if a - 0.05 <= t < b]
            off += b - a
        W = out
    return W


def t10_de(key, sec=10):
    W = _words(key)
    return None if W is None else ' '.join(w for t, w in W if t < sec)


def _clips():
    if 'clips' not in _CACHE:
        try:
            _CACHE['clips'] = json.load(open(os.path.join(PROD, 'clips.json')))
        except Exception:
            _CACHE['clips'] = {}
    return _CACHE['clips']


def _captions():
    caps = {}
    for f in glob.glob(os.path.join(PROD, 'captions', '*.json')):
        try:
            for k, v in json.load(open(f)).items():
                caps[k] = v
        except Exception:
            pass
    return caps


def agendados(desde=None):
    desde = desde or dt.date.today().isoformat()
    clips = _clips()
    caps = _captions()
    by_prefix = {(v.get('file') or '')[:6]: k for k, v in clips.items() if v.get('file')}
    out = []
    for r in csv.DictReader(open(os.path.join(HERE, 'data', 'publicacoes.csv'))):
        d = r['data_hora_utc'][:10]
        if d < desde:
            continue
        cid = r.get('clip_id', '')
        key = by_prefix.get(cid)
        cap = (caps.get(cid) or {}).get('caption') or f"{r.get('caption_inicio', '')}… #{r.get('pessoa', '').replace(' ', '').lower()}"
        try:
            hora = int(r['data_hora_utc'][11:13])
        except ValueError:
            hora = None
        dur = float(r.get('duracao_s') or 60)
        t10 = t10_de(key) if key else None
        a = avaliar(cap, t10, r.get('pessoa', ''), r.get('programa', ''), dur, hora,
                    dt.date.fromisoformat(d))
        out.append((r['data_hora_utc'], cid, r.get('pessoa', ''), a))
    for when, cid, p, a in sorted(out):
        print(f"{when:17s} {cid:7s} {p[:22]:22s} P5k={a['p5']:.2f} P<500={a['p500']:.2f} prev={a['previsao']:6d} -> {a['decisao'].upper()}"
              + (f"  | {'; '.join(a['razoes'])}" if a['razoes'] else ''))
    return out


def backlog(paths):
    out = []
    for p in paths:
        d = json.load(open(p))
        C = d.get('candidatos', d) if isinstance(d, dict) else d
        for c in C:
            if not isinstance(c, dict):
                continue
            est = str(c.get('estado', 'por fazer')).lower()
            if est.startswith('feito') or est.startswith('rejeitado'):
                continue
            txt = ' '.join(str(c.get(k, '')) for k in ('pessoa', 'titulo_video', 'historia', 'remate', 'caption'))
            a = avaliar(txt, None, c.get('pessoa', ''), c.get('programa', ''), c.get('duracao_alvo_s', 60), 19)
            out.append((a['p5'], os.path.basename(p), c, a))
    out.sort(key=lambda t: -t[0])
    for p5, f, c, a in out:
        print(f"P5k={a['p5']:.2f} P<500={a['p500']:.2f} {a['decisao']:9s} {c.get('pessoa', '')[:40]:40s} {c.get('programa', '')[:22]:22s} "
              f"{c.get('youtube_id', '')}  [{f[:22]}]" + (f"  | {'; '.join(a['razoes'])}" if a['razoes'] else ''))
    return out


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'validar'
    if cmd == 'validar':
        validar(sys.argv[2] if len(sys.argv) > 2 else '2026-12-15')
    elif cmd == 'agendados':
        agendados(sys.argv[2] if len(sys.argv) > 2 else None)
    elif cmd == 'backlog':
        backlog(sys.argv[2:])
    elif cmd == 'um':
        a = json.loads(sys.argv[2])
        print(json.dumps(avaliar(a.get('caption', ''), a.get('t10'), a.get('pessoas', ''), a.get('fonte', ''),
                                 a.get('duracao_s', 60), a.get('hora_utc', 19)), ensure_ascii=False, indent=1))
    else:
        print(__doc__)
