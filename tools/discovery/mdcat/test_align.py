#!/usr/bin/env python3
"""Alignment test with REAL transcript data (Whisper, Jimmy Carr ep. 8853) and a SIMULATED video version:
-30 s intro, a 60 s ad that exists only in the audio at 10:00, and 15% of words swapped (ASR noise). Run: DB as argument."""
import json, random, sqlite3, sys
from . import align
c = sqlite3.connect(sys.argv[1]); segs = json.loads(c.execute("SELECT segments FROM transcripts WHERE item_id=8853").fetchone()[0])
random.seed(1); v = []
for a, b, sp, t in segs:
    if 600 <= a < 660: continue                      # ad only in the audio
    shift = -30 - (60 if a >= 660 else 0)
    words = [w if random.random() > 0.15 else 'xx' for w in t.split()]
    if a + shift >= 0: v.append([a + shift, b + shift, sp, ' '.join(words)])
pairs = align.anchors(segs, v); om = align.offset_map(pairs)
tests = [(120, 90), (500, 470), (700, 610), (1000, 910)]
err = [abs(align.map_time(om, ta) - tv) for ta, tv in tests]
print('anchors', len(pairs), '| errors (s):', [round(e, 2) for e in err], '| jumps:', [(round(t), round(d)) for t, d in align.jumps(om)][:3])
assert max(err) < 3, err
print('OK — alignment recovers the times to < 3 s with an inserted ad and 15% ASR noise')
