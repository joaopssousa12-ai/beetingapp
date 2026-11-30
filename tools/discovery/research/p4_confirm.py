import sys, json
sys.path.insert(0, '/home/user/beetingapp/tools/yt_api'); import yt_api_search as y
cl = y.Client(); out = {}
for k, q in {'adam_wade': 'The Moth Adam Wade deli', 'caroline_olympus': 'The Moth Caroline Connolly Mount Olympus'}.items():
    ids = y.search_ids(cl, q, pages=1)[:10]
    out[k] = [(v['id'], v['snippet']['channelTitle'], v['snippet']['title'], y.iso_dur(v['contentDetails'].get('duration')), v['snippet']['publishedAt'][:10]) for v in y.video_details(cl, ids)]
for h in ('@RISKshow', '@RISKpodcast'):
    try: ids = y.channel_uploads(cl, h, max_items=50)
    except Exception as e: ids = []
    out[h] = len(ids)
    if ids:
        out['risk_videos'] = [(v['id'], v['snippet']['title'], y.iso_dur(v['contentDetails'].get('duration'))) for v in y.video_details(cl, ids)]; break
json.dump(out, open('r4/p4_confirm.json', 'w'), ensure_ascii=False, indent=1)
for k, v in out.items(): print(k, v if not isinstance(v, list) else v[:8])
print('QUOTA', y.quota_used_today())
