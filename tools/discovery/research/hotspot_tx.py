# Transcribe only the RSS-audio windows around comment hotspots (no API calls).
import sys, json, time, sqlite3
sys.path.insert(0, '/home/user/beetingapp')
from tools.discovery.mdcat import transcripts as TX, strategy_b as SB
S = '/tmp/claude-0/-home-user-beetingapp/70e893ff-3144-5897-a3c6-07e8b23226b1/scratchpad'
c = sqlite3.connect(S + '/mdcat/catalog.sqlite'); scan = json.load(open(S + '/comments_scan.json'))
# (video_id, video time s, comment keywords) — chosen because the comments describe a MOMENT (not a discussion)
H = [('4Mr9A3V4zXo', 22*60+7, ['allen', 'wrench', 'septum']), ('4Mr9A3V4zXo', 7*60+50, ['war', 'ww2', 'world']),
     ('4Mr9A3V4zXo', 97*60+22, ['peeping', 'tom']), ('el_oC5zPJO0', 13*60+40, ['seminary', 'semen']),
     ('72ZNXe0sbT4', 40*60+15, ['elmo']), ('vnSyAa9xl9Y', 48*60+8, ['gorilla', 'pilot', 'rollerblad']),
     ('qn0eDHgKBzA', 20*60+15, ['dryer', 'old']), ('ZC7rQ3BYu6I', 31*60+42, ['palantir', 'works']),
     ('yDsrhBXnJUU', 12*60+37, [])]
out = []
for vid, tv, kw in H:
    x = scan[vid]; item = x['item']; ta, _ = SB.map_video_to_audio(tv, x['video_dur'], x['audio_dur'])
    a0 = max(0, ta - 240); t0 = time.time()
    url = c.execute("SELECT media_url FROM items WHERE id=?", (item,)).fetchone()[0]
    audio, _ = TX.load_audio(url, max_min=8, start_min=a0 / 60)
    segs = [[s[0] + a0, s[1] + a0, None, s[3]] for s in TX.whisper(audio)]
    hit, how = SB.map_video_to_audio(tv, x['video_dur'], x['audio_dur'], segs, kw) if kw else (ta, 'sem palavras-chave')
    out.append({'video': vid, 'item': item, 'show': x['show'], 'title': x['title'], 't_video': tv, 't_audio_est': ta, 't_audio_hit': hit,
                'how': how, 'window': [a0, a0 + 480], 'segs': segs, 'secs': round(time.time() - t0)})
    print(x['show'][:22], tv // 60, ':', tv % 60, '-> audio', int(hit // 60), ':', int(hit % 60), how, round(time.time() - t0), 's', flush=True)
    json.dump(out, open(S + '/hotspot_tx.json', 'w'), ensure_ascii=False)
