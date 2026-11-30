"""Editorial pre-score on the Playbook grid (Ronda 7). Criteria 1–8 and 10 (0–3 each, editorial /27); criterion 9 (technical)
is scored separately from quality.assess. Inputs: transcript segments [[t0,t1,_,text]] and the AST curve [[t, laugh, applause, music, speech]].
Laughter, applause and emotion are DIFFERENT signals: a story with no laughter is not rejected — it is scored on narrative,
curiosity and payoff, and routed to review when the signals disagree.
find_moments() slides 25–150 s windows aligned to sentence starts over a whole episode and returns the best non-overlapping ones.
This is a triage that ranks; the final editorial verdict is given by the Claude operator on the same grid (logged)."""
import re, math
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
from tools.discovery.mdcat import moments as MO

HOOK = re.compile(r"\b(the craziest|the worst|true story|i'?ll never forget|you won'?t believe|i have to tell|guess what|so i was|one time|"
                  r"what'?s the (?:best|worst|weirdest)|have you ever|tell (?:us|me) about|how did|did you (?:really|ever)|is it true)\b|\?", re.I)
QUESTION = re.compile(r"\?")
PRON_START = re.compile(r"^\s*(and|but|so|because|then|he|she|they|it|that|which|yeah|no)\b", re.I)
POLITICS = re.compile(r"\b(trump|biden|election|democrat|republican|brexit|parliament|tory|labour party|gaza|ukraine war)\b", re.I)
DEATH = re.compile(r"\b(died|passed away|funeral|cancer|killed|murder|suicide)\b", re.I)
SEXUAL = re.compile(r"\b(sex|vagina|penis|anus|blowjob|naked|knickers|condom|orgasm|horny|boobs?|dick|cock)\b", re.I)

import bisect
_CACHE = {}
def _keys(lst, key):
    k = id(lst)
    if k not in _CACHE: _CACHE[k] = [key(x) for x in lst]
    return _CACHE[k]

def _txt(segs, a, b):
    ks = _keys(segs, lambda s: s[0] if s[0] is not None else -1)
    i, j = bisect.bisect_left(ks, a), bisect.bisect_left(ks, b)
    return ' '.join(s[3] for s in segs[i:j])

def _curve(curve, a, b, idx):
    ks = _keys(curve, lambda r: r[0])
    v = [r[idx] for r in curve[bisect.bisect_left(ks, a):bisect.bisect_left(ks, b)]]
    return (max(v) if v else 0.0, sum(1 for x in v if x >= 0.3))

def score_window(segs, curve, a, b, meta=None):
    meta = meta or {}; dur = b - a
    full = _txt(segs, a, b); first = _txt(segs, a, a + 8); last_q = _txt(segs, b - max(10, dur * 0.25), b)
    lmax, lcnt = _curve(curve, a, b, 1); amax, _ = _curve(curve, a, b, 2)
    lend, _ = _curve(curve, b - max(12, dur * 0.25), b + 6, 1); aend, _ = _curve(curve, b - 12, b + 6, 2)
    tags_end = len(re.findall(r'LAUGH|APPLAUSE', _txt(segs, b - 15, b + 6)))
    story = len(MO.STORY.findall(full)); react = len(MO.REACT.findall(full)); reveal = len(MO.REVEAL.findall(full)); emo = len(MO.EMO.findall(full))
    c = {}
    c['1_abertura'] = min(3, (1 if first.strip() else 0) + (1 if HOOK.search(first) else 0) + (0 if PRON_START.match(first) else 1))
    c['2_curiosidade'] = min(3, (1 if HOOK.search(_txt(segs, a, a + dur / 3)) else 0) + min(2, story // 2 + reveal))
    laugh_lvl = 3 if lmax >= 0.6 or tags_end >= 2 else 2 if lmax >= 0.35 or tags_end else 1 if lmax >= 0.15 or react else 0
    c['3_humor_surpresa'] = max(laugh_lvl, 2 if (reveal or emo) and story >= 2 else 0)
    c['4_clareza'] = 3 - (1 if PRON_START.match(first) else 0) - (1 if dur < 20 else 0) - (1 if len(full.split()) < 40 else 0)
    c['5_narrativa'] = min(3, (1 if story else 0) + (1 if story >= 3 else 0) + (1 if lend >= 0.3 or aend >= 0.3 or tags_end else 0))
    pay = 3 if (lend >= 0.5 or aend >= 0.5 or tags_end >= 2) else 2 if (lend >= 0.3 or tags_end or MO.REACT.search(last_q)) else 1 if (reveal or emo) else 0
    c['6_payoff'] = pay
    c['7_partilha'] = min(3, (1 if pay >= 2 else 0) + (1 if c['3_humor_surpresa'] >= 2 else 0) + (1 if SEXUAL.search(full) or reveal else 0))
    c['8_comentarios'] = min(3, (1 if QUESTION.search(full) else 0) + (1 if reveal or SEXUAL.search(full) else 0) + (1 if story >= 2 else 0))
    fit = 3 if (c['3_humor_surpresa'] >= 2 or story >= 2) else 2 if c['3_humor_surpresa'] >= 1 else 1
    if POLITICS.search(full): fit -= 1
    if DEATH.search(full) and lmax < 0.3: fit -= 1
    c['10_encaixe'] = max(0, fit)
    c = {k: max(0, min(3, int(v))) for k, v in c.items()}
    total = sum(c.values())
    flags = []
    if c['6_payoff'] < 2 or c['1_abertura'] < 2: flags.append('mínimos (abertura/payoff ≥2) não cumpridos')
    if lmax < 0.2 and story >= 3: flags.append('história sem riso: rever pelo conteúdo, não rejeitar')
    if meta.get('visual_words'): flags.append('pode depender da imagem: análise audiovisual')
    return {'editorial_27': total, 'criteria': c, 'signals': {'laugh_max': round(lmax, 2), 'laugh_windows': lcnt, 'applause_max': round(amax, 2),
            'laugh_end': round(lend, 2), 'applause_end': round(aend, 2), 'story': story, 'react': react, 'reveal': reveal, 'emotion': emo,
            'laugh_tags_end': tags_end}, 'flags': flags, 'dur': round(dur, 1)}

def _starts(segs):
    return [s[0] for s in segs if s[0] is not None]

def find_moments(segs, curve, top=8, min_len=25, max_len=150, step_starts=1):
    """Candidate windows start at a sentence and end 2–6 s after a laughter/applause peak or after a sentence end."""
    starts = _starts(segs)
    # candidate ENDS: just after laughter/applause peaks or LAUGHTER/APPLAUSE tags, plus every ~40 s (stories without laughter)
    peaks = [r[0] + 6 for r in curve if r[1] >= 0.3 or r[2] >= 0.3] + [s[0] + 3 for s in segs if s[0] is not None and re.search(r'LAUGH|APPLAUSE', s[3])]
    if segs: peaks += list(range(int(starts[0]) + 60, int(segs[-1][1] or starts[-1]), 40))
    ends = sorted(set(round(x) for x in peaks)); cand = []
    for b in ends:
        lo, hi = bisect.bisect_left(starts, b - max_len), bisect.bisect_right(starts, b - min_len)
        for a in starts[lo:hi:max(1, (hi - lo) // 12)]:          # ~12 sentence starts per end
            sc = score_window(segs, curve, a, b)
            cand.append((sc['editorial_27'] - 0.006 * (b - a), a, b, sc))
    cand.sort(key=lambda x: -x[0]); out = []
    for v, a, b, sc in cand:
        if any(min(b, y) - max(a, x) > 0.3 * min(b - a, y - x) for _, x, y, _ in out): continue
        out.append((v, a, b, sc))
        if len(out) >= top: break
    return [{'start': round(a, 1), 'end': round(b, 1), **sc} for _, a, b, sc in out]
