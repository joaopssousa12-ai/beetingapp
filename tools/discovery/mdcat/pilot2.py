#!/usr/bin/env python3
"""Pilot 2 (29/11): A) ~30 short segments published by the producers  B) ~10 full episodes chosen by PRIOR SIGNALS
(chapters in the RSS description, title/guest), transcribed ONLY around the promising chapters (not arbitrary windows).
No API key: YouTube comments with timestamps are not available (recorded as a blocked signal).
Usage: python3 -E -s -m tools.discovery.mdcat.pilot2 DB select | transcribe | moments | report"""
import json, random, re, sys, time
from . import db, transcripts as TX, moments as MO
from .adapters import youtube as YT
from .pilot import title_score, GOOD, BAD

# (show LIKE, n, pillar for balancing the SAMPLE, max_dur_s) — the final pillar comes from the MOMENT
SEGMENTS = [
  ('JUST FOR LAUGHS - ALL STAND UP%', 3, '1', 900), ('Jimmy Carr: Crowd Work', 2, '1', 900), ('Standup Comedy%Your Host%', 1, '1', 900),
  ('The Downside with Gianmarco Soresi', 1, '1', 900), ('Champagne Comedy Podcast', 1, '1', 900),
  ('Will and Woody', 2, '2', 600), ('Fitzy, Wippa%', 2, '2', 600), ('Three Bean Salad', 1, '2', 900), ("Stavvy's World", 1, '2', 900),
  ('Help I Sexted My Boss', 1, '2', 900), ('My Therapist Ghosted Me', 1, '2', 900),
  ('The Kyle & Jackie O Show', 2, '3', 600), ('Office Ladies', 1, '3', 900), ('Q with Tom Power', 1, '3', 900),
  ("Wait Wait... Don't Tell Me!", 1, '3', 900), ('Kermode & Mayo%', 1, '3', 900), ("The Ray D'Arcy Show", 1, '3', 900),
  ('The Moth', 2, '4', 900), ('RISK!', 1, '4', 900), ('Snap Judgment', 1, '4', 900), ('The Diary Of A CEO%', 2, '4', 900),
  ('How To Fail With Elizabeth Day', 1, '4', 900),
]
EPISODES = [('Bad Friends', 1, '2'), ('Wolf & Owl%', 1, '2'), ('2 Bears, 1 Cave%', 1, '2'), ('The Romesh Ranganathan Show', 1, '2'),
            ('Dish', 1, '3'), ('Fin vs History', 1, '3'), ('Hello Sport', 1, '3'),
            ('The Diary Of A CEO%', 1, '4'), ('How To Fail With Elizabeth Day', 1, '4'), ('The Imperfects', 1, '4')]
CH = re.compile(r'(?:^|\s|\()(\d{1,2}:\d{2}(?::\d{2})?)\)?\s*[-–—:|]?\s*([^\n\r]{3,90}?)(?=\s*\(?\d{1,2}:\d{2}|\n|$)')

def rss_chapters(desc):
    d = re.sub(r'<br\s*/?>|</p>|</li>', '\n', desc or ''); d = re.sub(r'<[^>]+>', ' ', d)
    out = [(YT._hms(m.group(1)), m.group(2).strip()) for m in CH.finditer(d)]
    out = [x for x in out if x[0] is not None]
    return sorted(set(out)) if len(out) >= 3 else []

def chap_score(t):
    return len(GOOD.findall(t)) * 2 + (1 if re.search(r'\b(story|stories|told|when|why|how|first|worst|best|met|never)\b', t, re.I) else 0) \
        - (4 if re.search(r'\b(intro|ad|sponsor|outro|ads|break|housekeeping|patreon)\b', t, re.I) else 0)

def select(c, seed=2):
    random.seed(seed)
    c.execute("CREATE TABLE IF NOT EXISTS pilot2(item_id INTEGER PRIMARY KEY, strategy TEXT, show TEXT, sample_pillar TEXT, signal TEXT, windows TEXT)")
    c.execute("DELETE FROM pilot2"); used = {r[0] for r in c.execute("SELECT item_id FROM pilot")}; out = []
    for like, n, pil, mx in SEGMENTS:
        eps = c.execute("""SELECT e.id, e.title, s.title, e.duration_s FROM items e JOIN items s ON s.id=e.show_id WHERE s.kind='podcast'
              AND s.title LIKE ? AND e.kind='episode' AND e.media_url IS NOT NULL AND e.duration_s BETWEEN 60 AND ?
              AND (e.language IS NULL OR e.language LIKE 'en%')""", (like, mx)).fetchall()
        eps = [e for e in eps if e[0] not in used and not BAD.search(e[1] or '')]
        pool = sorted(eps, key=lambda r: -title_score(r[1]))[:25]
        for r in random.sample(pool, min(n, len(pool))):
            out.append((r[0], 'A', r[2], pil, f'segmento {r[3]}s; título={title_score(r[1])}', json.dumps([[0, r[3]]])))
    for like, n, pil in EPISODES:
        eps = c.execute("""SELECT e.id, e.title, s.title, e.duration_s, e.description FROM items e JOIN items s ON s.id=e.show_id
              WHERE s.kind='podcast' AND s.title LIKE ? AND e.kind='episode' AND e.media_url IS NOT NULL AND e.duration_s > 1500""", (like,)).fetchall()
        best = []
        for e in eps:
            if e[0] in used: continue
            ch = rss_chapters(e[4])
            if not ch: continue
            sc = sorted(((chap_score(t), s, t) for s, t in ch), reverse=True)[:2]
            if sc and sc[0][0] > 0: best.append((sc[0][0] + title_score(e[1]), e, sc, ch))
        best.sort(key=lambda x: -x[0])
        for tot, e, sc, ch in best[:max(1, n)][:n]:
            starts = [s for s, _ in ch]
            wins = []
            for k, (scv, s, t) in enumerate(sc):   # window = the chapter (until the next one), max. 10 min; 2nd only if promising
                if k == 1 and scv < 2: continue
                nxt = min([x for x in starts if x > s] or [s + 600]); wins.append([s, min(nxt, s + 600)])
            out.append((e[0], 'B', e[2], pil, 'capítulos: ' + ' | '.join(f'{int(s//60)}:{int(s%60):02d} {t[:40]}' for _, s, t in sc), json.dumps(wins)))
    c.executemany("INSERT INTO pilot2 VALUES(?,?,?,?,?,?)", out); c.commit(); return out

def transcribe(c):
    rows = c.execute("SELECT p.item_id, p.strategy, p.windows, i.transcript_url FROM pilot2 p JOIN items i ON i.id=p.item_id").fetchall()
    for iid, strat, wins, turl in rows:
        if c.execute("SELECT 1 FROM transcripts WHERE item_id=?", (iid,)).fetchone(): continue
        t0 = time.time()
        try:
            if turl:   # 1) publisher transcript (whole episode)
                r = c.execute("SELECT transcript_url, metrics, language FROM items WHERE id=?", (iid,)).fetchone()
                fmt, segs = TX.parse(__import__('tools.discovery.mdcat.net', fromlist=['get']).get(r[0], tries=2),
                                     (json.loads(r[1] or '{}') or {}).get('transcript_type'))
                TX.store(c, iid, 'publisher', fmt, segs, r[2]); m = MO.analyse(c, iid)
                info = {'origin': 'publisher'}
            else:      # 2) Whisper only on the chosen windows (segment = whole)
                allsegs = []; aud_total = 0.0; curve = []
                for a, b in json.loads(wins):
                    r, audio = TX.whisper_item(c, iid, max_min=(b - a) / 60, start_min=a / 60)
                    segs = json.loads(c.execute("SELECT segments FROM transcripts WHERE item_id=?", (iid,)).fetchone()[0])
                    allsegs += segs; aud_total += r['audio_min']
                    curve += [[x[0] + a] + x[1:] for x in MO.audio_curve(audio)]      # all windows on the same timeline
                TX.store(c, iid, 'whisper', 'segments', allsegs, 'en')
                c.execute("INSERT OR REPLACE INTO audio_curves VALUES(?,?,?,?,?)", (iid, 10.0, 5.0, json.dumps(curve), db.now())); c.commit()
                m = MO.analyse(c, iid, None, segs=allsegs)                             # uses the stored curve
                info = {'origin': 'whisper', 'audio_min': round(aud_total, 1)}
            db.log_run(c, 'pilot2_tx', str(iid), 1, 1, time.time() - t0, True, json.dumps({**info, 'moments': m.get('moments')}))
            print(iid, strat, info, m.get('moments'), round(time.time() - t0), flush=True)
        except Exception as e:
            db.log_run(c, 'pilot2_tx', str(iid), 1, 0, time.time() - t0, False, str(e)[:200]); print('fail', iid, e, flush=True)

if __name__ == '__main__':
    c = db.connect(sys.argv[1]); cmd = sys.argv[2]
    if cmd == 'select':
        for x in select(c): print(x[:5])
    elif cmd == 'transcribe': transcribe(c)
