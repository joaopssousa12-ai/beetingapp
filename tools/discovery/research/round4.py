# Round 4: ~30 long episodes with official video found via channel UPLOADS (0 searches) + RSS twin + comments + classifier.
import sys, json, re, sqlite3, datetime as dt
sys.path.insert(0, '/home/user/beetingapp/tools/yt_api'); sys.path.insert(0, '/home/user/beetingapp')
import yt_api_search as y
from tools.discovery.mdcat.adapters import youtube as YT
from tools.discovery.mdcat import strategy_b as SB, comment_classifier as CC, db
YT.API_ON = True
S = '/tmp/claude-0/-home-user-beetingapp/70e893ff-3144-5897-a3c6-07e8b23226b1/scratchpad'
c = sqlite3.connect(S + '/mdcat/catalog.sqlite'); cl = y.Client()
done = set(json.load(open(S + '/comments_scan.json')))                      # episodes scanned last round
# channel -> (show_id, country, max episodes). Known channels resolved from a seed video (channelId), new ones by handle.
SEED_VIDEOS = {'4Mr9A3V4zXo': (26, 'US', 2), '72ZNXe0sbT4': (22, 'US', 1), 'vnSyAa9xl9Y': (3, 'US', 1), 'VP-GhbMOEsw': (9, 'GB', 3),
               'JjIMGgaORz4': (31, 'AU', 3), 'gaIwACLJYB4': (71, 'AU', 2), '-lXjdDNupa0': (54, 'GB', 2), 'yDsrhBXnJUU': (None, 'GB', 2),
               'hgiDUbCC3r8': (None, 'GB', 2)}
HANDLES = {'@ParentingHell': (8, 'GB', 3), '@ShaggedMarriedAnnoyed': (15, 'GB', 2), '@HelpISextedMyBoss': (16, 'GB', 2),
           '@SpittinChiclets': (90550, 'CA', 2), '@TheRestIsFootball': (90552, 'GB', 1), '@TommyHectorLaurita': (38, 'IE', 2),
           '@OfficialGrahamNorton': (104966, 'GB', 3)}
for v, (sid, ctry, mx) in list(SEED_VIDEOS.items()):
    if sid is None:
        sid = c.execute("SELECT i.show_id FROM video_links v JOIN items i ON i.id=v.item_id WHERE v.video_id=?", (v,)).fetchone()[0]
        SEED_VIDEOS[v] = (sid, ctry, mx)
seed = {x['id']: x['snippet']['channelId'] for x in y.video_details(cl, list(SEED_VIDEOS))}
CHANNELS = [(seed[v],) + SEED_VIDEOS[v] for v in SEED_VIDEOS if v in seed] + [(h,) + HANDLES[h] for h in HANDLES]
COMPIL = re.compile(r"\b(best (?:of|bits|moments)|compilation|funniest moments|top \d+|supercut|highlights|#shorts)\b", re.I)

def sim(a, b):
    A, B = set(db.norm(a).split()) - SB.STOP, set(db.norm(b).split()) - SB.STOP
    return len(A & B) / max(1, min(len(A), len(B)))

pairs, log = [], []
for ch, sid, ctry, mx in CHANNELS:
    try: ids = y.channel_uploads(cl, ch, max_items=50)
    except Exception as e: log.append((ch, 'ERR ' + str(e)[:80])); continue
    if not ids: log.append((ch, 'handle not found')); continue
    vids = [v for v in y.video_details(cl, ids) if (y.iso_dur(v['contentDetails'].get('duration')) or 0) >= 1200]
    eps = c.execute("SELECT id, title, published, duration_s FROM items WHERE show_id=? AND published>=date('now','-120 days')", (sid,)).fetchall()
    got = 0
    for v in sorted(vids, key=lambda v: -int(v['statistics'].get('viewCount', 0))):
        if v['id'] in done or got >= mx: continue
        t = v['snippet']['title']; vd = y.iso_dur(v['contentDetails'].get('duration')); vp = v['snippet']['publishedAt'][:10]
        kind = 'compilacao' if COMPIL.search(t) else 'episodio'
        best = None
        for eid, et, ep, ed in eps:
            if not ep or not ed: continue
            dd = abs((dt.date.fromisoformat(ep[:10]) - dt.date.fromisoformat(vp)).days)
            r = ed / vd
            if dd > 10 or not (0.85 <= r <= 1.35): continue
            s = sim(t, et) - 0.03 * dd
            if not best or s > best[0]: best = (s, eid, et, ed, dd)
        if not best or best[0] < 0.34: continue            # no title evidence -> no twin (guest/title must match)
        pairs.append({'video': v['id'], 'v_title': t, 'v_dur': vd, 'v_pub': vp, 'views': int(v['statistics'].get('viewCount', 0)),
                      'channel': v['snippet']['channelTitle'], 'item': best[1], 'a_title': best[2], 'a_dur': best[3], 'days': best[4],
                      'sim': round(best[0], 2), 'kind': kind, 'country': ctry, 'show_id': sid, 'chapters': YT.chapters(v['snippet'].get('description', ''))})
        got += 1
    log.append((ch, f'{len(ids)} uploads, {len(vids)} long, {got} twins'))
for l in log: print(*l, flush=True)
pairs = pairs[:32]
for p in pairs:
    r = YT.timestamp_comments(p['video'], pages=1, include_owner=True)
    items = [x for x in r['items'] if 0 < x['t'] < p['v_dur']]
    for x in items: x['label'], x['mscore'] = CC.classify(x['text'], x['likes'], x['owner'])
    mom = [x for x in items if x['label'] == 'moment']
    hs = SB.comment_hotspots([dict(x, likes=x['likes'] * x['mscore']) for x in mom], min_score=1.0)
    p.update(n_ts=len(items), labels={l: sum(1 for x in items if x['label'] == l) for l in {x['label'] for x in items}},
             hotspots=[{'start': h['start'], 'end': h['end'], 'score': round(h['score'], 1), 'mentions': h['mentions'],
                        'texts': [x['text'][:200] for x in h['items'][:4]]} for h in hs[:4]],
             all_comments=[{k: x[k] for k in ('t', 'likes', 'text', 'label', 'mscore', 'owner')} for x in items])
    print(p['channel'][:22], '|', p['v_title'][:45], '| sim', p['sim'], '| ts', len(items), '| moment', len(mom), '| top', [(h['start'] // 60, h['start'] % 60, round(h['score'], 1)) for h in hs[:3]], flush=True)
json.dump(pairs, open(S + '/r4/round4_scan.json', 'w'), ensure_ascii=False, indent=1)
print('QUOTA', y.quota_used_today())
