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
  python3 tools/growth/porteiro.py kpis [FIM AAAA-MM-DD]         # 3 números do relatório semanal
  python3 tools/growth/porteiro.py teto [SELECAO.json]           # ordena por teto (>=50k) a seleção e os agendados 26–28-12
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
# 26-12: TETO (>=50k). Só 5–7 casos >=50k -> NÃO há probabilidade validável. Damos um ÍNDICE de teto (cauda da
# previsão do modelo acima de 50k) só para ORDENAR, e as marcas do molde dos >=50k [HIPÓTESE, n=6 vs 15 clips de 5–12k].
# Validação temporal (n=106 desde 10-12, 5 casos >=50k): os 20 primeiros do índice (19%) tinham 3 dos 5 (60%);
# a soma do índice previa 2,7 casos e houve 5 -> mal calibrado, não ler como probabilidade.
L50 = math.log10(50000)
TETO = {
    'papel trocado/recusado': re.compile(r"turned down|passed on|was supposed to play|lost the .{0,30}role|said no to|offered (him|her|me) the|role (he|she) was promised", re.I),
    'custo concreto ($)': re.compile(r"\$\s?\d|million|💸|cheque|check arrived|fortune|10%|paycheck", re.I),
    'rodagem/set': re.compile(r"\b(filming|on set|onto the set|the set|audition|screen test|shoot(ing)?)\b", re.I),
    'choque/perigo físico': re.compile(r"came straight|truck|security|showed up|crash|baseball bat|gun|came to blows|punched|nearly died|grabbed the wheel", re.I),
    'personagem/filme icónico': re.compile(r"batman|bane|lord of the rings|dirty harry|godfather|james bond|\bbond\b|star wars|indiana jones|jaws|rocky|terminator|home alone|untouchables|al capone|birdcage|avatar|titanic|harry potter|gandalf|dumbledore|grease|taxi driver|top gun|gladiator|e\.t\.|jurassic", re.I),
}


def teto(caption, duracao_s=60, hora_utc=19, dia=None, w=None, sigma=None):
    """Índice de teto (0–1, NÃO é probabilidade) + marcas do molde >=50k presentes na caption."""
    if w is None:
        w, sigma = _model()
    ts = _ts_for_hour(hora_utc, dia) if hora_utc is not None else None
    lp = float(np.array(score.feats(caption, duracao_s, ts)) @ w)
    marcas = [k for k, rx in TETO.items() if rx.search(caption or '')]
    return dict(indice_teto=round(1 - _phi((L50 - lp) / sigma), 3), marcas_teto=marcas, previsao=int(10 ** lp))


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
    tt = teto(texto, duracao_s, hora_utc, dia, w, sigma)
    return dict(p5=round(p5, 2), p500=round(p500, 2), previsao=int(10 ** lp), n_pessoas=n_p, n_lendas=n_l,
                decisao=dec, razoes=razoes, indice_teto=tt['indice_teto'], marcas_teto=tt['marcas_teto'])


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


def ordenar_teto(selecao=None, desde='2026-12-26', ate='2026-12-28'):
    """Ordena por teto (índice + nº de marcas) os clips de uma seleção do Crítico e os agendados [desde, ate]."""
    itens = []
    if selecao:
        d = json.load(open(selecao))
        for night in [k for k in d if k.startswith('noite_')]:
            for c in d[night]:
                if not isinstance(c, dict):
                    continue
                h = int(str(c.get('hora', '19'))[:2])
                itens.append((f"{night[6:]} {c.get('hora', '')}", c.get('id', ''), c.get('pessoa', ''), c.get('caption', '') + ' ' + c.get('pessoa', ''),
                              float(c.get('duracao_s') or 60), h))
    caps = _captions()
    for r in csv.DictReader(open(os.path.join(HERE, 'data', 'publicacoes.csv'))):
        dd = r['data_hora_utc'][:10]
        if not (desde <= dd <= ate):
            continue
        cid = r.get('clip_id', '')
        cap = (caps.get(cid) or {}).get('caption') or f"{r.get('caption_inicio', '')}… {r.get('pessoa', '')}"
        itens.append((r['data_hora_utc'][:16], cid, r.get('pessoa', ''), cap + ' ' + r.get('pessoa', ''),
                      float(r.get('duracao_s') or 60), int(r['data_hora_utc'][11:13])))
    w, sigma = _model()
    out = []
    for when, cid, pessoa, cap, dur, h in itens:
        t = teto(cap, dur, h, None, w, sigma)
        out.append(((t['indice_teto'], len(t['marcas_teto'])), when, cid, pessoa, t))  # ordem = índice; marcas só desempatam [HIPÓTESE]
    out.sort(key=lambda x: (-x[0][0], -x[0][1]))
    for k, (s, when, cid, pessoa, t) in enumerate(out, 1):
        print(f"{k:2d}. {when:16s} {cid:7s} {pessoa[:34]:34s} índice {t['indice_teto']:.2f} · marcas {len(t['marcas_teto'])} "
              f"({', '.join(t['marcas_teto']) or '—'}) · prev {t['previsao']}" + ('  ← molde >=50k' if len(t['marcas_teto']) >= 2 else ''))
    return out


def kpis(fim=None, dias=7, verbose=True):
    """26-12: os 3 números do relatório semanal — seguidores/semana, nº de clips >=50k e % >=5k às 48 h.
    Semana = os `dias` dias UTC que acabam em `fim` (AAAA-MM-DD, inclusive; por defeito ontem).
    % >=5k às 48 h usa limites seguros: uma leitura ANTES das 48 h já >=5k conta como sim; uma leitura DEPOIS
    das 48 h ainda <5k conta como não; o resto fica [PENDENTE] (nunca 0)."""
    fim = dt.date.fromisoformat(fim) if fim else dt.datetime.now(dt.timezone.utc).date() - dt.timedelta(days=1)
    ini = fim - dt.timedelta(days=dias - 1)
    # seguidores: followers_count no fim de cada dia (social_account_*.json, campo daily)
    daily = {}
    for f in sorted(glob.glob(os.path.join(HERE, 'data', 'social_account_*.json'))):
        try:
            for k, v in (json.load(open(f)).get('daily') or {}).items():
                if isinstance(v, list) and v and v[0] is not None:
                    daily[k] = v[0]
        except Exception:
            pass
    a, b = daily.get((ini - dt.timedelta(days=1)).isoformat()), daily.get(fim.isoformat())
    seg = (b - a) if (a is not None and b is not None) else '[PENDENTE]'
    # leituras por vídeo (listas completas + horárias)
    created, obs = {}, {}
    for f in sorted(glob.glob(os.path.join(HERE, 'data', 'social_video_list_*.json'))):
        try:
            d = json.load(open(f))
        except Exception:
            continue
        vs = d['videos'] if isinstance(d, dict) and 'videos' in d else d
        ra = d.get('read_at') if isinstance(d, dict) else None
        tr = dt.datetime.fromisoformat(ra.rstrip('Z')).replace(tzinfo=dt.timezone.utc).timestamp() if ra else None
        for x in vs:
            if not isinstance(x, dict) or not x.get('item_id') or x.get('video_views') is None or not x.get('create_time'):
                continue
            i = str(x['item_id'])
            created[i] = int(x['create_time'])
            obs.setdefault(i, []).append((tr, int(x['video_views'])))
    for f in sorted(glob.glob(os.path.join(HERE, 'data', 'hourly', '*.json'))):
        m = re.search(r'(\d{4}-\d{2}-\d{2})T(\d{2})Z', os.path.basename(f))
        if not m:
            continue
        tr = dt.datetime.strptime(m.group(1) + m.group(2), '%Y-%m-%d%H').replace(tzinfo=dt.timezone.utc).timestamp()
        try:
            d = json.load(open(f))
        except Exception:
            continue
        if isinstance(d, dict) and d.get('compact'):
            for i, v in d['views'].items():
                obs.setdefault(str(i), []).append((tr, int(v)))
    t0 = dt.datetime(ini.year, ini.month, ini.day, tzinfo=dt.timezone.utc).timestamp()
    t1 = t0 + dias * 86400
    sem = [i for i, c in created.items() if t0 <= c < t1]
    n50 = sum(1 for i in sem if max(v for _, v in obs[i]) >= 50000)
    sim = nao = pend = 0
    for i in sem:
        c = created[i] + 48 * 3600
        if any(tr is not None and tr <= c and v >= 5000 for tr, v in obs[i]):
            sim += 1
        elif any(tr is not None and tr >= c and v < 5000 for tr, v in obs[i]):
            nao += 1
        else:
            pend += 1
    tot = sim + nao + pend
    if not tot:
        pct = '[PENDENTE]'
    elif pend > 0.25 * tot:   # só os 'não' se veem tarde -> a taxa dos conhecidos sai enviesada para baixo
        pct = f"[PENDENTE: leituras às 48 h em falta; entre {sim / tot:.0%} e {(sim + pend) / tot:.0%}]"
    else:
        pct = f"{sim / (sim + nao):.0%}"
    res = dict(semana=f"{ini}–{fim}", seguidores_semana=seg, clips=len(sem), clips_50k=n50,
               pct_5k_48h=pct, n_5k_48h=f"{sim}/{sim + nao}", pendentes_48h=pend)
    if verbose:
        print(f"Semana {ini} a {fim}: seguidores/semana {seg} · clips publicados {len(sem)} · clips >=50k {n50} · "
              f"% >=5k às 48 h {pct} ({sim}/{sim + nao}; {pend} [PENDENTE])")
    return res


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'validar'
    if cmd == 'validar':
        validar(sys.argv[2] if len(sys.argv) > 2 else '2026-12-15')
    elif cmd == 'agendados':
        agendados(sys.argv[2] if len(sys.argv) > 2 else None)
    elif cmd == 'backlog':
        backlog(sys.argv[2:])
    elif cmd == 'kpis':
        kpis(sys.argv[2] if len(sys.argv) > 2 else None)
    elif cmd == 'teto':
        ordenar_teto(sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'data', 'selecao_r44.json'))
    elif cmd == 'um':
        a = json.loads(sys.argv[2])
        print(json.dumps(avaliar(a.get('caption', ''), a.get('t10'), a.get('pessoas', ''), a.get('fonte', ''),
                                 a.get('duracao_s', 60), a.get('hora_utc', 19)), ensure_ascii=False, indent=1))
    else:
        print(__doc__)
