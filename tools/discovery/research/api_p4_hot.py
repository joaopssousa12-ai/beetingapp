# P4 audiovisual matching + Hot Ones / Graham Norton scan. Key only via proxy. Search budget for this script: <=8.
import sys, json, re
sys.path.insert(0, '/home/user/beetingapp/tools/yt_api'); sys.path.insert(0, '/home/user/beetingapp')
import yt_api_search as y
from tools.discovery.mdcat.adapters import youtube as YT
from tools.discovery.mdcat import strategy_b as SB
YT.API_ON = True
S = '/tmp/claude-0/-home-user-beetingapp/70e893ff-3144-5897-a3c6-07e8b23226b1/scratchpad'
cl = y.Client(); out = {'p4': {}, 'channels': {}}
def det(ids):
    return [{'id': v['id'], 'title': v['snippet']['title'], 'channel': v['snippet']['channelTitle'], 'channel_id': v['snippet']['channelId'],
             'published': v['snippet']['publishedAt'][:10], 'dur': y.iso_dur(v['contentDetails']['duration']),
             'views': int(v['statistics'].get('viewCount', 0)), 'desc': v['snippet'].get('description', '')} for v in y.video_details(cl, ids)]

# ---- Pillar 4: Moth via uploads (no search), others via 1 search each ----
moth = det(y.channel_uploads(cl, '@TheMoth', max_items=400))
for key, names in {'104856': ['Kristina Nasi', 'Caroline Connolly'], '104825': ['Adam Wade', 'Tere Figueras']}.items():
    out['p4'][key] = [dict(v, desc=v['desc'][:300]) for v in moth if any(n.lower() in (v['title'] + v['desc']).lower() for n in names)]
SEARCH = {'16988': 'RISK! podcast Nelson Lugo The Magus', '30291': 'Snap Judgment Lynn Harris Tonya Harding',
          '31186': 'Diary of a CEO Mike Dowd corrupt police officer', '48394': 'Will and Woody ghost stories'}
for key, q in SEARCH.items():
    ids = y.search_ids(cl, q, pages=1)
    out['p4'][key] = [dict(v, desc=v['desc'][:300]) for v in det(ids[:15])]
for k, v in out['p4'].items(): print('P4', k, [(x['title'][:50], x['channel'][:20], x['dur']) for x in v[:5]], flush=True)

# ---- Hot Ones / Graham Norton: uploads -> details -> chapters -> comments (top 6 by views, >5 min) ----
for name, handles, rx in [('Hot Ones', ['@FirstWeFeast'], r'hot ones'), ('Graham Norton', ['@OfficialGrahamNorton', '@TheGrahamNortonShow'], r'.')]:
    ids = []
    for h in handles:
        ids = y.channel_uploads(cl, h, max_items=100)
        if ids: out['channels'][name] = {'handle': h}; break
    if not ids: out['channels'][name] = {'handle': None, 'error': 'handle not found'}; continue
    vids = [v for v in det(ids) if re.search(rx, v['title'], re.I)]
    longv = sorted([v for v in vids if (v['dur'] or 0) > 300], key=lambda v: -v['views'])[:6]
    rec = out['channels'][name]; rec.update(n_uploads=len(ids), n_match=len(vids),
               dur_mix={'<=60s': sum(1 for v in vids if (v['dur'] or 0) <= 60), '1-5min': sum(1 for v in vids if 60 < (v['dur'] or 0) <= 300),
                        '5-15min': sum(1 for v in vids if 300 < (v['dur'] or 0) <= 900), '>15min': sum(1 for v in vids if (v['dur'] or 0) > 900)},
               top=[])
    for v in longv:
        r = YT.timestamp_comments(v['id'], pages=1)
        items = [x for x in r['items'] if 0 < x['t'] < (v['dur'] or 1e9)]
        hs = SB.comment_hotspots(items, min_score=1.0)
        rec['top'].append({k: v[k] for k in ('id', 'title', 'published', 'dur', 'views')} | {'chapters': YT.chapters(v['desc']), 'n_ts': len(items),
                           'hotspots': [{'start': h['start'], 'score': round(h['score'], 1), 'mentions': h['mentions'], 'texts': [x['text'][:160] for x in h['items'][:3]]} for h in hs[:4]]})
        print(name, v['title'][:55], v['dur'], v['views'], 'ts', len(items), 'chap', len(rec['top'][-1]['chapters']), flush=True)
json.dump(out, open(S + '/api_p4_hot.json', 'w'), ensure_ascii=False, indent=1)
print('QUOTA', y.quota_used_today())
