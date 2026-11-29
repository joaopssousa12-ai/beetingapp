#!/usr/bin/env python3
"""Phase 2 pilot (29/11): selection of ~40 episodes + transcription queue (publisher -> Whisper) + moments.
Show (genre) does NOT define the pillar; the selection only varies the sources. Choice inside each show by
title potential (stories, guests, reactions), random among the best of ALL years (no recency bias).
Usage: python3 -E -s -m tools.discovery.mdcat.pilot DB select | publisher | whisper [--start-min 3 --max-min 20] | moments | report"""
import json, random, re, sys, time
from . import db, transcripts as TX, moments as MO

GOOD = re.compile(r"\b(story|stories|worst|craziest|crazy|insane|wild|never told|confess\w*|secret|prank\w*|roast\w*|heckl\w*|"
                  r"crowd|met|famous|almost died|arrested|police|funniest|embarrass\w*|awkward|disaster|fired|weird|ghost|"
                  r"unbelievable|truth|regret|banned|kicked out|caught|nightmare|first time|lost|fight|bet|dare|wrong)\b", re.I)
BAD = re.compile(r"\b(trailer|announcement|introducing|preview|ad[- ]free|bonus|best of|compilation|rerun|q&a|live stream|"
                 r"update|teaser|coming soon|patreon|promo)\b", re.I)
GUEST = re.compile(r"(?:^|[|:–-]\s*|with |w/ )([A-Z][a-z'.-]+ [A-Z][a-z'.-]+)")

# (show title LIKE, n, route) — route P = publisher transcript, W = Whisper. Order = sample variety (5 countries, 4 pillars, genres).
PLAN = [
  ('Comedy Central Stand-Up', 2, 'P'), ('Stand-Up Comedy Broadcasts', 2, 'P'), ('JUST FOR LAUGHS - ALL STAND UP%', 2, 'P'),
  ('Fitzy, Wippa%', 2, 'P'), ('Will and Woody', 2, 'P'), ('Hamish & Andy', 1, 'P'), ('The Nikki Glaser Podcast', 2, 'P'),
  ('Dear Chelsea', 1, 'P'), ("Paul Chowdhry%", 1, 'P'), ('Mamamia Out Loud', 1, 'P'), ('The Overlap', 2, 'P'),
  ('The Imperfects', 1, 'P'), ('The Diary Of A CEO%', 2, 'P'), ('Behind the Bastards', 1, 'P'), ('Stuff You Should Know', 1, 'P'),
  ('Unexplained', 1, 'P'), ('Uncommon Knowledge', 1, 'P'), ('Who Let Me Do This%', 1, 'P'),
  ('KILL TONY', 1, 'W'), ('Laugh Out Loud', 1, 'W'), ('Friday Night Comedy%', 1, 'W'), ("The 2 Johnnies%", 1, 'W'),
  ('Conan O%', 1, 'W'), ('This Past Weekend%', 1, 'W'), ('New Heights%', 1, 'W'), ('The Rest Is Football', 1, 'W'),
  ('Spittin Chiclets', 1, 'W'), ('Table Manners%', 1, 'W'), ('Desert Island Discs', 1, 'W'), ('The Joe Rogan Experience', 1, 'W'),
]
DONE_W = [8853, 12539, 29761, 11739]   # already transcribed (Jimmy Carr, Parenting Hell, Snap Judgment, Louis Theroux)

def title_score(t):
    t = t or ''
    return len(GOOD.findall(t)) * 2 + (1.5 if GUEST.search(t) else 0) - (5 if BAD.search(t) else 0)

def select(c, seed=29):
    random.seed(seed); chosen = []
    c.execute("CREATE TABLE IF NOT EXISTS pilot(item_id INTEGER PRIMARY KEY, route TEXT, show TEXT, title_score REAL, selected_at TEXT)")
    c.execute("DELETE FROM pilot")
    for like, n, route in PLAN:
        q = """SELECT e.id, e.title, s.title FROM items e JOIN items s ON s.id=e.show_id WHERE s.kind='podcast' AND s.title LIKE ?
               AND e.kind='episode' AND e.media_url IS NOT NULL""" + (" AND e.transcript_url IS NOT NULL" if route == 'P' else "") + \
            " AND (e.language IS NULL OR e.language LIKE 'en%')"
        eps = c.execute(q, (like,)).fetchall()
        scored = sorted(eps, key=lambda r: -title_score(r[1]))
        pool = [r for r in scored if title_score(r[1]) > 0][:30] or scored[:30]
        for r in random.sample(pool, min(n, len(pool))):
            chosen.append((r[0], route, r[2], title_score(r[1])))
    for i in DONE_W:
        s = c.execute("SELECT s.title, e.title FROM items e JOIN items s ON s.id=e.show_id WHERE e.id=?", (i,)).fetchone()
        chosen.append((i, 'W(feito)', s[0], title_score(s[1])))
    c.executemany("INSERT OR REPLACE INTO pilot VALUES(?,?,?,?,?)", [(*x, db.now()) for x in chosen]); c.commit()
    return chosen

def run_publisher(c):
    ids = [r[0] for r in c.execute("SELECT p.item_id FROM pilot p LEFT JOIN transcripts t ON t.item_id=p.item_id WHERE p.route='P' AND t.item_id IS NULL")]
    ok = 0; t0 = time.time()
    for i in ids:
        r = c.execute("SELECT transcript_url, metrics, language FROM items WHERE id=?", (i,)).fetchone()
        try:
            fmt, segs = TX.parse(__import__('tools.discovery.mdcat.net', fromlist=['get']).get(r[0], tries=2),
                                 (json.loads(r[1] or '{}') or {}).get('transcript_type'))
            TX.store(c, i, 'publisher', fmt, segs, r[2]); ok += 1
        except Exception as e: print('fail', i, e)
    return {'publisher_new': ok, 'of': len(ids), 'secs': round(time.time() - t0, 1)}

def run_whisper(c, start_min=3, max_min=20):
    ids = [r[0] for r in c.execute("SELECT p.item_id FROM pilot p LEFT JOIN transcripts t ON t.item_id=p.item_id WHERE p.route='W' AND t.item_id IS NULL")]
    for i in ids:
        t0 = time.time()
        try:
            r, audio = TX.whisper_item(c, i, max_min, start_min=start_min)
            m = MO.analyse(c, i, audio, offset_s=start_min * 60)
            db.log_run(c, 'pilot_whisper', str(i), 1, 1, time.time() - t0, True, json.dumps({**r, 'moments': m['moments'], 'ast_s': m['audio_analysis_s']}))
            print(json.dumps({**r, **m}), flush=True)
        except Exception as e:
            db.log_run(c, 'pilot_whisper', str(i), 1, 0, time.time() - t0, False, str(e)[:200]); print('fail', i, e, flush=True)

def run_moments(c):
    ids = [r[0] for r in c.execute("SELECT item_id FROM pilot")]
    return [MO.analyse(c, i) for i in ids if c.execute("SELECT 1 FROM transcripts WHERE item_id=?", (i,)).fetchone()]

if __name__ == '__main__':
    c = db.connect(sys.argv[1]); cmd = sys.argv[2]; a = sys.argv
    if cmd == 'select':
        for x in select(c): print(x)
    elif cmd == 'publisher': print(run_publisher(c))
    elif cmd == 'whisper': run_whisper(c, float(a[a.index('--start-min') + 1]) if '--start-min' in a else 3,
                                       int(a[a.index('--max-min') + 1]) if '--max-min' in a else 20)
    elif cmd == 'moments': print(json.dumps(run_moments(c))[:3000])
