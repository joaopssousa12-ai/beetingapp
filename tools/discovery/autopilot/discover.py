"""Autopilot discovery (Ronda 6): official SHORT clips (45 s–8 min) from comedy/entertainment channels, ranked without
human input. Why short official clips: the free vidIQ import returns 1080p up to ~8 min (long episodes drop to 360p),
the moment is already isolated by the channel, and transcription takes seconds.

Ranking = outlier score (views / channel median of the same upload window) x recency x country weight (GB > US > IE/CA/AU)
x pillar balance, with diversity (max N per channel) and the used-content history excluded.
Costs: per channel 1 channels.list + 1 playlistItems + 1 videos.list (general quota, 0 search). Cached 24 h.
Usage: discover.py [--top 30] [--out FILE]. Needs YT_API_ENABLED=1 and YT_API_STATE (quota ledger)."""
import sys, os, json, re, statistics, argparse, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'yt_api'))
import yt_api_search as y

COUNTRY_W = {'GB': 1.35, 'US': 1.15, 'IE': 1.05, 'CA': 1.0, 'AU': 1.0}
SKIP = re.compile(r"\b(full episode|trailer|teaser|promo|official video|music video|performs?|performance|live performance|"
                  r"song|sings?|compilation|best of|top \d+|every .* from series|livestream|podcast trailer|#shorts)\b", re.I)

def load_sources(path=os.path.join(HERE, 'sources.json')):
    src = json.load(open(path)); auto = os.path.join(HERE, 'sources_auto.json')
    if os.path.exists(auto):                   # probation sources found by expand_sources.py (dropped ones excluded)
        src['channels'] += [dict(s, series=None) for s in json.load(open(auto))['channels'] if s.get('status') != 'dropped']
    p24 = os.path.join(HERE, 'sources_p24.json')
    if os.path.exists(p24):                    # Ronda 8: official podcast channels + official clip pages (P2/P4)
        have = {s['handle'].lower() for s in src['channels']}
        src['channels'] += [s for s in json.load(open(p24))['channels'] if s['handle'].lower() not in have and s.get('kind') != 'full']
    return src

PILLAR_TARGET = {'1': 0.30, '2': 0.30, '3': 0.20, '4': 0.20}    # long-run guidance: used to RESERVE room per pillar, never to force weak picks

def used_ids(history_paths):
    ids = set()
    for p in history_paths:
        if os.path.exists(p): ids |= set(re.findall(r'[A-Za-z0-9_-]{11}', open(p, errors='ignore').read()))
    return ids

def discover(top=30, per_channel=2, history=(), min_s=45, max_s=480, max_age_days=1100):
    cl = y.Client(); src = load_sources(); used = used_ids(history); now = dt.datetime.now(dt.timezone.utc)
    pool, log = [], []
    for s in src['channels']:
        try: ids = y.channel_uploads(cl, s['handle'], max_items=150 if s.get('evergreen') else 50)
        except y.QuotaGuard as e: log.append((s['handle'], 'QUOTA ' + str(e)[:60])); break      # stop cleanly, keep what we have
        except Exception as e: log.append((s['handle'], 'ERR ' + str(e)[:60])); continue        # one failing source never stops the rest
        if not ids: log.append((s['handle'], 'handle not found')); continue
        vids = y.video_details(cl, ids)
        asp = {}
        for k in range(0, len(ids), 50):           # player embed size -> aspect BEFORE importing (1 unit / 50 ids)
            b = cl.call('videos', {'part': 'player', 'id': ','.join(ids[k:k+50]), 'maxWidth': 480})
            for it in b.get('items', []):
                pl = it.get('player', {}); w, h = int(pl.get('embedWidth') or 0), int(pl.get('embedHeight') or 0)
                asp[it['id']] = round(w / h, 2) if h else None
        views = [int(v['statistics'].get('viewCount', 0)) for v in vids if v['statistics'].get('viewCount')]
        med = statistics.median(views) if views else 1
        n = 0
        for v in vids:
            d = y.iso_dur(v['contentDetails'].get('duration')) or 0; t = v['snippet']['title']
            if v['id'] in used or not (min_s <= d <= s.get('max_s', max_s)) or SKIP.search(t): continue
            age = (now - dt.datetime.fromisoformat(v['snippet']['publishedAt'].replace('Z', '+00:00'))).days
            if age > max_age_days and not s.get('evergreen'): continue
            vc = int(v['statistics'].get('viewCount', 0)); outlier = vc / max(med, 1)
            rec = 1.0 if age <= 30 else 0.85 if age <= 180 else (0.8 if s.get('evergreen') else 0.7)
            if d > 480: rec *= 0.85                 # 8-15 min: free import gives 720p, not 1080p
            a = asp.get(v['id']); horiz = bool(a and a > 1.2)
            # vertical official clips usually carry the channel's own burned-in captions -> low added value for Mic Drop
            score = round(min(outlier, 8) * rec * COUNTRY_W.get(s['country'], 0.9) * (1.0 if horiz else 0.35), 2)
            pool.append({'video': v['id'], 'title': t, 'channel': v['snippet']['channelTitle'], 'handle': s['handle'],
                         'country': s['country'], 'pillar_hint': s['pillar'], 'series_hint': s.get('series'), 'dur': d,
                         'views': vc, 'channel_median': int(med), 'outlier': round(outlier, 2), 'age_days': age, 'aspect': a, 'horizontal': horiz, 'score': score})
            n += 1
        log.append((s['handle'], f'{len(ids)} uploads, {n} eligible, median {int(med)}'))
    pool.sort(key=lambda r: -r['score'])
    picked, per, ids = [], {}, set()
    def take(r):
        picked.append(r); ids.add(r['video']); per[r['handle']] = per.get(r['handle'], 0) + 1
    # pass 1: reserve room for every pillar (P2/P4 no longer crowded out by high-outlier P1/P3 clips)
    for pil, share in PILLAR_TARGET.items():
        k = 0
        for r in pool:
            if k >= round(top * share): break
            if str(r['pillar_hint']) == pil and per.get(r['handle'], 0) < per_channel: take(r); k += 1
    # pass 2: fill what is left by score alone
    for r in pool:
        if len(picked) >= top: break
        if r['video'] not in ids and per.get(r['handle'], 0) < per_channel: take(r)
    return picked, log, y.quota_used_today()

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--top', type=int, default=30); ap.add_argument('--out', default='autopilot_candidates.json')
    ap.add_argument('--history', nargs='*', default=[]); a = ap.parse_args()
    picked, log, q = discover(a.top, history=a.history)
    for l in log: print(*l)
    for r in picked: print(f"{r['score']:5.2f} {'H' if r['horizontal'] else 'V'} x{r['outlier']:<5} {r['country']} P{r['pillar_hint']} {r['dur']:>4}s {r['age_days']:>4}d | {r['channel'][:22]} | {r['title'][:70]} | {r['video']}")
    json.dump(picked, open(a.out, 'w'), ensure_ascii=False, indent=1); print('QUOTA', q)
