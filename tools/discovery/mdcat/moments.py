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

EMO = re.compile(r"\b(cancer|died|dying|death|funeral|cried|crying|tears|grief|lost (?:my|her|his)|divorce|hospital|scared|terrified|"
                 r"proud of|love you|i'm sorry|sorry to hear|suicide|depress\w*|anxiety|rough time|heartbr\w*|miss (?:him|her))\b", re.I)
STORY = re.compile(r"\b(so i was|i remember|one time|true story|years ago|when i was|the craziest|the worst|i'll never forget|"
                   r"and then|next thing|turns out|all of a sudden|he goes|she goes|he said|she said|i said|we were|i went|"
                   r"police|arrested|famous|met (?:him|her)|backstage|on set|called me|phone call)\b", re.I)
HOOK_Q = re.compile(r"\b(what happened|no way|are you serious|what did you do|how did that|really\?)", re.I)

def text_windows(segs, span=60.0, step=20.0):
    timed = [s for s in segs if s[0] is not None]
    if not timed: return []
    end = max(s[1] or s[0] for s in timed); out = []; t = 0.0
    while t < end:
        txt = ' '.join(s[3] for s in timed if t <= s[0] < t + span)
        if txt:
            w = max(len(txt.split()), 1)
            out.append({'t0': t, 't1': t + span, 'text': txt, 'emo': len(EMO.findall(txt)),
                        'story': len(STORY.findall(txt)) / w * 100, 'hook': len(HOOK_Q.findall(txt)),
                        'speakers': len({s[2] for s in timed if t <= s[0] < t + span and s[2]})})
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

def _excerpt(segs, t0, t1):
    return ' '.join(s[3] for s in segs if s[0] is not None and t0 <= s[0] < t1)[:600]

def analyse(c, item_id, audio=None, segs=None):
    if segs is None:
        r = c.execute("SELECT segments FROM transcripts WHERE item_id=?", (item_id,)).fetchone()
        segs = json.loads(r[0]) if r else []
    t0 = time.time(); curve = audio_curve(audio) if audio is not None else []; t_audio = time.time() - t0
    out = []
    for e in _events(curve, 1, 0.30, 2):          # laughter dominates applause
        out.append(('laughter', e['start'], e['end'], e['peak'] * (1 + 0.3 * e['n']), {'peak': e['peak'], 'windows': e['n']}))
    for e in _events(curve, 2, 0.35, 1):          # applause/cheering dominates laughter
        out.append(('applause', e['start'], e['end'], e['peak'] * (1 + 0.3 * e['n']), {'peak': e['peak'], 'windows': e['n']}))
    tw = text_windows(segs)
    if tw:
        st = np.array([w['story'] for w in tw]); thr_story = max(np.percentile(st, 85), 1.5)   # relative: top 15% of the episode
        for w in tw:
            if w['emo'] >= 2:
                out.append(('emotional', w['t0'], w['t1'], w['emo'], {'emotional_terms': w['emo']}))
            if w['story'] >= thr_story:
                out.append(('story', w['t0'], w['t1'], round(w['story'] + w['hook'], 2),
                            {'narrative_per100w': round(w['story'], 1), 'hooks': w['hook'], 'speakers': w['speakers']}))
    # merge overlapping text windows of the same kind (keep the highest)
    out.sort(key=lambda x: (x[0], x[1])); merged = []
    for k in out:
        if merged and merged[-1][0] == k[0] and k[0] in ('story', 'emotional') and k[1] < merged[-1][2]:
            if k[3] > merged[-1][3]: merged[-1] = k
        else: merged.append(k)
    if audio is not None: c.execute("DELETE FROM moments WHERE item_id=?", (item_id,))
    else: c.execute("DELETE FROM moments WHERE item_id=? AND kind IN ('story','emotional')", (item_id,))   # keeps the audio moments
    for kind, s, e, sc, ev in merged:
        setup0 = max(0, s - 45) if kind in ('laughter', 'applause') else s
        c.execute("INSERT INTO moments(item_id,start,end,kind,score,evidence,excerpt,method,created) VALUES(?,?,?,?,?,?,?,?,?)",
                  (item_id, setup0, e, kind, round(float(sc), 3), json.dumps(ev), _excerpt(segs, setup0, e),
                   'AST-10s' if kind in ('laughter', 'applause') else 'text-cues', db.now()))
    c.commit()
    cnt = {}
    for m in merged: cnt[m[0]] = cnt.get(m[0], 0) + 1
    return {'item': item_id, 'audio_analysis_s': round(t_audio, 1), 'windows': len(curve), 'moments': cnt}
