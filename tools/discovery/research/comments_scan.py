# Comment + chapter scan for long episodes (no searches). Key only via proxy (X-Goog-Api-Key); never in env/files.
import sys, json, re, sqlite3
sys.path.insert(0, '/home/user/beetingapp/tools/yt_api'); sys.path.insert(0, '/home/user/beetingapp')
import yt_api_search as y
from tools.discovery.mdcat.adapters import youtube as YT
from tools.discovery.mdcat import strategy_b as SB
YT.API_ON = True
S = '/tmp/claude-0/-home-user-beetingapp/70e893ff-3144-5897-a3c6-07e8b23226b1/scratchpad'
c = sqlite3.connect(S + '/mdcat/catalog.sqlite')
rows = c.execute("""SELECT v.item_id, v.video_id, i.creator, i.title, v.duration_s, i.duration_s FROM video_links v JOIN items i ON i.id=v.item_id
                    WHERE v.channel_official=1 AND v.duration_s>1800 GROUP BY v.video_id ORDER BY v.duration_s DESC""").fetchall()
cl = y.Client(); out = {}
vids = y.video_details(cl, [r[1] for r in rows])          # 1 unit per 50 IDs
desc = {v['id']: v['snippet'].get('description', '') for v in vids}
MOMENT = re.compile(r"\b(clip|best (?:part|moment|bit)|funniest|story|had me|dying|crying|lmao|lol|😂|🤣|killed me|legend|lost it|the way he|when he|when she)\b", re.I)
for item, vid, show, title, vdur, adur in rows:
    r = YT.timestamp_comments(vid, pages=2)
    items = [x for x in r['items'] if 0 < x['t'] < (vdur or 1e9)]
    for x in items: x['moment_words'] = bool(MOMENT.search(x['text']))
    hs = SB.comment_hotspots(items, min_score=1.0)
    out[vid] = {'item': item, 'show': show, 'title': title, 'video_dur': vdur, 'audio_dur': adur,
                'chapters': YT.chapters(desc.get(vid, '')), 'n_ts_comments': len(items),
                'hotspots': [{'start': h['start'], 'end': h['end'], 'score': round(h['score'], 1), 'mentions': h['mentions'], 'likes': h['likes'],
                              'moment_words': any(x['moment_words'] for x in h['items']), 'texts': [x['text'][:140] for x in h['items'][:3]]} for h in hs[:6]]}
    print(show[:24], '|', title[:40], '| ts-comments', len(items), '| chapters', len(out[vid]['chapters']), '| top', [(h['start'] // 60, h['start'] % 60, round(h['score'], 1)) for h in hs[:3]], flush=True)
json.dump(out, open(S + '/comments_scan.json', 'w'), ensure_ascii=False)
print('QUOTA', y.quota_used_today())
