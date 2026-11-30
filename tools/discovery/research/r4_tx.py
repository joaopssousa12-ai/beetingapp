# Round 4: automatic hotspot selection (classifier, no manual filter) -> RSS audio windows ±4 min -> Whisper turbo.
# Audio enclosure is downloaded once per episode to a temp dir and deleted after its windows are cut.
import sys, json, os, time, tempfile, subprocess, sqlite3, numpy as np
sys.path.insert(0, '/home/user/beetingapp')
from tools.discovery.mdcat import transcripts as TX, strategy_b as SB, comment_classifier as CC, net
S = '/tmp/claude-0/-home-user-beetingapp/70e893ff-3144-5897-a3c6-07e8b23226b1/scratchpad'
c = sqlite3.connect(S + '/mdcat/catalog.sqlite'); P = json.load(open(S + '/r4/round4_all.json'))
MIN_SCORE, PER_EP, R = 4.5, 3, 240
jobs = []
for i, p in enumerate(P):
    hs = [h for h in p['hotspots'] if h['score'] >= MIN_SCORE][:PER_EP]
    for h in hs: jobs.append((i, h))
print(len(jobs), 'hotspots selected automatically', flush=True)
OUT = S + '/r4/r4_tx.json'; out = json.load(open(OUT)) if os.path.exists(OUT) else []
have = {(o['video'], o['t_video']) for o in out}
by_ep = {}
for i, h in jobs: by_ep.setdefault(i, []).append(h)
for i, hs in by_ep.items():
    p = P[i]
    if all((p['video'], h['start']) in have for h in hs): continue
    url = c.execute("SELECT media_url FROM items WHERE id=?", (p['item'],)).fetchone()[0]
    d = tempfile.mkdtemp(); src = os.path.join(d, 'a')
    try:
        open(src, 'wb').write(net.get(url, timeout=600))
        cache = []                                              # windows already transcribed for this episode
        for h in hs:
            if (p['video'], h['start']) in have: continue
            t0 = time.time(); ta, _ = SB.map_video_to_audio(h['start'], p['v_dur'], p['a_dur'])
            near = next((w for w in cache if w['a0'] <= ta - 60 and ta + 60 <= w['a0'] + 2 * R), None)
            if near: a0, segs = near['a0'], near['segs']
            else:
                a0 = max(0, ta - R)
                raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a0), '-i', src, '-t', str(2 * R), '-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'],
                                     capture_output=True, check=True).stdout
                a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
                segs = [[s[0] + a0, s[1] + a0, None, s[3]] for s in TX.whisper(a)]; cache.append({'a0': a0, 'segs': segs})
            words = CC.quote_words(h['texts'], SB.STOP | {'theo', 'bobby', 'andrew', 'tony', 'graham', 'really', 'every', 'thinking', 'laugh', 'funny', 'there', 'think', 'would', 'never', 'always', 'killed', 'crying', 'moment'})
            hit, how = SB.map_video_to_audio(h['start'], p['v_dur'], p['a_dur'], segs, words, radius=R)
            out.append({'i': i, 'video': p['video'], 'item': p['item'], 'show': p['channel'], 'title': p['v_title'], 'country': p['country'],
                        't_video': h['start'], 'score': h['score'], 'texts': h['texts'], 'words': words, 't_audio_est': ta, 't_audio_hit': hit,
                        'how': how, 'a0': a0, 'segs': segs})
            json.dump(out, open(OUT, 'w'), ensure_ascii=False)
            print(p['channel'][:16], h['start'] // 60, ':', h['start'] % 60, '-> est', int(ta // 60), ':', int(ta % 60), '| hit', int(hit // 60), ':', int(hit % 60), how, words[:5], round(time.time() - t0), 's', flush=True)
    finally:
        if os.path.exists(src): os.remove(src)
        os.rmdir(d)
print('DONE', flush=True)
