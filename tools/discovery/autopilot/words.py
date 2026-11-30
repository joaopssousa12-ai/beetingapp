"""Word-level transcript for production subtitles (large-v3-turbo, word timestamps). Writes <file>.words.json as
[[start, end, word], ...] — the format render_comedy.py / render_letterbox.py / ph.py already use.
Usage: words.py FILE [FILE...]  (optional env CLIP=start,end to transcribe only a window; times stay absolute)."""
import sys, os, json, subprocess, numpy as np
from faster_whisper import WhisperModel
M = WhisperModel(os.environ.get('WHISPER_MODEL', 'large-v3-turbo'), device='cpu', compute_type='int8', cpu_threads=4)
for f in sys.argv[1:]:
    a0, a1 = (map(float, os.environ['CLIP'].split(',')) if os.environ.get('CLIP') else (0.0, None))
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(a0), '-i', f] + (['-t', str(a1 - a0)] if a1 else []) + ['-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', '-']
    a = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
    segs, _ = M.transcribe(a, language='en', word_timestamps=True, beam_size=5, vad_filter=False, condition_on_previous_text=False)
    words = [[round(w.start + a0, 2), round(w.end + a0, 2), w.word.strip()] for s in segs for w in (s.words or [])]
    out = f.rsplit('.', 1)[0] + ('.%d-%d' % (a0, a1) if a1 else '') + '.words.json'
    json.dump(words, open(out, 'w')); print('ok', out, len(words), flush=True)
