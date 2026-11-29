#!/usr/bin/env python3
"""Mic Drop catalogue — CLI (Phase 1). Run from the repo: python3 -I -m tools.discovery.mdcat.cli DB COMMAND [...]

Commands:
  seeds                   load seeds.json and resolve podcasts through iTunes (feed URL never invented)
  charts                  Apple top charts US/GB/IE/AU/CA (comedy) + resolve feeds
  itunes TERM... [--country cc]
  rss [--max-feeds N] [--max-items N] [--only-new]
  guests [--limit N]      discover new sources from guests named in episode titles
  publisher-tx [--limit N]
  whisper ID... [--max-min M] [--moments]   (temporary audio, deleted after use)
  moments ID              (needs audio: use whisper --moments, or text-only if a transcript exists)
  commons | dailymotion | youtube TERM...
  twin ID...              look for the video version (metadata only)
  search "query" [--tx]   full-text search (titles/descriptions; --tx = inside transcripts)
  stats
"""
import json, os, re, sys, time
from . import db, net, transcripts as TX, moments as MO
from .adapters import REGISTRY, itunes, rss, youtube

HERE = os.path.dirname(os.path.abspath(__file__))
STORES = {'US': 'us', 'GB': 'gb', 'IE': 'ie', 'AU': 'au', 'CA': 'ca'}

def _ids(a):
    """Numeric IDs, ignoring the values of options (e.g. --max-min 15)."""
    skip = {i + 1 for i, x in enumerate(a) if x.startswith('--')}
    return [int(x) for i, x in enumerate(a) if x.isdigit() and i not in skip]

def _arg(a, k, d=None, cast=str):
    return cast(a[a.index(k) + 1]) if k in a else d

def seeds(c):
    S = json.load(open(os.path.join(HERE, 'seeds.json'))); res = {'resolved': 0, 'not_resolved': [], 'youtube_pending': 0}
    done = {r[0] for r in c.execute("SELECT name FROM seeds WHERE status='resolvido'")}
    for s in S['podcast']:
        if s['name'] in done: continue                       # incremental: never repeats seeds already resolved
        time.sleep(float(os.environ.get("ITUNES_PACE", 3)))    # iTunes returns 403 on bursts (seen 29/11)
        t0 = time.time(); status = 'nao_resolvido'; iid = None; note = None
        try:
            rows = itunes.search(s['name'], STORES.get(s['country'], 'us'), 10)
            if s.get('artist'):   # ambiguous names: the author must match as well
                rows = [r for r in rows if youtube._sim(s['artist'], r.get('artistName', '') + ' ' + r.get('collectionName', '')) >= 0.6]
            best = max(rows, key=lambda r: youtube._sim(s['name'], r.get('collectionName', '')), default=None)
            thr = 0.5 if s.get('artist') else 0.75             # author confirmed -> accept a variant name
            if best and youtube._sim(s['name'], best.get('collectionName', '')) >= thr and best.get('feedUrl'):
                iid, _ = itunes.store(c, best, s['country'], s['pillar'], s['type'])
                c.execute("UPDATE items SET pillar=?, content_type=?, country=? WHERE id=?", (s['pillar'], s['type'], s['country'], iid))
                status, note = 'resolvido', best.get('collectionName'); res['resolved'] += 1
            else:
                note = best.get('collectionName') if best else None; res['not_resolved'].append(s['name'])
        except Exception as e:
            note = str(e)[:120]; res['not_resolved'].append(s['name'])
        c.execute("INSERT OR REPLACE INTO seeds VALUES(?,?,?,?,?,?,?,?,?,?)",
                  (s['name'], s['country'], s['pillar'], s['type'], 'podcast', s['name'], status, iid, note, db.now()))
        db.log_run(c, 'seed_resolve', s['name'], 1, int(status == 'resolvido'), time.time() - t0)
    for s in S['youtube']:
        c.execute("INSERT OR REPLACE INTO seeds VALUES(?,?,?,?,?,?,?,?,?,?)",
                  (s['name'], s['country'], s['pillar'], s['type'], 'youtube', s.get('handle'), 'pendente_api', None,
                   'handle por confirmar com a YouTube API' if s.get('handle') else 'handle desconhecido', db.now()))
        res['youtube_pending'] += 1
    c.commit(); return res

# Only clear guest patterns: "Name Surname | Show", "with Name Surname", "ft./feat./guest Name Surname".
GUEST_PAT = [re.compile(p) for p in (r'^([A-Z][a-z\'.-]+(?: [A-Z][a-z\'.-]+){1,2})\s*\|',
                                     r'\b(?:with|With|WITH) ([A-Z][a-z\'.-]+ [A-Z][a-z\'.-]+)\b',
                                     r'\b(?:ft\.?|feat\.?|featuring|Guest:?)\s+([A-Z][a-z\'.-]+ [A-Z][a-z\'.-]+)')]
GENERIC = set('short stuff little fish new music fire escape part best live show special episode bonus news week year christmas '
              'her his dad mum mom summer winter night day morning love life world story stories game time money big small good bad old young '
              'friday monday saturday sunday happy final first last the'.split())
OK_GENRES = {'Comedy', 'Comedy Interviews', 'Improv', 'Stand-Up', 'Comedy Fiction'}   # precision: 14/14 in the 29/11 test; with generic genres ~40%

def guests(c, limit=40):
    names = {}
    for (t, sid) in c.execute("SELECT title, show_id FROM items WHERE kind='episode' AND pillar IN ('2','3','4') ORDER BY published DESC LIMIT 4000"):
        for p in GUEST_PAT:
            m = p.search(t or '')
            if m and not (set(m.group(1).lower().split()) & GENERIC) and len(m.group(1)) < 40:
                names[m.group(1)] = names.get(m.group(1), 0) + 1
    top = sorted(names, key=lambda n: -names[n])[:limit]; found = new = 0; added = []
    for n in top:
        t0 = time.time()
        try:
            rows = itunes.search(n, 'us', 5)
            for r in rows:   # only podcasts HOSTED by the guest (artist name matches) -> new source
                host_match = db.norm(n) in db.norm(r.get('artistName', '')) or \
                    re.search(r'\bwith\b.*' + re.escape(db.norm(n)), db.norm(r.get('collectionName', '')).replace(' and ', ' with '))
                if host_match and r.get('feedUrl') and set(r.get('genres', [])) & OK_GENRES and (r.get('trackCount') or 0) >= 5:
                    iid, isnew = itunes.store(c, r, None, None, 'podcast')
                    found += 1; new += isnew
                    if isnew:
                        added.append(f"{r['collectionName']} (convidado: {n})")
                        c.execute("UPDATE items SET editorial_status='FONTE POR VALIDAR', metrics=json_set(COALESCE(metrics,'{}'),'$.discovered_via_guest',?) WHERE id=?", (n, iid))
            db.log_run(c, 'guest_discovery', n, len(rows), 0, time.time() - t0)
        except Exception as e:
            db.log_run(c, 'guest_discovery', n, 0, 0, time.time() - t0, False, str(e)[:120])
    c.commit(); return {'guest_names': len(names), 'queried': len(top), 'podcasts_found': found, 'new_sources': new, 'examples': sorted(set(added))[:20]}

def search(c, q, tx=False, limit=15):
    if tx:
        sql = """SELECT i.id, i.creator, i.title, snippet(tx_fts, 0, '[', ']', '…', 14) FROM tx_fts JOIN items i ON i.id=tx_fts.rowid
                 WHERE tx_fts MATCH ? ORDER BY rank LIMIT ?"""
    else:
        sql = """SELECT i.id, i.creator, i.title, i.kind FROM items_fts JOIN items i ON i.id=items_fts.rowid
                 WHERE items_fts MATCH ? ORDER BY rank LIMIT ?"""
    return [tuple(r) for r in c.execute(sql, (q, limit))]

def stats(c):
    q = lambda s: c.execute(s).fetchall()
    return {
        'items_by_kind': dict(q("SELECT kind, count(*) FROM items GROUP BY 1")),
        'podcasts_by_country': dict(q("SELECT COALESCE(country,'?'), count(*) FROM items WHERE kind='podcast' GROUP BY 1")),
        'episodes_by_pillar': dict(q("SELECT COALESCE(pillar,'?'), count(*) FROM items WHERE kind='episode' GROUP BY 1")),
        'feeds': dict(q("SELECT CASE ok WHEN 1 THEN 'ok' WHEN 0 THEN 'erro' ELSE 'por ler' END, count(*) FROM feeds GROUP BY 1")),
        'capacidade': {
            'so_metadados': q("SELECT count(*) FROM items WHERE kind IN ('episode','video') AND media_url IS NULL")[0][0],
            'ficheiro_audio_url': q("SELECT count(*) FROM items WHERE media_type LIKE 'audio/%'")[0][0],
            'ficheiro_video_url (CC/Commons)': q("SELECT count(*) FROM items WHERE media_type LIKE 'video/%'")[0][0],
            'transcricao_url_editor': q("SELECT count(*) FROM items WHERE transcript_url IS NOT NULL")[0][0],
            'transcricoes_guardadas': dict(q("SELECT origin, count(*) FROM transcripts GROUP BY 1")),
            'video_links': dict(q("SELECT availability, count(*) FROM video_links GROUP BY 1")),
            'ficheiro_video_acessivel': q("SELECT count(*) FROM video_links WHERE file_status='video'")[0][0]},
        'moments': dict(q("SELECT kind, count(*) FROM moments GROUP BY 1")),
        'aliases_vs_items': tuple(q("SELECT (SELECT count(*) FROM aliases), (SELECT count(*) FROM items)")[0]),
        'runs [adapter, runs, found, new, dup, secs, errors]': [tuple(r) for r in q(
            "SELECT adapter, count(*), sum(n_found), sum(n_new), sum(n_dup), round(sum(secs),1), sum(1-ok) FROM runs GROUP BY 1")]}

PILLAR_BY_GENRE = [('2?', {'Comedy', 'Comedy Interviews', 'Improv', 'Stand-Up', 'Comedy Fiction'}),
                   ('3?', {'TV & Film', 'Film Interviews', 'Entertainment News', 'Film Reviews', 'TV Reviews', 'After Shows'}),
                   ('4?', {'True Crime', 'Society & Culture', 'History', 'Personal Journals', 'Documentary', 'Relationships'})]

def infer_pillars(c):
    """'Probable' pillar (with ?) from the iTunes genre, only where no seed defined it. The Claude evaluation
    decides the final pillar. Propagates to the episodes."""
    n = 0
    for iid, m in c.execute("SELECT id, metrics FROM items WHERE kind='podcast' AND pillar IS NULL").fetchall():
        g = set((json.loads(m or '{}') or {}).get('genres') or [])
        for pil, gs in PILLAR_BY_GENRE:
            if g & gs: c.execute("UPDATE items SET pillar=? WHERE id=?", (pil, iid)); n += 1; break
    e = c.execute("UPDATE items SET pillar=(SELECT s.pillar FROM items s WHERE s.id=items.show_id) WHERE kind='episode' AND show_id IS NOT NULL").rowcount
    c.execute("UPDATE items SET country=(SELECT s.country FROM items s WHERE s.id=items.show_id) WHERE kind='episode' AND country IS NULL AND show_id IS NOT NULL")
    c.commit(); return {'podcasts_with_probable_pillar': n, 'episodes_updated': e}

def main():
    a = sys.argv; c = db.connect(a[1]); cmd = a[2]; rest = a[3:]; t0 = time.time()
    if cmd == 'seeds': out = seeds(c)
    elif cmd == 'charts': out = REGISTRY['apple_charts'].run(c); out['feeds_resolved'] = itunes.resolve_feeds(c)
    elif cmd == 'itunes': out = itunes.run(c, [x for x in rest if not x.startswith('--') and x != _arg(rest, '--country')], _arg(rest, '--country', 'us'))
    elif cmd == 'rss': out = rss.run(c, _arg(rest, '--max-feeds', None, int), _arg(rest, '--max-items', None, int), '--only-new' in rest)
    elif cmd == 'guests': out = guests(c, _arg(rest, '--limit', 40, int))
    elif cmd == 'publisher-tx': out = TX.fetch_publisher(c, _arg(rest, '--limit', None, int))
    elif cmd == 'whisper':
        out = []
        for i in _ids(rest):
            r, audio = TX.whisper_item(c, i, _arg(rest, '--max-min', None, int))
            if '--moments' in rest: r['moments'] = MO.analyse(c, i, audio)
            out.append(r)
    elif cmd == 'moments': out = [MO.analyse(c, i) for i in _ids(rest)]
    elif cmd in ('commons', 'dailymotion', 'youtube'): out = REGISTRY[cmd].run(c, terms=rest or None) if rest else REGISTRY[cmd].run(c)
    elif cmd == 'twin': out = [dict(item=int(i), **(youtube.find_twin(c, int(i)) or {'error': 'search failed'})) for i in _ids(rest)]
    elif cmd == 'search': out = search(c, rest[0], '--tx' in rest)
    elif cmd == 'stats': out = stats(c)
    elif cmd == 'infer-pillars': out = infer_pillars(c)
    else: print(__doc__); return
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str)); print(f'# {cmd}: {time.time() - t0:.1f}s', file=sys.stderr)

if __name__ == '__main__':
    main()
