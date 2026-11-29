"""Candidate moment detection. Complements transcripts; never decides quality on its own.
Four separate kinds:
  laughter  — AudioSet laughter (Laughter/Giggle/Chuckle/Belly laugh) dominates
  applause  — applause/cheering dominates without laughter
  emotional — emotional vocabulary in the text (with or without applause)
  story     — narrative structure in the text (1st person past, reported dialogue, stakes, time markers)
              WITHOUT needing any sound reaction (protects Pillar 4)
Audio: AST in 10 s windows (5 s hop): AST pads each input to 10.24 s, so 2 s windows were wasting ~5x
CPU (prototype: 18 min for 20 min of audio). Final editorial evaluation = Claude (Master Brief/Playbook)."""
import json, re, time
import numpy as np
from . import db

_M = None
def _model():
    global _M
    if _M is None:
        import torch
        from transformers import ASTFeatureExtractor, ASTForAudioClassification
        n = 'MIT/ast-finetuned-audioset-10-10-0.4593'; torch.set_num_threads(4)
        fe = ASTFeatureExtractor.from_pretrained(n); m = ASTForAudioClassification.from_pretrained(n).eval(); lab = m.config.id2label
        grp = lambda names: [i for i, l in lab.items() if l in names]
        _M = (fe, m, {'laugh': grp({'Laughter', 'Giggle', 'Chuckle, chortle', 'Belly laugh', 'Snicker', 'Baby laughter'}),
                      'applause': grp({'Applause', 'Cheering', 'Clapping', 'Crowd'}), 'music': grp({'Music', 'Singing', 'Song'}),
                      'speech': grp({'Speech'})})
    return _M

TEXT_KINDS = ('story', 'emotional', 'reaction', 'revelation', 'laughter_text')
AUDIO_KINDS = ('laughter', 'laughter_quiet', 'applause')

def audio_curve(a, win=10.0, hop=5.0, batch=8):
    import torch
    fe, m, G = _model(); sr = 16000; W, H = int(win * sr), int(hop * sr)
    starts = list(range(0, max(1, len(a) - W + 1), H)); rows = []
    for k in range(0, len(starts), batch):
        x = fe([a[s:s + W] for s in starts[k:k + batch]], sampling_rate=sr, return_tensors='pt')
        with torch.no_grad(): p = torch.sigmoid(m(**x).logits).numpy()
        for j, s in enumerate(starts[k:k + batch]):
            rows.append([s / sr] + [round(float(p[j, G[g]].max()), 3) for g in ('laugh', 'applause', 'music', 'speech')])
    return rows  # [t, laugh, applause, music, speech]

# Phase 2 (29/11): STRICT emotional — words that are almost never banal (no plain "sorry"/"hospital").
EMO = re.compile(r"\b(cancer|passed away|died|funeral|cried|crying|in tears|grief|grieving|suicid\w*|overdose|miscarriage|"
                 r"divorced?|heartbroken|terminal|chemo|my (?:dad|mum|mom|father|mother|brother|sister|son|daughter) (?:died|passed)|"
                 r"rough time|sorry for your loss|i love you|so proud of)\b", re.I)
STORY = re.compile(r"\b(so i was|i remember|one time|true story|years ago|when i was|the craziest|the worst|i'll never forget|"
                   r"and then|next thing|turns out|all of a sudden|he goes|she goes|he said|she said|i said|we were|i went|"
                   r"police|arrested|famous|met (?:him|her)|backstage|on set|called me|phone call)\b", re.I)
HOOK_Q = re.compile(r"\b(what happened|no way|are you serious|what did you do|how did that|really\?)", re.I)
REACT = re.compile(r"(no way|are you serious|you're joking|you're kidding|oh my god|oh my gosh|shut up|wait,? what|what\?!|"
                   r"that's insane|that's crazy|that's wild|you did what|hold on|stop it|get out|i can't believe|nooo+)", re.I)
REVEAL = re.compile(r"\b(i've never told|never told anyone|never said this|first time i've|for the first time|the truth is|"
                    r"i have to confess|confession|nobody knows|no one knows|secret|i lied|i was fired|got fired|lost everything)\b", re.I)
LAUGH_TAG = re.compile(r"[\[(](?:laugh\w*|laughter|audience laughs|giggl\w*|chuckl\w*)[\])]", re.I)

def _hallucinated(txt, n=3, max_rep=5):
    """True if the same 3-word sequence repeats > max_rep times (typical Whisper loop over music)."""
    w = txt.lower().split(); cnt = {}
    for i in range(len(w) - n + 1):
        k = ' '.join(w[i:i + n]); cnt[k] = cnt.get(k, 0) + 1
    return bool(cnt) and max(cnt.values()) > max_rep

def text_windows(segs, span=60.0, step=20.0):
    timed = [s for s in segs if s[0] is not None]
    if not timed: return []
    end = max(s[1] or s[0] for s in timed); out = []; t = 0.0
    while t < end:
        win = [s for s in timed if t <= s[0] < t + span]; txt = ' '.join(s[3] for s in win)
        if txt and _hallucinated(txt): t += step; continue   # Whisper loops (e.g. music): ignore the window
        if txt:
            w = max(len(txt.split()), 1)
            out.append({'t0': t, 't1': t + span, 'text': txt, 'emo_terms': len({m.lower() for m in EMO.findall(txt)}),
                        'story': len(STORY.findall(txt)) / w * 100, 'hook': len(HOOK_Q.findall(txt)),
                        'react': len(REACT.findall(txt)), 'reveal': len(REVEAL.findall(txt)), 'laugh_tags': len(LAUGH_TAG.findall(txt)),
                        'speakers': len({s[2] for s in win if s[2]}), 'turns': sum(1 for i in range(1, len(win)) if win[i][2] and win[i][2] != win[i-1][2])})
        t += step
    return out

def _events(curve, idx, thr, other_idx=None):
    ev = []; cur = None
    for r in curve:
        v = r[idx]; dom = other_idx is None or v >= r[other_idx]
        if v >= thr and dom:
            if cur and r[0] - cur['end'] <= 5.5: cur['end'] = r[0] + 10; cur['peak'] = max(cur['peak'], v); cur['n'] += 1
            else: cur = {'start': r[0], 'end': r[0] + 10, 'peak': v, 'n': 1}; ev.append(cur)
    return ev

def _adaptive_thr(curve, idx, floor=0.12, ceil=0.30):
    """Adaptive threshold per episode: quiet host laughs (podcasts without an audience) never reach 0.30."""
    v = np.array([r[idx] for r in curve]) if curve else np.array([0.0])
    med = float(np.median(v)); mad = float(np.median(np.abs(v - med))) or 0.01
    return min(ceil, max(floor, med + 6 * mad))

def _excerpt(segs, t0, t1):
    return ' '.join(s[3] for s in segs if s[0] is not None and t0 <= s[0] < t1)[:600]

def analyse(c, item_id, audio=None, segs=None, offset_s=0.0):
    """offset_s: start of the analysed audio within the episode (e.g. 180 s) — curve and transcript on the same timeline."""
    if segs is None:
        r = c.execute("SELECT segments FROM transcripts WHERE item_id=?", (item_id,)).fetchone()
        segs = json.loads(r[0]) if r else []
    t0 = time.time()
    if audio is not None:
        curve = [[r[0] + offset_s] + r[1:] for r in audio_curve(audio)]
        c.execute("INSERT OR REPLACE INTO audio_curves VALUES(?,?,?,?,?)", (item_id, 10.0, 5.0, json.dumps(curve), db.now()))
    else:
        r = c.execute("SELECT curve FROM audio_curves WHERE item_id=?", (item_id,)).fetchone(); curve = json.loads(r[0]) if r else []
    t_audio = time.time() - t0
    out = []
    thr_l = _adaptive_thr(curve, 1)
    for e in _events(curve, 1, thr_l, 2):        # laughter dominates applause
        kind_l = 'laughter' if e['peak'] >= 0.30 else 'laughter_quiet'   # quiet = probably host/studio laughter
        out.append((kind_l, e['start'], e['end'], e['peak'] * (1 + 0.3 * e['n']), {'peak': e['peak'], 'windows': e['n'], 'thr': round(thr_l, 3)}))
    for e in _events(curve, 2, 0.35, 1):          # applause/cheering dominates laughter
        out.append(('applause', e['start'], e['end'], e['peak'] * (1 + 0.3 * e['n']), {'peak': e['peak'], 'windows': e['n']}))
    tw = text_windows(segs)
    if tw:
        st = np.array([w['story'] for w in tw]); thr_story = max(np.percentile(st, 85), 1.5)   # relative: top 15% of the episode
        for i, w in enumerate(tw):
            nxt = tw[i + 1:i + 5]   # next ~80 s: is there a reaction/laugh (payoff)?
            payoff = sum(x['react'] + x['laugh_tags'] for x in nxt) + w['react'] + w['laugh_tags']
            if w['emo_terms'] >= 2:
                out.append(('emotional', w['t0'], w['t1'], w['emo_terms'], {'distinct_terms': w['emo_terms']}))
            if w['story'] >= thr_story:
                out.append(('story', w['t0'], w['t1'] + (20 if payoff else 0), round(w['story'] + w['hook'] + 1.5 * min(payoff, 3), 2),
                            {'narrative_per100w': round(w['story'], 1), 'hooks': w['hook'], 'payoff_signals': payoff, 'speakers': w['speakers']}))
            if w['react'] >= 2:
                out.append(('reaction', w['t0'], w['t1'], w['react'] + w['hook'], {'reactions': w['react']}))
            if w['reveal'] >= 1 and (w['react'] or w['story'] >= thr_story * 0.7):
                out.append(('revelation', w['t0'], w['t1'], 2 + w['reveal'] + w['react'], {'reveal_terms': w['reveal']}))
            if w['laugh_tags'] >= 2:
                out.append(('laughter_text', w['t0'], w['t1'], w['laugh_tags'], {'laugh_tags_in_transcript': w['laugh_tags']}))
    # merge overlapping text windows of the same kind (keep the highest)
    out.sort(key=lambda x: (x[0], x[1])); merged = []
    for k in out:
        if merged and merged[-1][0] == k[0] and k[0] in TEXT_KINDS and k[1] < merged[-1][2]:
            if k[3] > merged[-1][3]: merged[-1] = k
        else: merged.append(k)
    if curve: c.execute("DELETE FROM moments WHERE item_id=?", (item_id,))
    else: c.execute(f"DELETE FROM moments WHERE item_id=? AND kind IN ({','.join('?'*len(TEXT_KINDS))})", (item_id, *TEXT_KINDS))  # keeps audio moments
    for kind, s, e, sc, ev in merged:
        setup0 = max(0, s - 45) if kind in AUDIO_KINDS else s
        c.execute("INSERT INTO moments(item_id,start,end,kind,score,evidence,excerpt,method,created) VALUES(?,?,?,?,?,?,?,?,?)",
                  (item_id, setup0, e, kind, round(float(sc), 3), json.dumps(ev), _excerpt(segs, setup0, e),
                   'AST-10s' if kind in AUDIO_KINDS else 'text-cues', db.now()))
    c.commit()
    cnt = {}
    for m in merged: cnt[m[0]] = cnt.get(m[0], 0) + 1
    return {'item': item_id, 'audio_analysis_s': round(t_audio, 1), 'windows': len(curve), 'moments': cnt}
