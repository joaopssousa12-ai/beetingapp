# Whole RSS episode -> Whisper turbo + AST laughter/applause curve (for talk shows with a studio audience).
# Usage: rss_full_av.py ITEM [ITEM...]. Audio downloaded to a temp dir and deleted.
import sys, json, os, tempfile, subprocess, sqlite3, numpy as np
sys.path.insert(0, '/home/user/beetingapp')
from tools.discovery.mdcat import transcripts as TX, moments as MO, net
S = '/tmp/claude-0/-home-user-beetingapp/70e893ff-3144-5897-a3c6-07e8b23226b1/scratchpad'
c = sqlite3.connect(S + '/mdcat/catalog.sqlite')
import time
for item in map(int, sys.argv[1:]):
    T0 = time.time()
    out = f'{S}/r4/full_{item}.json'
    if os.path.exists(out): continue
    url, title = c.execute("SELECT media_url, title FROM items WHERE id=?", (item,)).fetchone()
    d = tempfile.mkdtemp(); src = os.path.join(d, 'a')
    try:
        open(src, 'wb').write(net.get(url, timeout=600))
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True, check=True).stdout
    finally:
        if os.path.exists(src): os.remove(src)
        os.rmdir(d)
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    if os.environ.get('WHISPER_MODEL'):
        global _WM
        from faster_whisper import WhisperModel
        if '_WM' not in globals(): _WM = WhisperModel(os.environ['WHISPER_MODEL'], device='cpu', compute_type='int8', cpu_threads=4)
        sg, _ = _WM.transcribe(a, language='en', beam_size=1, vad_filter=True, condition_on_previous_text=False)
        segs = [[round(x.start, 2), round(x.end, 2), None, x.text.strip()] for x in sg]
    else: segs = TX.whisper(a)
    curve = MO.audio_curve(a, hop=float(os.environ.get('AST_HOP', '5')))
    json.dump({'item': item, 'title': title, 'dur': len(a) / 16000, 'segs': segs, 'curve': curve}, open(out, 'w'), ensure_ascii=False)
    print("done", item, title[:60], len(segs), round(len(a)/16000/60,1), "min audio", round((time.time()-T0)/60,1), "min CPU", flush=True)
print('DONE')
