# Find "Tonya For Hire" (item 30291, standalone 702 s) inside the hour episodes "Rivals" (29985) and "The Battle" (29845)
# by 6-word anchors between transcripts (RSS vs RSS). Chunks of 8 min, stops when anchors are found.
import sys, json, os, tempfile, subprocess, sqlite3, numpy as np
sys.path.insert(0, '/home/user/beetingapp')
from tools.discovery.mdcat import transcripts as TX, align as AL, net
S = '/tmp/claude-0/-home-user-beetingapp/70e893ff-3144-5897-a3c6-07e8b23226b1/scratchpad'
c = sqlite3.connect(S + '/mdcat/catalog.sqlite')
ref = json.loads(c.execute("SELECT segments FROM transcripts WHERE item_id=30291").fetchone()[0])
print('reference segs', len(ref), 'covering', ref[0][0], '->', ref[-1][1], flush=True)
out = {}
for item, vdur in ((29985, 3006), (29845, 3144)):
    url, adur = c.execute("SELECT media_url, duration_s FROM items WHERE id=?", (item,)).fetchone()
    d = tempfile.mkdtemp(); src = os.path.join(d, 'a'); segs = []; found = []
    try:
        open(src, 'wb').write(net.get(url, timeout=600))
        for a0 in list(range(1440, adur, 480)) + list(range(0, 1440, 480)):     # second half first (description lists it 2nd)
            raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a0), '-i', src, '-t', '480', '-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'],
                                 capture_output=True, check=True).stdout
            a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
            segs += [[s[0] + a0, s[1] + a0, None, s[3]] for s in TX.whisper(a)]
            found = AL.anchors(ref, segs)
            print(item, 'chunk', a0, 'anchors', len(found), flush=True)
            if len(found) >= 8: break
    finally:
        if os.path.exists(src): os.remove(src)
        os.rmdir(d)
    offs = sorted(b - a for a, b in found)
    off = offs[len(offs) // 2] if offs else None
    out[item] = {'anchors': found[:40], 'n_anchors': len(found), 'offset_ref_to_hour': off, 'audio_dur': adur, 'video_dur': vdur,
                 'segs': segs}
    if off is not None:
        print(item, 'story starts in hour-episode RSS at', round(off), 's; moment 5:00-9:07 ->', round(300 + off), '-', round(547 + off), flush=True)
json.dump(out, open(S + '/r4/snap_align.json', 'w'), ensure_ascii=False)
print('DONE')
