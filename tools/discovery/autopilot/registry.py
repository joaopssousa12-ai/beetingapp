"""Production registry + metrics learning (Ronda 6). Tables live in the mdcat catalog (SQLite):
  production   — one row per produced MP4: source, segment, pillar, series, country, duration, format (completo/curto/partN),
                 hook, file/quality/rights/state kept as SEPARATE columns (editorial approval != file != rights).
  post_metrics — one row per published post snapshot (filled manually or from Metricool when it reports data again).
report() relates metrics to pillar/series/source/country/duration bucket/format and refuses conclusions below MIN_N posts.
Usage: registry.py add SPEC_RESULT.json [...] | registry.py report"""
import sys, json, sqlite3, os, datetime as dt
DB = os.environ.get('MDCAT_DB', '/tmp/claude-0/-home-user-beetingapp/70e893ff-3144-5897-a3c6-07e8b23226b1/scratchpad/mdcat/catalog.sqlite')
MIN_N = 5
SCHEMA = """
CREATE TABLE IF NOT EXISTS production (id TEXT PRIMARY KEY, created TEXT, programme TEXT, person TEXT, country TEXT, pillar TEXT,
  series TEXT, source_video TEXT, source_quality TEXT, seg_start REAL, seg_end REAL, duration_s REAL, format TEXT, hook TEXT, chip TEXT,
  editorial_score INTEGER, editorial_state TEXT, file_state TEXT, rights_state TEXT, production_state TEXT, qc_pass INTEGER, final_path TEXT);
CREATE TABLE IF NOT EXISTS post_metrics (post_id TEXT, production_id TEXT, platform TEXT, published TEXT, snapshot TEXT,
  views INTEGER, avg_watch_s REAL, completion_pct REAL, likes INTEGER, comments INTEGER, shares INTEGER, profile_visits INTEGER,
  followers_gained INTEGER, PRIMARY KEY (post_id, snapshot));"""

def conn():
    c = sqlite3.connect(DB); c.executescript(SCHEMA); return c

def bucket(d):
    return '25-45' if d <= 45 else '46-75' if d <= 75 else '76-120' if d <= 120 else '>120'

def add(result):
    m = result.get('meta', {}); c = conn()
    c.execute("INSERT OR REPLACE INTO production VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
        result['id'], dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'), m.get('programme'), m.get('person'), m.get('country'),
        m.get('pillar'), m.get('series'), m.get('source_video'), m.get('source_quality'), result['start'], result['end'],
        round(result['end'] - result['start'], 1), m.get('format'), result['hook'].replace('\n', ' '), result['chip'], m.get('score'),
        'APROVADO EDITORIALMENTE (Claude) — aguarda aprovação do utilizador', 'ficheiro local (import gratuito vidIQ)',
        m.get('rights', 'DIREITOS POR VERIFICAR'), 'PRONTO PARA REVISÃO' if result['qc']['pass'] else 'QC FALHOU', int(result['qc']['pass']), result['final']))
    c.commit()

def report():
    c = conn(); out = []
    n = c.execute("SELECT count(*) FROM post_metrics").fetchone()[0]
    out.append(f'posts com métricas: {n}')
    for dim in ('pillar', 'series', 'country', 'format', 'programme'):
        rows = c.execute(f"""SELECT p.{dim}, count(DISTINCT m.post_id), avg(m.views), avg(m.completion_pct), avg(m.followers_gained*1000.0/NULLIF(m.views,0))
                             FROM post_metrics m JOIN production p ON p.id=m.production_id GROUP BY p.{dim}""").fetchall()
        for r in rows:
            flag = '' if r[1] >= MIN_N else f'  (amostra < {MIN_N}: sem conclusão)'
            out.append(f'{dim}={r[0]}: n={r[1]} views={r[2] or 0:.0f} conclusão={r[3] or 0:.1f}% seguidores/1k={r[4] or 0:.2f}{flag}')
    return '\n'.join(out)

if __name__ == '__main__':
    if sys.argv[1] == 'add':
        for f in sys.argv[2:]: add(json.load(open(f))); print('registado', f)
    else: print(report())
