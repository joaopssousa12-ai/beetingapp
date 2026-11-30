"""Strategy B v2 (29/11): chapters and prior signals, with the corrections learned in Pilot 2.
 - is_promo(): trailers, return announcements, promos, music releases, subscription calls. Never excludes by duration alone.
 - locate_topic(): the chapter time is NOT the start of the moment (dynamic ads shift the RSS audio). Looks for the
   topic's words in the transcript around the chapter (±8 min) and returns where the topic really starts.
 - plan_extension(): decides whether the window needs to grow (story starts before / payoff comes after the window).
 - comment_hotspots(): groups comments with timestamps (±25 s) weighted by likes and mentions; they are DISCOVERY CLUES,
   not decisions. Only for long episodes (in short clips the real tests had almost none).
 - map_video_to_audio(): converts a video time into an approximate RSS-audio time (duration difference) and confirms it in
   the audio transcript with the comment's words."""
import re
from . import db

PROMO = re.compile(r"\b(trailer|teaser|sneak peek|preview|promo|coming soon|returning|we'?re back|is back|back (?:on|in) (?:january|"
                   r"february|march|april|may|june|july|august|september|october|november|december|\d{4})|new season|season \d+ (?:is )?"
                   r"(?:here|coming|out)|announcement|introducing|out now|pre-?order|tickets? (?:on sale|out now)|"
                   r"subscribe (?:now|today)|patreon|bonus content|ad[- ]free|welcome to the (?:show|podcast) trailer)\b|\bnew music\s*:", re.I)
STOP = set("the a an and or of to in on for with at by from is are was were be this that it its i you we he she they my your "
           "our his her their what why how when who about story stories part ep episode chapter s t".split())

def is_promo(title, description='', duration_s=None):
    t = f"{title or ''}"
    if PROMO.search(t): return True
    if duration_s and duration_s < 180 and PROMO.search((description or '')[:300]): return True   # short + promo text
    return False

def keywords(chapter_title):
    w = [x for x in re.findall(r"[a-z0-9']+", chapter_title.lower()) if x not in STOP and len(x) > 2]
    return w[:6]

def locate_topic(segs, chapter_title, chapter_t, radius=480):
    """Returns (start_s, hits) where the chapter's topic really begins, or (None, 0)."""
    kws = keywords(chapter_title)
    if not kws: return None, 0
    near = [s for s in segs if s[0] is not None and abs(s[0] - chapter_t) <= radius]
    hits = [s for s in near if any(k in s[3].lower() for k in kws)]
    if not hits: return None, 0
    # densest cluster (120 s) of mentions, not the first isolated mention
    best = max(hits, key=lambda h: sum(1 for x in hits if 0 <= x[0] - h[0] <= 120))
    return max(0, best[0] - 20), len(hits)        # 20 s of context before the topic's cluster

NARR_END = re.compile(r"\b(and then|so then|anyway|next thing|turns out|but then|and he goes|and she goes|so i)\W*$", re.I)
PAYOFF = re.compile(r"(\[laugh|\(laugh|no way|oh my god|that's (?:insane|crazy|wild)|what\?|unbelievable|i can't believe)", re.I)

def plan_extension(segs, win, max_extra=480, step=180):
    """Window [a, b] already transcribed -> new windows to transcribe (before/after) when the narrative is cut off."""
    a, b = win; inside = [s for s in segs if s[0] is not None and a <= s[0] < b]
    if not inside: return []
    tail = ' '.join(s[3] for s in inside if s[0] >= b - 60); head = ' '.join(s[3] for s in inside if s[0] < a + 45)
    plan = []
    if NARR_END.search(tail.strip()) or not PAYOFF.search(' '.join(s[3] for s in inside)):
        plan.append([b, b + min(step, max_extra)])
    if re.match(r"^\s*(and|so|but|because|then|he|she|they)\b", head, re.I):   # starts mid-story
        plan.append([max(0, a - 120), a])
    return plan

def comment_hotspots(comments, gap=25, min_score=1.0):
    """comments: [{'t': s, 'likes': n, 'text': ...}] -> clusters ordered by score (likes + mentions)."""
    cs = sorted(comments, key=lambda x: x['t']); clusters = []
    for c in cs:
        if clusters and c['t'] - clusters[-1]['end'] <= gap:
            cl = clusters[-1]; cl['end'] = c['t']; cl['items'].append(c)
        else: clusters.append({'start': c['t'], 'end': c['t'], 'items': [c]})
    for cl in clusters:
        cl['mentions'] = len(cl['items']); cl['likes'] = sum(x['likes'] for x in cl['items'])
        cl['score'] = cl['mentions'] + cl['likes'] ** 0.5
        cl['words'] = sorted({w for x in cl['items'] for w in re.findall(r"[a-z]{4,}", x['text'].lower())} - STOP)[:12]
    return sorted([c for c in clusters if c['score'] >= min_score], key=lambda c: -c['score'])

def map_video_to_audio(t_video, video_dur, audio_dur, audio_segs=None, words=(), radius=300):
    """Approximate estimate (duration difference spread proportionally) + confirmation by words in the transcript."""
    est = t_video * (audio_dur / video_dur) if video_dur and audio_dur else t_video
    if audio_segs and words:
        hits = [s for s in audio_segs if s[0] is not None and abs(s[0] - est) <= radius and any(w in s[3].lower() for w in words)]
        if hits: return min(hits, key=lambda s: abs(s[0] - est))[0], 'confirmado por texto'
    return round(est, 1), 'estimativa por duração (por confirmar)'


def confirm_in_audio(audio_segs, words, est, radius=300, span=30.0, min_distinct=2):
    """v3 (30/11): a comment's words confirm a time only if >=2 DIFFERENT words fall inside the same 30 s span
    (a single common word, e.g. a name said all episode, confirmed a wrong time in Round 4). Returns (t, how, n_words)."""
    hits = [(s[0], w) for s in audio_segs if s[0] is not None and abs(s[0] - est) <= radius
            for w in words if w in s[3].lower()]
    best = None
    for t0, _ in hits:
        ws = {w for t, w in hits if 0 <= t - t0 <= span}
        if len(ws) >= min_distinct and (not best or len(ws) > best[2] or (len(ws) == best[2] and abs(t0 - est) < abs(best[0] - est))):
            best = (t0, 'confirmado por texto (>=2 palavras)', len(ws))
    return best or (round(est, 1), 'não confirmado (estimativa por duração)', len({w for _, w in hits}))


def confirm_rare(audio_segs, words, est, radius=240, span=30.0):
    """v4 (30/11): confirm with the comment's words weighted by RARITY in the window. A word said in many segments
    (a host's name) is no evidence; a word said 1-2 times is. Score of a 30 s span = sum over distinct words of
    1/count_in_window. Confirmed when score >= 1.0 (one rare word, or several semi-rare). Ties -> nearest to estimate."""
    near = [s for s in audio_segs if s[0] is not None and abs(s[0] - est) <= radius]
    cnt = {w: sum(1 for s in near if w in s[3].lower()) for w in words}
    hits = [(s[0], w) for s in near for w in words if cnt[w] and w in s[3].lower()]
    best = None
    for t0, _ in hits:
        ws = {w for t, w in hits if 0 <= t - t0 <= span}
        sc = sum(1 / cnt[w] for w in ws)
        if sc >= 1.0 and (not best or sc > best[2] + 1e-9 or (abs(sc - best[2]) < 1e-9 and abs(t0 - est) < abs(best[0] - est))):
            best = (t0, 'confirmado por texto (palavras raras)', round(sc, 2))
    return best or (round(est, 1), 'não confirmado (estimativa por duração)', 0)
