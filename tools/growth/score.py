"""Mic Drop: modelo de aprendizagem (versão 1, 19-12-2026).

Aprende com TODOS os nossos vídeos: junta as leituras em tools/growth/data/,
tira características do título e da duração, e ajusta uma regressão ridge
sobre log10(views). Depois usa o modelo para ordenar histórias candidatas
(backlog) pela previsão de views.

Uso:
  python3 tools/growth/score.py train            # treina, mostra os pesos e guarda model.json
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

# Nomes "muito conhecidos" (lendas e A-list). Acrescentar sempre que surgir um.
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
mccoist hatton bruno fury wilder gene wilder grant hugh grant lumley""".split()
MULTI = [n for n in re.findall(r"[a-z']+ [a-z']+", ' '.join(FAMOUS))]
LEGEND_WORDS = set(FAMOUS)
STORY = re.compile(r"\b(story|stole|fired|audition|set|filming|film|movie|met|first time|prank|fight|drunk|arrest|police|nearly|almost|secret|never|told)\b")
WEAK = re.compile(r"\b(dna|lottery|motivat|advice|life lesson|ai story|ai-|reunit|nature|stoic|grief|depress)\b")
FEATS = ['bias', 'famous', 'two_famous', 'story_word', 'weak_genre', 'dur_le60', 'dur_60_90', 'dur_90_120', 'dur_gt120']


def feats(text, dur):
    t = (text or '').lower()
    words = set(re.findall(r"[a-z']+", t))
    hits = {w for w in words if w in LEGEND_WORDS and len(w) > 3}
    famous = 1.0 if hits else 0.0
    two = 1.0 if len(hits) >= 2 or ('/' in t and hits) else 0.0
    d = float(dur or 75)
    return [1.0, famous, two, 1.0 if STORY.search(t) else 0.0, 1.0 if WEAK.search(t) else 0.0,
            1.0 if d <= 60 else 0.0, 1.0 if 60 < d <= 90 else 0.0, 1.0 if 90 < d <= 120 else 0.0, 1.0 if d > 120 else 0.0]


def dataset():
    rows = {}
    for f in sorted(glob.glob(os.path.join(DATA, 'social_video_list_*.json'))):
        d = json.load(open(f))
        v = d['videos'] if isinstance(d, dict) and 'videos' in d else d
        for x in v:
            if isinstance(x, list):
                r = dict(id=str(x[0]), views=x[2], dur=x[4], title=x[-1])
            else:
                r = dict(id=str(x.get('item_id') or ''), views=x.get('video_views', x.get('views')),
                         dur=x.get('video_duration', x.get('dur')),
                         title=x.get('caption') or x.get('clip') or x.get('title') or '')
            if r['views'] is None:
                continue
            key = r['id'] or r['title'][:40]
            o = rows.get(key)
            if not o or r['views'] >= o['views']:
                if o and not r['title']:
                    r['title'] = o['title']
                rows[key] = r
    return [r for r in rows.values() if r['title']]


def train():
    R = dataset()
    X = np.array([feats(r['title'], r['dur']) for r in R])
    y = np.array([math.log10((r['views'] or 0) + 1) for r in R])
    lam = 1.0
    I = np.eye(X.shape[1]); I[0, 0] = 0
    w = np.linalg.solve(X.T @ X + lam * I, X.T @ y)
    pred = X @ w
    r2 = 1 - ((y - pred) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    json.dump({'feats': FEATS, 'w': w.tolist(), 'n': len(R), 'r2': r2}, open(MODEL, 'w'), indent=1)
    print(f'n={len(R)} vídeos · R²={r2:.2f} (log views)')
    for n, v in zip(FEATS, w):
        print(f'  {n:12s} {v:+.2f}  (×{10 ** v:.1f} views)' if n != 'bias' else f'  {n:12s} {v:+.2f}')
    return w


def rank(path):
    m = json.load(open(MODEL))
    w = np.array(m['w'])
    C = json.load(open(path))
    out = []
    for c in C:
        txt = ' '.join(str(c.get(k, '')) for k in ('pessoa', 'historia', 'remate', 'titulo_video'))
        p = 10 ** (np.array(feats(txt, c.get('duracao_alvo_s', 75))) @ w)
        out.append((p, c))
    out.sort(key=lambda t: -t[0])
    for p, c in out:
        print(f"{p:8.0f}  {c.get('pessoa','')[:28]:28s} {c.get('programa','')[:26]:26s} {c.get('youtube_id','')}")
    return out


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'rank':
        rank(sys.argv[2])
    else:
        train()
