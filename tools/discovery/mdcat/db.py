"""Mic Drop central catalogue: SQLite schema and helpers (cross-source, cross-run dedup).

Separates 4 capabilities on every item:
  1) URL/metadata (items)  2) transcript (transcripts)  3) audio file (media_url + media_type audio/*)
  4) video file (video_links.file_status) — a video URL is NOT an accessible file.
Editorial status and rights status are independent columns. Neither is set automatically.
"""
import hashlib, json, re, sqlite3, time, unicodedata

SCHEMA = """
PRAGMA journal_mode=WAL;
CREATE TABLE IF NOT EXISTS items(
  id INTEGER PRIMARY KEY,
  kind TEXT NOT NULL,                 -- podcast | episode | video | channel
  canonical_key TEXT UNIQUE NOT NULL, -- cross-source dedup key
  title TEXT, creator TEXT, show_id INTEGER, country TEXT, pillar TEXT, content_type TEXT,
  published TEXT, duration_s INTEGER, page_url TEXT,
  media_url TEXT, media_type TEXT,    -- direct file (audio/video) when the source provides it
  transcript_url TEXT, language TEXT, description TEXT, metrics TEXT, licence TEXT,
  editorial_status TEXT DEFAULT 'POR AVALIAR',
  rights_status TEXT DEFAULT 'DIREITOS POR VERIFICAR',
  used_in TEXT, first_seen TEXT, last_checked TEXT);
CREATE INDEX IF NOT EXISTS ix_items_show ON items(show_id);
CREATE INDEX IF NOT EXISTS ix_items_kind ON items(kind);
CREATE TABLE IF NOT EXISTS aliases(          -- every (source, source_id) seen -> one item
  source TEXT, source_id TEXT, item_id INTEGER, PRIMARY KEY(source, source_id));
CREATE TABLE IF NOT EXISTS feeds(            -- podcasts with known RSS
  show_id INTEGER PRIMARY KEY, feed_url TEXT UNIQUE, last_fetch TEXT, n_items INTEGER, ok INTEGER, error TEXT);
CREATE TABLE IF NOT EXISTS seeds(
  name TEXT PRIMARY KEY, country TEXT, pillar TEXT, content_type TEXT, platform TEXT, query TEXT,
  status TEXT, item_id INTEGER, note TEXT, resolved_at TEXT);
CREATE TABLE IF NOT EXISTS transcripts(
  item_id INTEGER PRIMARY KEY, origin TEXT,    -- publisher | whisper
  format TEXT, language TEXT, has_speakers INTEGER, has_times INTEGER, text TEXT,
  segments TEXT,                               -- JSON [[start,end,speaker,text],...]
  coverage_s REAL, fetched_at TEXT);
CREATE TABLE IF NOT EXISTS moments(
  id INTEGER PRIMARY KEY, item_id INTEGER, start REAL, end REAL,
  kind TEXT,                                   -- laughter | applause | emotional | story
  score REAL, evidence TEXT, excerpt TEXT, method TEXT, created TEXT,
  editorial_status TEXT DEFAULT 'POR AVALIAR (Claude)');
CREATE TABLE IF NOT EXISTS video_links(
  item_id INTEGER, platform TEXT, video_id TEXT, url TEXT, channel TEXT, channel_official INTEGER,
  title TEXT, duration_s INTEGER, delta_s REAL, match_score REAL, method TEXT,
  availability TEXT,                           -- publico | indisponivel | desconhecido
  access_method TEXT,                          -- how a FILE could be obtained (never implied by URL)
  file_status TEXT DEFAULT 'sem ficheiro',     -- sem ficheiro | audio | video
  checked_at TEXT, PRIMARY KEY(item_id, platform, video_id));
CREATE TABLE IF NOT EXISTS audio_curves(      -- [t, laugh, applause, music, speech] per 10 s window (5 s hop)
  item_id INTEGER PRIMARY KEY, win REAL, hop REAL, curve TEXT, created TEXT);
CREATE TABLE IF NOT EXISTS evaluations(       -- Claude's editorial evaluation (separate from rights)
  id INTEGER PRIMARY KEY, item_id INTEGER, moment_id INTEGER, verdict TEXT, pillar TEXT, start REAL, end REAL,
  hook TEXT, payoff TEXT, rationale TEXT, retention TEXT, est_duration_s REAL, issues TEXT, scores TEXT, created TEXT);
CREATE TABLE IF NOT EXISTS acquisition(       -- discovery / video access / file / rights: 4 separate fields
  item_id INTEGER PRIMARY KEY, video_found INTEGER, video_official INTEGER, video_url TEXT,
  file_accessible INTEGER, file_route TEXT, licence TEXT, rights_status TEXT, next_action TEXT, reason TEXT, updated TEXT);
CREATE TABLE IF NOT EXISTS runs(
  ts TEXT, adapter TEXT, query TEXT, n_found INTEGER, n_new INTEGER, n_dup INTEGER, secs REAL, ok INTEGER, error TEXT);
CREATE VIRTUAL TABLE IF NOT EXISTS items_fts USING fts5(title, creator, description, content='items', content_rowid='id');
CREATE VIRTUAL TABLE IF NOT EXISTS tx_fts USING fts5(text, content='transcripts', content_rowid='item_id');
CREATE TRIGGER IF NOT EXISTS items_ai AFTER INSERT ON items BEGIN
  INSERT INTO items_fts(rowid, title, creator, description) VALUES (new.id, new.title, new.creator, new.description); END;
CREATE TRIGGER IF NOT EXISTS items_au AFTER UPDATE OF title, creator, description ON items BEGIN
  INSERT INTO items_fts(items_fts, rowid, title, creator, description) VALUES('delete', old.id, old.title, old.creator, old.description);
  INSERT INTO items_fts(rowid, title, creator, description) VALUES (new.id, new.title, new.creator, new.description); END;
CREATE TRIGGER IF NOT EXISTS tx_ai AFTER INSERT ON transcripts BEGIN
  INSERT INTO tx_fts(rowid, text) VALUES (new.item_id, new.text); END;
CREATE TRIGGER IF NOT EXISTS tx_ad AFTER DELETE ON transcripts BEGIN
  INSERT INTO tx_fts(tx_fts, rowid, text) VALUES('delete', old.item_id, old.text); END;
"""

def now(): return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())

def connect(path):
    c = sqlite3.connect(path); c.row_factory = sqlite3.Row; c.executescript(SCHEMA); return c

def norm(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'\b(ep(isode)?\.?\s*#?\d+|#\d+|the|a|an|podcast|official|full|video|audio)\b', ' ', s)
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()

def key(*parts): return hashlib.sha1('|'.join(norm(str(p)) for p in parts).encode()).hexdigest()[:20]

def upsert(c, rec, source, source_id, canonical_key):
    """Insert or merge one item. Returns (item_id, is_new).
    Dedup in 2 layers: (source, source_id) alias, then canonical_key (cross-source)."""
    a = c.execute("SELECT item_id FROM aliases WHERE source=? AND source_id=?", (source, source_id)).fetchone()
    row = c.execute("SELECT id FROM items WHERE id=?", (a[0],)).fetchone() if a else \
          c.execute("SELECT id FROM items WHERE canonical_key=?", (canonical_key,)).fetchone()
    vals = {k: (json.dumps(v) if isinstance(v, (dict, list)) else v) for k, v in rec.items() if v not in (None, '')}
    if row:
        iid = row[0]
        if vals:  # fill blanks only (never overwrite editorial/rights/used_in)
            sets = ', '.join(f"{k}=COALESCE({k}, ?)" for k in vals)
            c.execute(f"UPDATE items SET {sets}, last_checked=? WHERE id=?", [*vals.values(), now(), iid])
        new = False
    else:
        vals.update(canonical_key=canonical_key, first_seen=now(), last_checked=now())
        cur = c.execute(f"INSERT INTO items({','.join(vals)}) VALUES({','.join('?' * len(vals))})", list(vals.values()))
        iid, new = cur.lastrowid, True
    c.execute("INSERT OR IGNORE INTO aliases VALUES(?,?,?)", (source, str(source_id), iid))
    return iid, new

def log_run(c, adapter, query, found, new, secs, ok=True, error=None):
    c.execute("INSERT INTO runs VALUES(?,?,?,?,?,?,?,?,?)", (now(), adapter, query, found, new, found - new, round(secs, 2), int(ok), error))
    c.commit()
