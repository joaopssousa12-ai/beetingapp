"""Mic Drop: modelo de aprendizagem (versão 3, 19-12-2026: + programa/fonte e tipo de história; versão 2: + hora/dia de publicação, nº de famosos,
emojis e gancho com reticências, exclusão de vídeos com <48 h, validação cruzada leave-one-out).

Aprende com TODOS os nossos vídeos: junta as leituras em tools/growth/data/,
tira características do título e da duração, e ajusta uma regressão ridge
sobre log10(views). Depois usa o modelo para ordenar histórias candidatas
(backlog) pela previsão de views.

Uso:
  python3 tools/growth/score.py train            # treina, mostra os pesos e guarda model.json
  python3 tools/growth/score.py resid [HORAS]     # resíduos dos vídeos recentes (21-12)
  python3 tools/growth/score.py rank FICHEIRO    # ordena candidatos (lista JSON: pessoa, historia, programa, duracao_s)

Limitações (honestas): n≈150 vídeos e as características vêm só do texto, por
isso é um guia de prioridade, não uma certeza. Volta a treinar sempre que
entram novas leituras (a tarefa diária fá-lo); com mais dados fica melhor.
"""
import glob
import json
import math
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')
MODEL = os.path.join(HERE, 'model.json')

# Nomes "muito conhecidos" (lendas e A-list). Acrescentar sempre que surgir um. (21-12: + nomes do backlog R37/R38)
FAMOUS = """connery caine hardy bale cruise newman robin williams clooney hoskins de niro niro niven
duvall keith richards kirk douglas costner damon sharon stone sean bean statham jackman crowe cavill
del toro sean penn charlie sheen hopkins ozzy mccartney tom jones tyson martin short nathan lane
phil collins vinnie jones pacino brando nicholson eastwood clint harrison ford pitt dicaprio denzel
brosnan craig neeson keanu stallone sly schwarzenegger arnold hanks streisand sinatra elvis beatles
lennon ringo jagger bowie prince freddie mercury queen elton dolly parton springsteen michael jackson
gazza gascoigne beckham ferguson keane rooney cantona ali frazier gretzky jordan kobe
burton richard harris o'toole moore roger moore bond james bond hepburn monroe wayne john wayne
hopper matthau lemmon gibson mel gibson mcconaughey garfield foster jodie keaton diane keaton
dench judi stewart patrick stewart laurie hugh laurie connolly billy connolly plant led zeppelin
daltrey keith moon who douglas michael douglas kiefer sutherland macgowan strong mark strong
mccoist hatton bruno fury wilder gene wilder grant hugh grant lumley
rickles dylan hendrix ronnie wood bryan ferry dali cleese murray chevy billy joel walken willie minnelli sammy
mcenroe madonna ferrell caan scorsese sheen dreyfuss stevie wonder chuck berry""".split()
MULTI = [n for n in re.findall(r"[a-z']+ [a-z']+", ' '.join(FAMOUS))]
LEGEND_WORDS = set(FAMOUS)
STORY = re.compile(r"\b(story|stole|fired|audition|set|filming|film|movie|met|first time|prank|fight|drunk|arrest|police|nearly|almost|secret|never|told)\b")
WEAK = re.compile(r"\b(dna|lottery|motivat|advice|life lesson|ai story|ai-|reunit|nature|stoic|grief|depress)\b")
# v3 (19-12, auditoria): programa/fonte e tipo de história, a partir das hashtags e do texto da caption
# 21-12: #latelateshow nas nossas captions = The Late Late Show da RTÉ (Irlanda) -> UK/IE, não US; + BBC/WILTY/McIntyre
SHOW_UK = re.compile(r"grahamnorton|graham norton|jonathanross|jonathan ross|parkinson|wossy|alancarr|lateshow ?uk|loosewomen|thisMorning|clubrandom|romesh|walliams|latelateshow|late late show|wouldilietoyou|michaelmcintyre|#bbc", re.I)
SHOW_US = re.compile(r"fallon|kimmel|conan|letterman|howardstern|howard stern|colbert|corden|ellen|carson|tonightshow|snl", re.I)
PODCAST = re.compile(r"podcast|diaryofaceo|diary of a ceo|armchair|smartless|joerogan|rogan|clubshayshay|theroux|bensinger|hotones|wtf|modernwisdom|hottopics", re.I)
ON_SET = re.compile(r"\b(filming|film|movie|set|audition|role|cast|director|scene|stunt|oscar)\b")
MUSIC = re.compile(r"\b(band|rock|tour|stones|beatles|album|song|gig|concert|drummer|guitar|stage)\b|#rock|#music")
SPORT = re.compile(r"\b(football|boxing|fight|golf|rangers|united|celtic|match|goal|ring|world cup)\b|#football|#boxing")
FEATS = ['bias', 'famous', 'two_famous', 'story_word', 'weak_genre', 'dur_le60', 'dur_60_90', 'dur_90_120',
         'dur_gt120', 'n_famous', 'laugh_emoji', 'ellipsis_hook', 'peak_hour', 'weekend',
         'show_uk', 'show_us', 'podcast', 'on_set', 'music', 'sport']
PEAK_UTC = {17, 18, 19, 20, 21, 22}   # atividade do público (account_user_get, 12–17-12): pico 17–22 h UTC


def feats(text, dur, ts=None):
    import datetime as _dt
    t = (text or '').lower()
    words = set(re.findall(r"[a-z']+", t))
    hits = {w for w in words if w in LEGEND_WORDS and len(w) > 3}
    famous = 1.0 if hits else 0.0
    two = 1.0 if len(hits) >= 2 or ('/' in t and hits) else 0.0
    d = float(dur or 75)
    if ts:
        dt = _dt.datetime.fromtimestamp(int(ts), _dt.timezone.utc)
        peak, wkend = (1.0 if dt.hour in PEAK_UTC else 0.0), (1.0 if dt.weekday() >= 5 else 0.0)
    else:
        peak, wkend = 1.0, 0.0
    return [1.0, famous, two, 1.0 if STORY.search(t) else 0.0, 1.0 if WEAK.search(t) else 0.0,
            1.0 if d <= 60 else 0.0, 1.0 if 60 < d <= 90 else 0.0, 1.0 if 90 < d <= 120 else 0.0, 1.0 if d > 120 else 0.0,
            min(len(hits), 4) / 4, 1.0 if any(e in (text or '') for e in '😂💀🤣') else 0.0,
            1.0 if '…' in (text or '') or '...' in t else 0.0, peak, wkend,
            1.0 if SHOW_UK.search(t) else 0.0, 1.0 if SHOW_US.search(t) else 0.0, 1.0 if PODCAST.search(t) else 0.0,
            1.0 if ON_SET.search(t) else 0.0, 1.0 if MUSIC.search(t) else 0.0, 1.0 if SPORT.search(t) else 0.0]


def dataset():
    rows = {}
    for f in sorted(glob.glob(os.path.join(DATA, 'social_video_list_*.json'))):
        d = json.load(open(f))
        v = d['videos'] if isinstance(d, dict) and 'videos' in d else d
        for x in v:
            if isinstance(x, list):
                r = dict(id=str(x[0]), views=x[2], dur=x[4], title=x[-1], ts=x[1])
            else:
                r = dict(id=str(x.get('item_id') or ''), views=x.get('video_views', x.get('views')),
                         dur=x.get('video_duration', x.get('dur')),
                         title=x.get('caption') or x.get('clip') or x.get('title') or '',
                         ts=x.get('create_time'))
            if r['views'] is None:
                continue
            key = r['id'] or r['title'][:40]
            o = rows.get(key)
            if not o:
                rows[key] = r
                continue
            # juntar leituras: views máximas; caption mais longa (leituras com rótulo curto, ex. 'Kiefer',
            # não apagam a caption completa); duração e data da 1.ª leitura que as tiver
            if r['views'] >= o['views']:
                o['views'] = r['views']
            if len(r['title'] or '') > len(o['title'] or ''):
                o['title'] = r['title']
            for k in ('dur', 'ts'):
                if not o.get(k) and r.get(k):
                    o[k] = r[k]
    import time as _t
    now = _t.time()
    # vídeos com menos de 48 h ainda não têm as views finais: ficam de fora do treino
    return [r for r in rows.values() if r['title'] and not (r.get('ts') and now - float(r['ts']) < 48 * 3600)]


def _group(title):
    """Chave de história: início normalizado da caption (apanha reposts com a mesma frase de abertura)."""
    return re.sub(r'[^a-z0-9]', '', (title or '').lower())[:35]


def resid(since_hours=200):
    """21-12: resíduo log10(views reais) - log10(previstas) dos vídeos recentes (inclui <48 h, com a idade)."""
    import time as _t, datetime as _dt
    m = json.load(open(MODEL)); w = np.array(m['w'])
    rows = {}
    for f in sorted(glob.glob(os.path.join(DATA, 'social_video_list_*.json'))):
        d = json.load(open(f)); v = d['videos'] if isinstance(d, dict) and 'videos' in d else d
        for x in v:
            if isinstance(x, dict) and x.get('create_time') and x.get('video_views') is not None:
                o = rows.get(str(x['item_id']))
                if not o:
                    rows[str(x['item_id'])] = dict(x); continue
                if x['video_views'] >= o['video_views']:
                    o['video_views'] = x['video_views']
                if len(x.get('caption') or '') > len(o.get('caption') or ''):
                    o['caption'] = x['caption']
                if not o.get('video_duration') and x.get('video_duration'):
                    o['video_duration'] = x['video_duration']
    # 23-12: algumas leituras só trazem um rótulo curto ('Kiefer') e nenhuma duração; nesses casos usar
    # a linha do publicacoes.csv publicada a ±20 min (pessoa + início da caption + duração)
    pubs = []
    try:
        import csv as _csv
        for pr in _csv.DictReader(open(os.path.join(DATA, 'publicacoes.csv'))):
            try:
                t0 = _dt.datetime.fromisoformat(pr['data_hora_utc'].rstrip('Z')).replace(tzinfo=_dt.timezone.utc).timestamp()
            except Exception:
                continue
            pubs.append((t0, pr))
    except Exception:
        pass
    now = _t.time(); out = []
    for x in rows.values():
        age = (now - int(x['create_time'])) / 3600
        if age > since_hours:
            continue
        if len(x.get('caption') or '') < 30:
            m_ = [pr for t0, pr in pubs if abs(t0 - int(x['create_time'])) <= 1200]
            if m_:
                pr = m_[0]
                x['caption'] = f"{pr.get('pessoa', '')}: {pr.get('caption_inicio', '')}… [{x.get('caption', '')}]"
                try:
                    x['video_duration'] = x.get('video_duration') or float(pr.get('duracao_s') or 0) or None
                except ValueError:
                    pass
        p = feats(x.get('caption', ''), x.get('video_duration'), x['create_time'])
        r = math.log10(x['video_views'] + 1) - np.array(p) @ w
        out.append((int(x['create_time']), age, x['video_views'], r, x.get('caption', '')))
    for ts, age, v, r, c in sorted(out):
        t = _dt.datetime.fromtimestamp(ts, _dt.timezone.utc)
        print(f"{t:%d-%m %H:%M}Z {age:4.0f}h {v:7d} res {r:+.2f}  {c[:60]}")
    return out


def _fit(X, y, lam=1.0):
    I = np.eye(X.shape[1]); I[0, 0] = 0
    return np.linalg.solve(X.T @ X + lam * I, X.T @ y)


def train():
    R = dataset()
    X = np.array([feats(r['title'], r['dur'], r.get('ts')) for r in R])
    y = np.array([math.log10((r['views'] or 0) + 1) for r in R])
    w = _fit(X, y)
    pred = X @ w
    r2 = 1 - ((y - pred) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    # validação honesta: prever cada vídeo com um modelo treinado sem ele
    cv = np.array([X[i] @ _fit(np.delete(X, i, 0), np.delete(y, i)) for i in range(len(y))])
    r2cv = 1 - ((y - cv) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    # 21-12: validação cruzada AGRUPADA por história (reposts/duplicados da mesma história saem juntos),
    # porque o leave-one-out deixa a cópia no treino e infla o R² CV
    g = [_group(r['title']) for r in R]
    cvg = np.zeros(len(y))
    for key in set(g):
        te = [i for i in range(len(y)) if g[i] == key]
        tr = [i for i in range(len(y)) if g[i] != key]
        wk = _fit(X[tr], y[tr])
        cvg[te] = X[te] @ wk
    r2cvg = 1 - ((y - cvg) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    # acerto nos virais: dos 20% com mais views, quantos o modelo põe no top 20%?
    k = max(1, len(y) // 5)
    hit = len(set(np.argsort(-y)[:k]) & set(np.argsort(-cv)[:k])) / k
    support = X.sum(0).astype(int).tolist()   # nº de vídeos com cada característica (20-12)
    json.dump({'feats': FEATS, 'w': w.tolist(), 'n': len(R), 'r2': r2, 'r2_cv': r2cv, 'r2_cv_grupo': r2cvg,
               'n_historias': len(set(g)), 'top20_hit': hit,
               'support': support},
              open(MODEL, 'w'), indent=1)
    print(f'n={len(R)} vídeos ({len(set(g))} histórias) · R²={r2:.2f} · R² CV leave-one-out={r2cv:.2f} · '
          f'R² CV agrupado por história={r2cvg:.2f} · acerto no top 20%={hit:.0%}')
    for n, v in zip(FEATS, w):
        print(f'  {n:13s} {v:+.2f}  (×{10 ** v:.1f} views)  n={support[FEATS.index(n)]}' if n != 'bias' else f'  {n:13s} {v:+.2f}')
    return w


def rank(path, min_support=5):
    """20-12: (1) só ordena histórias 'por fazer' (feitas/rejeitadas ficam de fora);
    (2) duração = duracao_alvo_s ou 60 s (duracao_s é a duração do vídeo-fonte, não do clip);
    (3) características com <min_support vídeos no treino não contam (ex.: 'sport' = 3 clips,
    todos a mesma história do Connery no golfe -> sinal falso, não é 'futebol')."""
    m = json.load(open(MODEL))
    w = np.array(m['w'])
    sup = m.get('support')
    if sup:
        weak = [n for n, k in zip(m['feats'], sup) if n != 'bias' and k < min_support]
        for n in weak:
            w[m['feats'].index(n)] = 0.0
        if weak:
            print(f"(ignorado no rank por n<{min_support}: {', '.join(weak)})")
    C = json.load(open(path))
    out = []
    for c in C:
        est = str(c.get('estado', 'por fazer')).lower()
        if not est.startswith('por fazer'):
            continue
        txt = ' '.join(str(c.get(k, '')) for k in ('pessoa', 'historia', 'remate', 'titulo_video', 'programa', 'caption'))
        p = 10 ** (np.array(feats(txt, c.get('duracao_alvo_s', 60), c.get('ts'))) @ w)
        out.append((p, c))
    out.sort(key=lambda t: -t[0])
    for p, c in out:
        print(f"{p:8.0f}  {c.get('pessoa','')[:28]:28s} {c.get('programa','')[:26]:26s} {c.get('youtube_id','')}")
    return out


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'rank':
        rank(sys.argv[2])
    elif len(sys.argv) > 1 and sys.argv[1] == 'resid':
        resid(float(sys.argv[2]) if len(sys.argv) > 2 else 200)
    else:
        train()
