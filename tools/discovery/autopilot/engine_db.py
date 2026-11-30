"""Mic Drop engine — single source of truth inside the mdcat catalog (SQLite). Ronda 7.
One row per CANDIDATE MOMENT with four independent states (never merged):
  editorial:   NOVO | EM ANÁLISE | APROVADO | RESERVA | REJEITADO
  acquisition: NÃO PROCURADO | VÍDEO IDENTIFICADO | AQUISIÇÃO PENDENTE | FICHEIRO OBTIDO | FALHOU | ALTERNATIVA NECESSÁRIA
  technical:   NÃO ANALISADO | APROVADO | APROVADO COM RESERVAS | REJEITADO
  rights:      AUTORIZADO | CAMPANHA — LICENÇA LIMITADA | DIREITOS POR VERIFICAR
plus production_state (NÃO PRODUZIDO | PRODUZIDO | QC FALHOU | ENTREGUE | PUBLICADO) and every acquisition attempt / job run.
Dedup: a moment key = source (video id or catalog item) + start rounded to 20 s; overlapping segments (>50 %) of the same
source are the same moment."""
import os, json, sqlite3, hashlib, datetime as dt
DB = os.environ.get('MDCAT_DB', '/tmp/claude-0/-home-user-beetingapp/70e893ff-3144-5897-a3c6-07e8b23226b1/scratchpad/mdcat/catalog.sqlite')
EDITORIAL = ('NOVO', 'EM ANÁLISE', 'APROVADO', 'RESERVA', 'REJEITADO')
ACQUISITION = ('NÃO PROCURADO', 'VÍDEO IDENTIFICADO', 'AQUISIÇÃO PENDENTE', 'FICHEIRO OBTIDO', 'FALHOU', 'ALTERNATIVA NECESSÁRIA')
TECHNICAL = ('NÃO ANALISADO', 'APROVADO', 'APROVADO COM RESERVAS', 'REJEITADO')
RIGHTS = ('AUTORIZADO', 'CAMPANHA — LICENÇA LIMITADA', 'DIREITOS POR VERIFICAR')
PRODUCTION = ('NÃO PRODUZIDO', 'PRODUZIDO', 'QC FALHOU', 'ENTREGUE', 'PUBLICADO')

SCHEMA = """
CREATE TABLE IF NOT EXISTS candidates (
  id TEXT PRIMARY KEY, source_kind TEXT, source_ref TEXT, video_id TEXT, item_id INTEGER, channel TEXT, programme TEXT,
  episode TEXT, person TEXT, country TEXT, source_category TEXT, pillar TEXT, series TEXT, title TEXT, url TEXT, published TEXT,
  orig_duration REAL, seg_start REAL, seg_end REAL, short_start REAL, short_end REAL, split_at REAL, transcript TEXT,
  signals TEXT, hook TEXT, payoff TEXT, score_27 REAL, score_detail TEXT, needs_av INTEGER DEFAULT 0, visual_dependent INTEGER DEFAULT 0,
  editorial_state TEXT DEFAULT 'NOVO', acquisition_state TEXT DEFAULT 'NÃO PROCURADO', technical_state TEXT DEFAULT 'NÃO ANALISADO',
  rights_state TEXT DEFAULT 'DIREITOS POR VERIFICAR', production_state TEXT DEFAULT 'NÃO PRODUZIDO',
  local_file TEXT, src_width INTEGER, src_height INTEGER, src_quality TEXT, used_before TEXT, published_post TEXT,
  notes TEXT, created TEXT, updated TEXT);
CREATE INDEX IF NOT EXISTS cand_src ON candidates(source_ref);
CREATE TABLE IF NOT EXISTS acq_log (
  ts TEXT, cand_id TEXT, source TEXT, url TEXT, route TEXT, result TEXT, width INTEGER, height INTEGER, duration REAL,
  size_mb REAL, fmt TEXT, audio TEXT, quality TEXT, match TEXT, local_file TEXT, error TEXT, next_action TEXT);
CREATE TABLE IF NOT EXISTS ops_jobs (
  job TEXT, item TEXT, stage TEXT, status TEXT, attempts INTEGER DEFAULT 0, last_error TEXT, updated TEXT, PRIMARY KEY (job, item, stage));
"""

def now(): return dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')

def conn(path=None):
    c = sqlite3.connect(path or DB, timeout=60); c.row_factory = sqlite3.Row; c.executescript(SCHEMA); return c

def moment_id(source_ref, start):
    return 'm_' + hashlib.sha1(f'{source_ref}|{int(round(float(start) / 20.0))}'.encode()).hexdigest()[:12]

def overlap(a0, a1, b0, b1):
    inter = max(0.0, min(a1, b1) - max(a0, b0)); return inter / max(1e-6, min(a1 - a0, b1 - b0))

def find_duplicate(c, source_ref, start, end):
    for r in c.execute("SELECT id, seg_start, seg_end FROM candidates WHERE source_ref=?", (source_ref,)):
        if r['seg_start'] is not None and overlap(start, end, r['seg_start'], r['seg_end']) > 0.5: return r['id']
    return None

def upsert(c, rec):
    """Insert a candidate or merge into the existing equivalent moment (never duplicates). Returns (id, created?)."""
    dup = find_duplicate(c, rec['source_ref'], rec['seg_start'], rec['seg_end'])
    cid = dup or rec.get('id') or moment_id(rec['source_ref'], rec['seg_start'])
    cols = [k for k in rec if k != 'id']
    for k in ('signals', 'score_detail'):
        if isinstance(rec.get(k), (dict, list)): rec[k] = json.dumps(rec[k], ensure_ascii=False)
    if dup or c.execute("SELECT 1 FROM candidates WHERE id=?", (cid,)).fetchone():
        keep = ('editorial_state', 'acquisition_state', 'technical_state', 'rights_state', 'production_state', 'local_file', 'published_post')
        sets = [k for k in cols if k not in keep or rec.get(k) is not None]
        c.execute(f"UPDATE candidates SET {', '.join(k + '=?' for k in sets)}, updated=? WHERE id=?", [rec[k] for k in sets] + [now(), cid])
        c.commit(); return cid, False
    c.execute(f"INSERT INTO candidates (id, {', '.join(cols)}, created, updated) VALUES (?, {', '.join('?' * len(cols))}, ?, ?)",
              [cid] + [rec[k] for k in cols] + [now(), now()])
    c.commit(); return cid, True

def set_state(c, cid, **states):
    allowed = {'editorial_state': EDITORIAL, 'acquisition_state': ACQUISITION, 'technical_state': TECHNICAL,
               'rights_state': RIGHTS, 'production_state': PRODUCTION}
    for k, v in states.items():
        if k in allowed and v not in allowed[k]: raise ValueError(f'{k}: estado inválido {v!r}')
    c.execute(f"UPDATE candidates SET {', '.join(k + '=?' for k in states)}, updated=? WHERE id=?", list(states.values()) + [now(), cid]); c.commit()

def log_acq(c, **kw):
    cols = ('cand_id', 'source', 'url', 'route', 'result', 'width', 'height', 'duration', 'size_mb', 'fmt', 'audio', 'quality', 'match', 'local_file', 'error', 'next_action')
    c.execute(f"INSERT INTO acq_log (ts, {', '.join(cols)}) VALUES (?, {', '.join('?' * len(cols))})", [now()] + [kw.get(k) for k in cols]); c.commit()

def ready_for_production(row):
    """A candidate is READY only with editorial approval + obtained file + technical approval. A URL is never enough."""
    return (row['editorial_state'] == 'APROVADO' and row['acquisition_state'] == 'FICHEIRO OBTIDO'
            and row['technical_state'] in ('APROVADO', 'APROVADO COM RESERVAS') and bool(row['local_file']) and os.path.exists(row['local_file']))
