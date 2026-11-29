"""Transcripts. Priority: 1) publisher transcript (podcast:transcript) 2) local Whisper on the RSS audio.
Stores the text, segments [start, end, speaker, text] and whether times/speakers exist.
Downloaded audio is temporary (deleted after use) so disk space is not filled."""
import json, os, re, subprocess, tempfile, time, wave
import numpy as np
from . import db, net

def _t(s):
    s = s.replace(',', '.'); p = s.split(':')
    return float(p[-1]) + 60 * int(p[-2]) + (3600 * int(p[-3]) if len(p) > 2 else 0)

def parse(raw, ctype):
    txt = raw.decode('utf8', 'ignore'); segs = []
    if 'json' in (ctype or '') or txt.lstrip().startswith('{'):
        try:
            d = json.loads(txt)
            for s in d.get('segments', []):
                segs.append([float(s.get('startTime', 0)), float(s.get('endTime', 0)), s.get('speaker'), s.get('body', '').strip()])
            return 'json', segs
        except Exception: pass
    if '-->' in txt:
        for blk in re.split(r'\n\s*\n', txt.replace('\r', '')):
            m = re.search(r'((?:\d+:)?\d+:\d+[.,]\d+)\s*-->\s*((?:\d+:)?\d+:\d+[.,]\d+)[^\n]*\n(.*)', blk, re.S)
            if not m: continue
            body = re.sub(r'<[^>]+>', '', m.group(3)).strip(); spk = None
            v = re.search(r'<v ([^>]+)>', m.group(3)); sp = re.match(r'^([A-Z][\w .]{0,24}):\s+', body)
            if v: spk = v.group(1)
            elif sp: spk, body = sp.group(1), body[sp.end():]
            segs.append([_t(m.group(1)), _t(m.group(2)), spk, ' '.join(body.split())])
        return ('vtt' if txt.startswith('WEBVTT') else 'srt'), segs
    plain = re.sub(r'<[^>]+>', ' ', txt)
    return 'text', [[None, None, None, ' '.join(plain.split())]]

def store(c, item_id, origin, fmt, segs, lang):
    text = ' '.join(s[3] for s in segs if s[3])
    has_t = int(any(s[0] is not None for s in segs)); has_s = int(any(s[2] for s in segs))
    cov = max((s[1] or 0) for s in segs) if has_t else None
    c.execute("DELETE FROM transcripts WHERE item_id=?", (item_id,))
    c.execute("INSERT INTO transcripts VALUES(?,?,?,?,?,?,?,?,?,?)",
              (item_id, origin, fmt, lang, has_s, has_t, text, json.dumps(segs), cov, db.now()))
    c.commit(); return len(text)

def fetch_publisher(c, limit=None):
    # round-robin across shows (newest first in each) so one big show does not take the whole quota
    rows = c.execute("""SELECT id, transcript_url, metrics, language FROM (
                          SELECT i.id, i.transcript_url, i.metrics, i.language,
                                 row_number() OVER (PARTITION BY i.show_id ORDER BY i.published DESC) AS rn
                          FROM items i LEFT JOIN transcripts t ON t.item_id=i.id
                          WHERE i.transcript_url IS NOT NULL AND t.item_id IS NULL) ORDER BY rn LIMIT ?""", (limit or -1,)).fetchall()
    ok = fail = 0; t0 = time.time()
    for r in rows:
        try:
            ctype = (json.loads(r['metrics'] or '{}') or {}).get('transcript_type')
            fmt, segs = parse(net.get(r['transcript_url'], tries=2), ctype)
            if segs and any(s[3] for s in segs): store(c, r['id'], 'publisher', fmt, segs, r['language']); ok += 1
            else: fail += 1
        except Exception: fail += 1
    db.log_run(c, 'publisher_transcripts', f'{len(rows)} urls', len(rows), ok, time.time() - t0, fail == 0, f'{fail} failed' if fail else None)
    return {'tried': len(rows), 'ok': ok, 'failed': fail, 'secs': round(time.time() - t0, 1)}

def load_audio(url, max_min=None, start_min=0):
    """Downloads the RSS enclosure (official public distribution) to a temp folder, decodes to 16 kHz mono, deletes."""
    d = tempfile.mkdtemp(); src = os.path.join(d, 'a'); wav = os.path.join(d, 'a.wav')
    try:
        open(src, 'wb').write(net.get(url, timeout=300))
        cmd = ['ffmpeg', '-v', 'error', '-y'] + (['-ss', str(start_min * 60)] if start_min else []) + ['-i', src, '-vn', '-ac', '1', '-ar', '16000'] + (['-t', str(max_min * 60)] if max_min else []) + [wav]
        subprocess.run(cmd, check=True)
        a = np.frombuffer(wave.open(wav).readframes(10 ** 10), np.int16).astype(np.float32) / 32768
        return a, os.path.getsize(src)
    finally:
        for f in (src, wav):
            if os.path.exists(f): os.remove(f)
        os.rmdir(d)

_W = None
def whisper(audio, lang='en'):
    global _W
    from faster_whisper import WhisperModel
    if _W is None: _W = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=4)
    segs, _ = _W.transcribe(audio, language=lang, word_timestamps=False, beam_size=1, vad_filter=True, condition_on_previous_text=False)
    return [[round(s.start, 2), round(s.end, 2), None, s.text.strip()] for s in segs]

def whisper_item(c, item_id, max_min=None, audio=None, start_min=0):
    r = c.execute("SELECT media_url, language FROM items WHERE id=?", (item_id,)).fetchone()
    t0 = time.time(); size = None
    if audio is None: audio, size = load_audio(r['media_url'], max_min, start_min)
    t_dl = time.time() - t0; t1 = time.time()
    lang = (r['language'] or 'en')[:2] if (r['language'] or 'en')[:2] in ('en',) else 'en'
    segs = whisper(audio, lang)
    if start_min: segs = [[a + start_min * 60, b + start_min * 60, sp, t] for a, b, sp, t in segs]   # times relative to the full episode
    n = store(c, item_id, 'whisper', 'segments', segs, lang)
    return {'item': item_id, 'audio_min': round(len(audio) / 16000 / 60, 1), 'download_decode_s': round(t_dl, 1),
            'asr_s': round(time.time() - t1, 1), 'chars': n, 'bytes': size}, audio
