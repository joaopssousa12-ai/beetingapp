"""Audio(RSS) -> video timestamp mapping by transcript ANCHORS.
Podcast audio and video differ by: different intro/outro, inserted ads (dynamic in audio),
edited cuts. Total duration is not enough. Method: unique 6-word sequences present in both transcripts ->
pairs (t_audio, t_video) -> robust local offset (median per neighbourhood). Detects jumps (ads/edits).
Needs the VIDEO transcript: comes from a video file obtained by an authorised route, or from captions
(vidIQ transcript = credits; YouTube API captions only for the channel owner). Without it, there is no precise mapping."""
import re, statistics

def _tok(segs):
    out = []
    for s in segs:
        if s[0] is None: continue
        ws = re.findall(r"[a-z0-9']+", s[3].lower()); n = max(len(ws), 1)
        dur = (s[1] or s[0]) - s[0]
        out += [(s[0] + dur * i / n, w) for i, w in enumerate(ws)]
    return out

def anchors(a_segs, v_segs, n=6):
    A, V = _tok(a_segs), _tok(v_segs)
    def grams(T):
        d = {}
        for i in range(len(T) - n + 1):
            k = ' '.join(w for _, w in T[i:i + n]); d.setdefault(k, []).append(T[i][0])
        return {k: v[0] for k, v in d.items() if len(v) == 1}     # unique sequences only
    ga, gv = grams(A), grams(V)
    return sorted((ga[k], gv[k]) for k in ga.keys() & gv.keys())

def offset_map(pairs, win=120.0):
    """[(t_audio, offset)] smoothed; offset = t_video - t_audio. Discards outliers (>15 s from the local median)."""
    if not pairs: return []
    out = []
    for ta, tv in pairs:
        loc = [b - a for a, b in pairs if abs(a - ta) <= win]
        med = statistics.median(loc)
        if abs((tv - ta) - med) <= 15: out.append((ta, round(med, 2)))
    return out

def map_time(omap, t_audio):
    """Audio time -> video time (nearest offset). None if there are no anchors within 5 min."""
    if not omap: return None
    ta, off = min(omap, key=lambda x: abs(x[0] - t_audio))
    return round(t_audio + off, 2) if abs(ta - t_audio) <= 300 else None

def jumps(omap, thr=8.0):
    """Points where the offset changes > thr s (ad inserted in the audio or a cut in the video)."""
    return [(omap[i][0], omap[i][1] - omap[i - 1][1]) for i in range(1, len(omap)) if abs(omap[i][1] - omap[i - 1][1]) > thr]
