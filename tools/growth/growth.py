"""Mic Drop growth intelligence (Ronda 10) — separate from the production pipeline.

Data comes ONLY from official/approved routes (TikTok Terms forbid automated extraction by tools not provided or approved
by TikTok, so there is no TikTok Studio scraping here):
  - Metricool MCP  (TikTok-approved partner; today returns Display-API level data for this account)  -> ingest-metricool
  - TikTok Social MCP Server (official, TikTok-provided; Accounts API insights + trending searches)   -> ingest-social
  - Manual input / official in-app exports (Creator Search Insights, TikTok Studio)                    -> add-opportunity, ingest-csv
MCP tools are session-only: a Claude session calls them and saves the JSON response to data/, then this CLI ingests it.

Rules: snapshots are append-only (never overwrite yesterday); every metric keeps its source; a derived metric is only
computed when every input exists (None stays None, never 0).

Usage:
  growth.py ingest-metricool data/metricool_posts_YYYY-MM-DD.json
  growth.py ingest-social data/social_video_list_YYYY-MM-DD.json [--account data/social_account_YYYY-MM-DD.json]
  growth.py add-opportunity --term ... --kind TREND|GAP|EVERGREEN --pillar 1-4 [--popularity ..] [--growth ..] ...
  growth.py import-competitors research_notes/.../competitors.csv
  growth.py report [--days 7] [--out reports/growth/semana_YYYY-MM-DD.md]
  growth.py availability            # which metrics actually have data, per source
"""
import sys, os, json, sqlite3, argparse, datetime as dt, statistics, csv
HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.environ.get('GROWTH_DB', os.path.join(HERE, 'data', 'growth.sqlite'))

SCHEMA = """
CREATE TABLE IF NOT EXISTS video (video_id TEXT PRIMARY KEY, url TEXT, published TEXT, duration_s REAL, description TEXT,
  production_id TEXT, pillar TEXT, series TEXT, format TEXT, programme TEXT, person TEXT, hook TEXT, first_seen TEXT);
-- cumulative lifetime counters as seen at snapshot_ts (append-only). NULL = not provided by that source, never zero.
CREATE TABLE IF NOT EXISTS video_snapshot (video_id TEXT, snapshot_ts TEXT, source TEXT, age_h REAL,
  views INTEGER, reach INTEGER, likes INTEGER, comments INTEGER, shares INTEGER, saves INTEGER,
  avg_watch_s REAL, total_watch_s REAL, full_watched_rate REAL, new_followers INTEGER, profile_views INTEGER,
  src_for_you REAL, src_follow REAL, src_profile REAL, src_search REAL, src_other REAL,
  retention_json TEXT, countries_json TEXT, raw_json TEXT, PRIMARY KEY (video_id, snapshot_ts, source));
-- account metrics: either a cumulative counter (period='lifetime') or a period value (period='YYYY-MM-DD' daily)
CREATE TABLE IF NOT EXISTS account_snapshot (snapshot_ts TEXT, source TEXT, period TEXT, followers INTEGER, new_followers INTEGER,
  lost_followers INTEGER, profile_views INTEGER, video_views INTEGER, likes INTEGER, comments INTEGER, shares INTEGER,
  audience_json TEXT, raw_json TEXT, PRIMARY KEY (snapshot_ts, source, period));
CREATE TABLE IF NOT EXISTS search_opportunity (id INTEGER PRIMARY KEY AUTOINCREMENT, term TEXT, kind TEXT, popularity TEXT,
  growth TEXT, gap_status TEXT, region TEXT, pillar TEXT, uk_us_relevance TEXT, format TEXT, sources TEXT, angle TEXT,
  discovered TEXT, origin TEXT, confidence TEXT, status TEXT DEFAULT 'NOVO', UNIQUE(term, region, discovered));
CREATE TABLE IF NOT EXISTS competitor (handle TEXT PRIMARY KEY, url TEXT, category TEXT, pillar TEXT, country TEXT,
  recurring_formats TEXT, typical_duration TEXT, hook_style TEXT, cover_style TEXT, cta TEXT, originality_notes TEXT,
  lessons TEXT, confidence TEXT, added TEXT);
CREATE TABLE IF NOT EXISTS competitor_snapshot (handle TEXT, snapshot_date TEXT, followers INTEGER, source TEXT,
  posting_frequency TEXT, PRIMARY KEY (handle, snapshot_date, source));
"""
VIDEO_METRICS = ('views', 'reach', 'likes', 'comments', 'shares', 'saves', 'avg_watch_s', 'total_watch_s', 'full_watched_rate',
                 'new_followers', 'profile_views', 'src_for_you', 'src_follow', 'src_profile', 'src_search', 'src_other')

def conn(path=None):
    os.makedirs(os.path.dirname(path or DB), exist_ok=True)
    c = sqlite3.connect(path or DB); c.row_factory = sqlite3.Row; c.executescript(SCHEMA); return c

def now(): return dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')

def _age_h(published, ts):
    try: return round((dt.datetime.fromisoformat(ts.replace('Z', '+00:00')).replace(tzinfo=None) - dt.datetime.fromisoformat(published[:19])).total_seconds() / 3600, 1)
    except Exception: return None

def upsert_video(c, v):
    c.execute("""INSERT INTO video (video_id, url, published, duration_s, description, first_seen) VALUES (?,?,?,?,?,?)
                 ON CONFLICT(video_id) DO UPDATE SET url=coalesce(excluded.url,url), published=coalesce(excluded.published,published),
                 duration_s=coalesce(excluded.duration_s,duration_s), description=coalesce(excluded.description,description)""",
              (v['video_id'], v.get('url') or f"https://www.tiktok.com/@themicdrop.tv/video/{v['video_id']}", v.get('published'),
               v.get('duration_s'), v.get('description'), now()))

def add_snapshot(c, video_id, ts, source, published, m, raw=None):
    vals = [m.get(k) for k in VIDEO_METRICS]
    c.execute(f"""INSERT OR REPLACE INTO video_snapshot (video_id, snapshot_ts, source, age_h, {', '.join(VIDEO_METRICS)}, retention_json, countries_json, raw_json)
                  VALUES (?,?,?,?,{', '.join('?' * len(VIDEO_METRICS))},?,?,?)""",
              [video_id, ts, source, _age_h(published, ts) if published else None] + vals +
              [json.dumps(m['retention']) if m.get('retention') is not None else None,
               json.dumps(m['countries']) if m.get('countries') is not None else None, json.dumps(raw) if raw else None])

def ingest_metricool(c, path):
    d = json.load(open(path)); ts = d['retrieved_at']; n = 0
    for r in d['rows']:
        upsert_video(c, r)
        add_snapshot(c, r['video_id'], ts, 'metricool', r.get('published'), {
            'views': r.get('views'), 'reach': r.get('reach'), 'likes': r.get('likes'), 'comments': r.get('comments'), 'shares': r.get('shares'),
            'total_watch_s': r.get('total_time_watched'), 'full_watched_rate': r.get('full_watched_rate'),
            'src_for_you': r.get('src_for_you'), 'src_follow': r.get('src_follow'), 'src_profile': r.get('src_profile'), 'src_search': r.get('src_search')}, raw=r)
        n += 1
    c.commit(); return n

# TikTok Social MCP / Accounts API (/business/video/list/). Field names are mapped only when present; anything else is kept in raw_json.
# The exact field list must be confirmed from the tool schema on the first real call (see FEASIBILITY.md) — nothing is assumed to exist.
SOCIAL_MAP = {'video_views': 'views', 'reach': 'reach', 'likes': 'likes', 'comments': 'comments', 'shares': 'shares', 'favorites': 'saves',
              'average_time_watched': 'avg_watch_s', 'total_time_watched': 'total_watch_s', 'full_video_watched_rate': 'full_watched_rate',
              'new_followers': 'new_followers', 'profile_views': 'profile_views'}
SOURCE_MAP = {'For You': 'src_for_you', 'Follow': 'src_follow', 'Personal Profile': 'src_profile', 'Search': 'src_search'}

def _num(x):
    try: return float(x) if '.' in str(x) else int(x)
    except (TypeError, ValueError): return x

def ingest_social(c, path, account_path=None):
    d = json.load(open(path)); ts = d.get('retrieved_at') or now(); vids = d.get('videos') or d.get('data', {}).get('videos') or []
    for v in vids:
        vid = str(v.get('item_id') or v.get('video_id') or v.get('id'))
        pub = None
        if v.get('create_time'):
            try: pub = dt.datetime.fromtimestamp(int(v['create_time']), dt.timezone.utc).replace(tzinfo=None).isoformat()
            except Exception: pub = str(v['create_time'])
        upsert_video(c, {'video_id': vid, 'url': v.get('share_url'), 'published': pub, 'duration_s': v.get('video_duration'), 'description': v.get('caption')})
        m = {dst: _num(v[src]) for src, dst in SOCIAL_MAP.items() if src in v and v[src] is not None}
        srcs = v.get('impression_sources')
        if isinstance(srcs, list):
            other = 0.0
            for s in srcs:
                k = SOURCE_MAP.get(s.get('impression_source')); val = _num(s.get('percentage'))
                if val is None: continue
                if k: m[k] = val
                else: other += val
            m['src_other'] = other
        if v.get('video_view_retention'):
            m['retention'] = sorted(([int(x['second']), _num(x['percentage'])] for x in v['video_view_retention']), key=lambda t: t[0])
        if v.get('audience_types'): m.setdefault('countries', None); v['_types'] = v['audience_types']
        if v.get('audience_countries'): m['countries'] = {x['country']: _num(x['percentage']) for x in v['audience_countries']}
        add_snapshot(c, vid, ts, 'tiktok_social_mcp', pub, m, raw=v)
    if account_path:
        a = json.load(open(account_path)); ats = a.get('retrieved_at') or ts
        for day in a.get('metrics', []):
            c.execute("INSERT OR REPLACE INTO account_snapshot VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
                      (ats, 'tiktok_social_mcp', day.get('date', 'lifetime'), day.get('followers_count'), day.get('new_followers'), None,
                       day.get('profile_views'), day.get('video_views'), day.get('likes'), day.get('comments'), day.get('shares'),
                       json.dumps({k: a[k] for k in ('audience_ages', 'audience_genders', 'audience_countries', 'audience_activity') if k in a}) or None, json.dumps(day)))
    c.commit(); return len(vids)

def add_opportunity(c, a):
    c.execute("""INSERT OR IGNORE INTO search_opportunity (term, kind, popularity, growth, gap_status, region, pillar, uk_us_relevance, format, sources, angle, discovered, origin, confidence)
                 VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)""", (a.term, a.kind, a.popularity, a.growth, a.gap, a.region, a.pillar, a.relevance, a.format,
                 a.sources, a.angle, a.discovered or dt.date.today().isoformat(), a.origin, a.confidence)); c.commit()

def import_competitors(c, path):
    n = 0
    for r in csv.DictReader(open(path)):
        h = (r.get('handle') or '').strip().lstrip('@')
        if not h: continue
        c.execute("""INSERT OR REPLACE INTO competitor VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)""", (h, r.get('url'), r.get('category'), r.get('pillar'), r.get('country'),
                  r.get('recurring_formats'), r.get('typical_duration'), r.get('hook_style'), r.get('cover_style'), r.get('cta'), r.get('originality_notes'),
                  r.get('lessons'), r.get('confidence'), dt.date.today().isoformat()))
        f = (r.get('followers') or '').replace(',', '').strip()
        if f.isdigit():
            c.execute("INSERT OR REPLACE INTO competitor_snapshot VALUES (?,?,?,?,?)", (h, r.get('followers_date') or dt.date.today().isoformat(), int(f),
                      r.get('followers_source'), r.get('posting_frequency')))
        n += 1
    c.commit(); return n

# ---------------- derived metrics & report ----------------
def latest(c):
    """Latest snapshot per video (per source preference: social MCP first, then Metricool)."""
    rows = c.execute("""SELECT s.*, v.published, v.duration_s, v.description, v.pillar, v.series, v.format, v.programme FROM video_snapshot s JOIN video v USING(video_id)
                        WHERE s.snapshot_ts = (SELECT max(snapshot_ts) FROM video_snapshot x WHERE x.video_id = s.video_id AND x.source = s.source)""").fetchall()
    best = {}
    for r in rows:
        if r['video_id'] not in best or r['source'] == 'tiktok_social_mcp': best[r['video_id']] = dict(r)
    return list(best.values())

def per1k(x, views): return round(1000 * x / views, 2) if x is not None and views else None

def derive(r):
    v = r['views']
    out = {'followers_per_1k': per1k(r['new_followers'], v), 'profile_visits_per_1k': per1k(r['profile_views'], v),
           'shares_per_1k': per1k(r['shares'], v), 'saves_per_1k': per1k(r['saves'], v), 'comments_per_1k': per1k(r['comments'], v),
           'engagement_rate': round(100 * sum(r[k] for k in ('likes', 'comments', 'shares')) / v, 2) if v and None not in (r['likes'], r['comments'], r['shares']) else None,
           'watch_pct_of_duration': round(100 * r['avg_watch_s'] / r['duration_s'], 1) if r['avg_watch_s'] is not None and r['duration_s'] else None,
           'completion_rate': r['full_watched_rate'],
           'retention_3s': (dict((a, b) for a, b in json.loads(r['retention_json'])).get(3) if r.get('retention_json') else None),
           'for_you_share': r['src_for_you']}
    return out

def availability(c):
    out = {}
    for src, in c.execute("SELECT DISTINCT source FROM video_snapshot"):
        n = c.execute("SELECT count(*) FROM video_snapshot WHERE source=?", (src,)).fetchone()[0]
        out[src] = {k: c.execute(f"SELECT count(*) FROM video_snapshot WHERE source=? AND {k} IS NOT NULL", (src,)).fetchone()[0] for k in VIDEO_METRICS}
        out[src]['_rows'] = n
    return out

def report(c, days=7):
    rows = latest(c); today = dt.date.today()
    since = (today - dt.timedelta(days=days)).isoformat()
    recent = [r for r in rows if (r['published'] or '') >= since]; allv = [r for r in rows if r['views'] is not None]
    for r in rows: r.update(derive(r))
    med = statistics.median([r['views'] for r in allv]) if allv else None
    L = [f"# Relatório semanal de crescimento — {today.isoformat()}", "",
         f"Período: últimos {days} dias (vídeos publicados desde {since}). Vídeos na base: {len(rows)}; no período: {len(recent)}.",
         f"Referência própria (todas as publicações): mediana de visualizações = {med}." if med is not None else "", ""]
    av = availability(c)
    L += ["## Dados disponíveis por fonte", "", "| Fonte | linhas | " + " | ".join(VIDEO_METRICS) + " |", "|---|---|" + "---|" * len(VIDEO_METRICS)]
    for s, d in av.items(): L.append(f"| {s} | {d['_rows']} | " + " | ".join(str(d[k]) for k in VIDEO_METRICS) + " |")
    L += ["", "Métricas com 0 linhas estão **PENDENTES**: a fonte atual não as fornece. Não são calculadas nem estimadas.", ""]
    def table(title, rs, key, label):
        rs = [r for r in rs if r.get(key) is not None]
        if not rs: return [f"## {title}", "", f"PENDENTE — sem dados de `{label}` nas fontes atuais.", ""]
        out = [f"## {title}", "", "| Vídeo | Publicado | Dur. | Views | " + label + " |", "|---|---|---|---|---|"]
        for r in rs: out.append(f"| [{r['video_id'][-6:]}](https://www.tiktok.com/@themicdrop.tv/video/{r['video_id']}) | {(r['published'] or '')[:16]} | {r['duration_s']} | {r['views']} | {r[key]} |")
        return out + [""]
    pool = recent or rows
    L += table("1. Melhores vídeos (views)", sorted(pool, key=lambda r: -(r['views'] or 0))[:5], 'views', 'views')
    L += table("2. Piores vídeos (views)", sorted([r for r in pool if r['views'] is not None], key=lambda r: r['views'])[:5], 'views', 'views')
    L += table("3. Maior conversão (seguidores / 1.000 views)", sorted(pool, key=lambda r: -(r['followers_per_1k'] or -1))[:5], 'followers_per_1k', 'followers_per_1k')
    L += table("4. Maior retenção (taxa de visualização completa)", sorted(pool, key=lambda r: -(r['completion_rate'] or -1))[:5], 'completion_rate', 'completion_rate')
    L += table("4b. Retenção aos 3 s (fração que ainda está a ver)", sorted(pool, key=lambda r: -(r['retention_3s'] or -1))[:5], 'retention_3s', 'retention_3s')
    L += table("4c. Tempo médio visto em % da duração", sorted(pool, key=lambda r: -(r['watch_pct_of_duration'] or -1))[:5], 'watch_pct_of_duration', 'watch_pct_of_duration')
    def med(k):
        xs = [r[k] for r in pool if r.get(k) is not None]
        return round(statistics.median(xs), 3) if xs else None
    L += ["## Referências próprias do período (medianas)", "", f"- views: {med('views')} · retenção 3 s: {med('retention_3s')} · tempo visto % duração: {med('watch_pct_of_duration')} · visto até ao fim: {med('completion_rate')} · quota Para Ti: {med('for_you_share')}",
          f"- seguidores ganhos nos vídeos do período: {sum(r['new_followers'] or 0 for r in pool)} em {sum(r['views'] or 0 for r in pool)} views · visitas ao perfil vindas dos vídeos: {sum(r['profile_views'] or 0 for r in pool)}", ""]
    L += table("5. Maior taxa de partilha (partilhas / 1.000 views)", sorted(pool, key=lambda r: -(r['shares_per_1k'] or -1))[:5], 'shares_per_1k', 'shares_per_1k')
    # duration buckets (CONFIRMED only as correlation inside our own data)
    b = {}
    for r in allv:
        k = '<30s' if (r['duration_s'] or 0) < 30 else '30-60s' if r['duration_s'] < 60 else '60-120s' if r['duration_s'] < 120 else '>120s'
        b.setdefault(k, []).append(r['views'])
    L += ["## 9. Duração vs visualizações (dados próprios, correlação ≠ causa)", "", "| Duração | n | mediana views |", "|---|---|---|"]
    for k in ('<30s', '30-60s', '60-120s', '>120s'):
        if k in b: L.append(f"| {k} | {len(b[k])} | {statistics.median(b[k])} |")
    an = analyze(c, since)
    L += ["", "## Tipo de conteúdo (etiquetas manuais em data/video_tags.csv; medianas; n<5 = sem conclusão)", "",
          "| Tipo | n | views | ret. 3 s | ret. 10 s | % visto | até ao fim | seguidores (total) |", "|---|---|---|---|---|---|---|---|"]
    L += [f"| {g['grupo']} | {g['n']} | {g['views']} | {g['retention_3s']} | {g['r10']} | {g['watch_pct_of_duration']} | {g['completion_rate']} | {g['followers_total']} |" for g in an['by_type']]
    L += ["", "| Duração | n | views | ret. 3 s | ret. 10 s | % visto | até ao fim | seguidores (total) |", "|---|---|---|---|---|---|---|---|"]
    L += [f"| {g['grupo']} | {g['n']} | {g['views']} | {g['retention_3s']} | {g['r10']} | {g['watch_pct_of_duration']} | {g['completion_rate']} | {g['followers_total']} |" for g in an['by_duration']]
    L += ["",
          "## Oportunidades de pesquisa registadas", ""]
    ops = c.execute("SELECT * FROM search_opportunity ORDER BY discovered DESC LIMIT 15").fetchall()
    L += [f"- [{o['kind']}] **{o['term']}** · P{o['pillar']} · {o['region'] or '—'} · popularidade {o['popularity'] or '—'} · {o['angle'] or ''} ({o['confidence'] or '?'})" for o in ops] or ["Nenhuma registada ainda."]
    L += ["", "## Concorrentes", ""]
    cs = c.execute("SELECT c.handle, c.category, max(s.followers) f FROM competitor c LEFT JOIN competitor_snapshot s USING(handle) GROUP BY c.handle ORDER BY f DESC LIMIT 30").fetchall()
    L += [f"- @{x['handle']} · {x['category']} · {x['f'] or 'n/d'} seguidores" for x in cs] or ["Nenhum importado ainda."]
    return "\n".join(L) + "\n"

def pack_mcp(paths, out):
    """Merge raw TikTok Social MCP post-list pages (tool-result files) into one dated JSON for ingest-social."""
    vids, seen = [], set()
    for f in paths:
        for v in json.load(open(f))['data']['videos']:
            if v['item_id'] not in seen: seen.add(v['item_id']); vids.append(v)
    json.dump({'retrieved_at': now(), 'source': 'TikTok Social MCP account_user_post_list_get', 'videos': vids}, open(out, 'w'))
    return len(vids)

def tag(c, path):
    """data/video_tags.csv: video_id,type,pillar,programme,notes  (type: story|standup|crowdwork|podcast_comedy|talkshow|music_campaign|original)."""
    n = 0
    for r in csv.DictReader(open(path)):
        c.execute("UPDATE video SET format=?, pillar=?, programme=coalesce(?, programme) WHERE video_id=?",
                  (r['type'], r.get('pillar') or None, r.get('programme') or None, r['video_id'])); n += 1
    c.commit(); return n

DUR_BUCKETS = ((0, 30, '15-30s'), (30, 45, '31-45s'), (45, 60, '46-60s'), (60, 90, '61-90s'), (90, 120, '91-120s'), (120, 1e9, '>120s'))

def _ret(r, sec):
    if not r.get('retention_json'): return None
    d = dict((a, b) for a, b in json.loads(r['retention_json'])); return d.get(sec)

def analyze(c, since=None):
    """Group comparison on the latest snapshot. Medians only; n shown; no group conclusion below n=5."""
    rows = [r for r in latest(c) if r['views'] and (not since or (r['published'] or '') >= since)]
    for r in rows:
        r.update(derive(r)); r['r5'] = _ret(r, 5); r['r10'] = _ret(r, 10)
        r['favs_per_1k'] = per1k(r['saves'], r['views'])
        r['bucket'] = next(l for a, b, l in DUR_BUCKETS if a <= (r['duration_s'] or 0) < b)
    keys = ('views', 'retention_3s', 'r5', 'r10', 'watch_pct_of_duration', 'completion_rate', 'shares_per_1k', 'favs_per_1k', 'followers_per_1k', 'profile_visits_per_1k')
    def grp(field):
        out = {}
        for r in rows: out.setdefault(r.get(field) or 'sem etiqueta', []).append(r)
        res = []
        for g, rs in sorted(out.items(), key=lambda x: str(x[0])):
            line = {'grupo': g, 'n': len(rs)}
            for k in keys:
                xs = [r[k] for r in rs if r.get(k) is not None]
                line[k] = round(statistics.median(xs), 3) if xs else None
            line['followers_total'] = sum(r['new_followers'] or 0 for r in rs); line['views_total'] = sum(r['views'] for r in rs)
            res.append(line)
        return res
    return {'n': len(rows), 'by_duration': grp('bucket'), 'by_type': grp('format')}

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('ingest-metricool'); p.add_argument('path')
    p = sp.add_parser('ingest-social'); p.add_argument('path'); p.add_argument('--account')
    p = sp.add_parser('add-opportunity')
    for k in ('--term', '--kind', '--pillar'): p.add_argument(k, required=True)
    for k in ('--popularity', '--growth', '--gap', '--region', '--relevance', '--format', '--sources', '--angle', '--discovered', '--origin', '--confidence'): p.add_argument(k)
    p = sp.add_parser('import-competitors'); p.add_argument('path')
    p = sp.add_parser('report'); p.add_argument('--days', type=int, default=7); p.add_argument('--out')
    sp.add_parser('availability')
    p = sp.add_parser('pack-mcp'); p.add_argument('out'); p.add_argument('paths', nargs='+')
    p = sp.add_parser('tag'); p.add_argument('path')
    p = sp.add_parser('analyze'); p.add_argument('--since')
    a = ap.parse_args(); c = conn()
    if a.cmd == 'ingest-metricool': print('snapshots metricool:', ingest_metricool(c, a.path))
    elif a.cmd == 'ingest-social': print('snapshots social mcp:', ingest_social(c, a.path, a.account))
    elif a.cmd == 'add-opportunity': add_opportunity(c, a); print('ok')
    elif a.cmd == 'import-competitors': print('concorrentes:', import_competitors(c, a.path))
    elif a.cmd == 'pack-mcp': print('vídeos:', pack_mcp(a.paths, a.out))
    elif a.cmd == 'tag': print('etiquetados:', tag(c, a.path))
    elif a.cmd == 'analyze': print(json.dumps(analyze(c, a.since), indent=1, ensure_ascii=False))
    elif a.cmd == 'availability': print(json.dumps(availability(c), indent=1))
    else:
        r = report(c, a.days)
        if a.out: os.makedirs(os.path.dirname(a.out), exist_ok=True); open(a.out, 'w').write(r)
        print(r if not a.out else a.out)
