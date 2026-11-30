# Local file (imported video) -> Whisper turbo segments + AST laughter/applause curve. No network.
import sys, json, subprocess, numpy as np
sys.path.insert(0, '/home/user/beetingapp')
from tools.discovery.mdcat import transcripts as TX, moments as MO
for f in sys.argv[1:]:
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    segs = TX.whisper(a); curve = MO.audio_curve(a)
    json.dump({'file': f, 'dur': len(a) / 16000, 'segs': segs, 'curve': curve}, open(f.rsplit('.', 1)[0] + '.av.json', 'w'))
    print('done', f, len(segs), 'segs', flush=True)
