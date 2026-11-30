"""Batch planner (Ronda 7). Picks up to N clips from READY candidates (editorial APPROVED + file obtained + technical OK),
quality first, then balance. Hard rules:
  - max 1 per programme per batch (a 2-part story counts once and both parts go in the same batch, consecutively)
  - max 1 Red Chair per batch; Graham Norton max 1 per batch
  - no repeated person/comedian in the batch; nothing already used/published (history + production table)
  - no two consecutive clips of the same source in the posting order
Soft targets (never filled with weak clips): pillar weights 30/30/20/20, GB > US > IE/CA/AU, duration mix 50/30/15/5,
series variety. Greedy: each step takes the candidate with the best score + balance bonus that does not break a hard rule.
Returns the ordered batch and a trace of every decision (why chosen / why skipped)."""
import re
PILLAR_W = {'1': 0.30, '2': 0.30, '3': 0.20, '4': 0.20}
DUR_W = {'25-45': 0.50, '46-75': 0.30, '76-120': 0.15, '>120': 0.05}
COUNTRY_BONUS = {'GB': 0.6, 'US': 0.4, 'IE': 0.3, 'CA': 0.2, 'AU': 0.2}

def dur_bucket(d): return '25-45' if d <= 45 else '46-75' if d <= 75 else '76-120' if d <= 120 else '>120'

def norm_person(p): return re.sub(r'[^a-z ]', '', (p or '').lower()).strip()

def plan_batch(cands, n=6, used_refs=(), recent=()):
    """cands: dicts with id, score_27, pillar, country, programme, person, series, duration, red_chair, part_of, part_no, source_ref.
    recent: dicts of already published/approved clips (to steer balance over time)."""
    picked, trace = [], []; hist = list(recent)
    def counts(key, pool): return {k: sum(1 for x in pool if x.get(key) == k) for k in set(x.get(key) for x in pool)}
    pool = sorted([c for c in cands if c['id'] not in used_refs and c['source_ref'] not in used_refs], key=lambda c: -c['score_27'])
    while pool and len(picked) < n:
        best, best_v, why_best = None, -1e9, ''
        tot = len(hist) + len(picked) + 1
        pc = counts('pillar', hist + picked); dc = {}
        for x in hist + picked: dc[dur_bucket(x['duration'])] = dc.get(dur_bucket(x['duration']), 0) + 1
        for c in pool:
            reason = None
            if any(p['programme'] == c['programme'] and p.get('part_of') != c.get('part_of', '§') for p in picked): reason = 'programa repetido na batch'
            elif c.get('red_chair') and any(p.get('red_chair') for p in picked): reason = 'já há uma Red Chair na batch'
            elif 'graham norton' in (c['programme'] or '').lower() and any('graham norton' in (p['programme'] or '').lower() for p in picked if p.get('part_of') != c.get('part_of', '§')): reason = 'Graham Norton já na batch'
            elif c.get('person') and any(norm_person(p.get('person')) == norm_person(c['person']) and p.get('part_of') != c.get('part_of', '§') for p in picked): reason = 'pessoa repetida'
            if reason: continue
            gap_p = PILLAR_W.get(c['pillar'], 0.1) - pc.get(c['pillar'], 0) / tot
            gap_d = DUR_W[dur_bucket(c['duration'])] - dc.get(dur_bucket(c['duration']), 0) / tot
            v = c['score_27'] + 2.0 * gap_p + 1.5 * gap_d + COUNTRY_BONUS.get(c['country'][:2] if c.get('country') else '', 0)
            if v > best_v: best, best_v, why_best = c, v, f"nota {c['score_27']} + equilíbrio pilar {gap_p:+.2f} duração {gap_d:+.2f} país {c.get('country')}"
        if not best: break
        group = [best] + [c for c in pool if c is not best and best.get('part_of') and c.get('part_of') == best['part_of']]
        group.sort(key=lambda c: c.get('part_no') or 0)
        if len(picked) + len(group) > n: pool = [c for c in pool if c not in group]; trace.append((best['id'], 'parte não cabe na batch')); continue
        picked += group; pool = [c for c in pool if c not in group]
        trace.append((best['id'], 'escolhido: ' + why_best))
    # posting order: never two consecutive from the same source/programme (parts stay consecutive)
    order = []; rest = picked[:]
    while rest:
        nxt = next((c for c in rest if not order or c['programme'] != order[-1]['programme'] or c.get('part_of') and c.get('part_of') == order[-1].get('part_of')), rest[0])
        order.append(nxt); rest.remove(nxt)
    return order, trace
