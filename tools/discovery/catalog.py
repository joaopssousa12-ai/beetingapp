#!/usr/bin/env python3
"""EXPERIMENTAL PROTOTYPE (Mic Drop): multi-source central catalogue. Does not touch the pipeline.

Source adapters (adding a new platform = one more function in SOURCES):
  apple_charts  — Apple Podcasts top 50 by country (US/GB/IE/CA/AU), comedy genre. No key.
  rss           — public podcast feeds (episodes + enclosure URL + podcast:transcript tag). No key.
  itunes_search — iTunes search for podcasts by term. No key.
  commons       — Wikimedia Commons: videos under free licences (licence read per file). No key.
  dailymotion   — public Dailymotion API (metadata only). No key.
  youtube_api   — tools/yt_api/yt_api_search.py (needs a key; ready, not enabled).

Everything goes into SQLite: items (dedup by source+id), searches (history), plus statuses
editorial_status / rights_status / used_in (so evaluated and used content is never repeated).
Usage: python3 -I catalog.py DB.sqlite run [--country gb] [--term "stand up"] [--feeds N]
       python3 -I catalog.py DB.sqlite stats | find "text"
"""
import sys, json, sqlite3, time, urllib.error, urllib.parse, urllib.request, xml.etree.ElementTree as ET

UA = {'User-Agent': 'MicDropCatalog/0.1 (research prototype)'}
NS = {'itunes': 'http://www.itunes.com/dtds/podcast-1.0.dtd', 'podcast': 'https://podcastindex.org/namespace/1.0'}

def get(url, t=60, tries=3):
    for k in range(tries):                     # retry with backoff on 429/5xx (Apple charts and Commons fail intermittently)
        try: return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=t).read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504) or k == tries - 1: raise
            time.sleep(2 * (k + 1))

def db(path):
    c = sqlite3.connect(path)
    c.executescript("""
    CREATE TABLE IF NOT EXISTS items(source TEXT, sid TEXT, kind TEXT, title TEXT, creator TEXT, country TEXT,
      published TEXT, duration_s INTEGER, url TEXT, media_url TEXT, media_type TEXT, transcript_url TEXT,
      licence TEXT, metrics TEXT, parent TEXT, found_by TEXT, first_seen TEXT,
      editorial_status TEXT DEFAULT 'POR AVALIAR', rights_status TEXT DEFAULT 'DIREITOS POR VERIFICAR', used_in TEXT,
      PRIMARY KEY(source, sid));
    CREATE TABLE IF NOT EXISTS searches(ts TEXT, source TEXT, query TEXT, n_new INTEGER, n_seen INTEGER, secs REAL);
    CREATE VIRTUAL TABLE IF NOT EXISTS fts USING fts5(source, sid, title, creator);
    """); return c

def put(c, rows, source, query, t0):
    new = 0
    for r in rows:
        r.setdefault('source', source); r.setdefault('found_by', query)
        r['first_seen'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
        cols = ['source', 'sid', 'kind', 'title', 'creator', 'country', 'published', 'duration_s', 'url', 'media_url',
                'media_type', 'transcript_url', 'licence', 'metrics', 'parent', 'found_by', 'first_seen']
        cur = c.execute(f"INSERT OR IGNORE INTO items({','.join(cols)}) VALUES({','.join('?'*len(cols))})",
                        [r.get(k) if not isinstance(r.get(k), dict) else json.dumps(r[k]) for k in cols])
        if cur.rowcount:
            new += 1; c.execute("INSERT INTO fts VALUES(?,?,?,?)", (r['source'], r['sid'], r.get('title'), r.get('creator')))
    c.execute("INSERT INTO searches VALUES(?,?,?,?,?,?)", (time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), source, query,
              new, len(rows) - new, round(time.time() - t0, 2)))
    c.commit(); return new

# ---------- adapters ----------
def apple_charts(country='us', comedy_only=True):
    d = json.loads(get(f'https://rss.marketingtools.apple.com/api/v2/{country}/podcasts/top/50/podcasts.json'))['feed']['results']
    out = []
    for r in d:
        if comedy_only and not any(g.get('name') == 'Comedy' for g in r.get('genres', [])): continue
        out.append({'sid': r['id'], 'kind': 'podcast', 'title': r['name'], 'creator': r.get('artistName'), 'country': country.upper(),
                    'url': r.get('url'), 'metrics': {'chart': country, 'rank': d.index(r) + 1}})
    return out

def itunes_search(term, country='us', limit=25):
    d = json.loads(get('https://itunes.apple.com/search?' + urllib.parse.urlencode(
        {'media': 'podcast', 'term': term, 'limit': limit, 'country': country})))['results']
    return [{'sid': str(r['collectionId']), 'kind': 'podcast', 'title': r['collectionName'], 'creator': r.get('artistName'),
             'country': country.upper(), 'url': r.get('collectionViewUrl'), 'media_url': r.get('feedUrl'),
             'metrics': {'episodes': r.get('trackCount'), 'genre': r.get('primaryGenreName')}} for r in d]

def feed_url_for(ids):
    d = json.loads(get('https://itunes.apple.com/lookup?id=' + ','.join(ids)))['results']
    return {str(r['collectionId']): r.get('feedUrl') for r in d if r.get('feedUrl')}

def rss(feed_url, parent=None, max_items=None):
    ch = ET.fromstring(get(feed_url)).find('channel'); show = ch.findtext('title'); out = []
    for it in ch.findall('item')[:max_items]:
        e = it.find('enclosure'); tr = it.find('podcast:transcript', NS)
        dur = it.findtext('itunes:duration', namespaces=NS) or ''
        try: ds = sum(int(x) * 60 ** i for i, x in enumerate(reversed(dur.split(':')))) if dur else None
        except ValueError: ds = None
        guid = it.findtext('guid') or (e.get('url') if e is not None else it.findtext('title'))
        out.append({'sid': guid[:200], 'kind': 'episode', 'title': it.findtext('title'), 'creator': show, 'parent': parent,
                    'published': it.findtext('pubDate'), 'duration_s': ds, 'url': it.findtext('link'),
                    'media_url': e.get('url') if e is not None else None, 'media_type': e.get('type') if e is not None else None,
                    'transcript_url': tr.get('url') if tr is not None else None})
    return out

def commons(query, limit=20):
    d = json.loads(get('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({
        'action': 'query', 'generator': 'search', 'gsrsearch': query + ' filetype:video', 'gsrnamespace': 6, 'gsrlimit': limit,
        'prop': 'imageinfo', 'iiprop': 'url|size|extmetadata|mediatype', 'format': 'json'})))
    out = []
    for p in d.get('query', {}).get('pages', {}).values():
        ii = (p.get('imageinfo') or [{}])[0]; m = ii.get('extmetadata', {})
        out.append({'sid': p['title'], 'kind': 'video', 'title': p['title'][5:], 'creator': (m.get('Artist', {}).get('value') or '')[:200],
                    'url': ii.get('descriptionurl'), 'media_url': ii.get('url'), 'media_type': 'video/' + p['title'].rsplit('.', 1)[-1],
                    'licence': m.get('LicenseShortName', {}).get('value'), 'duration_s': int(float(ii.get('duration') or 0)) or None,
                    'metrics': {'w': ii.get('width'), 'h': ii.get('height'), 'bytes': ii.get('size')}})
    return out

def dailymotion(query, limit=20):
    d = json.loads(get('https://api.dailymotion.com/videos?' + urllib.parse.urlencode({
        'search': query, 'fields': 'id,title,owner.screenname,duration,views_total,created_time,url,language',
        'limit': limit, 'sort': 'relevance'})))['list']
    return [{'sid': v['id'], 'kind': 'video', 'title': v['title'], 'creator': v.get('owner.screenname'), 'duration_s': v.get('duration'),
             'published': time.strftime('%Y-%m-%d', time.gmtime(v['created_time'])), 'url': v.get('url'),
             'metrics': {'views': v.get('views_total'), 'lang': v.get('language')}} for v in d]

def run(c, country='gb', term='stand up comedy', feeds=5):
    rep = {}
    ch, it = [], []
    try: t0 = time.time(); ch = apple_charts(country); rep['apple_charts'] = put(c, ch, 'apple_charts', country, t0)
    except Exception as e: rep['apple_charts'] = f'erro: {e}'
    try: t0 = time.time(); it = itunes_search(term, country); rep['itunes_search'] = put(c, it, 'itunes_search', term, t0)
    except Exception as e: rep['itunes_search'] = f'erro: {e}'
    urls = feed_url_for([x['sid'] for x in ch[:feeds]]) if ch else {}
    urls.update({x['sid']: x['media_url'] for x in it[:feeds] if x.get('media_url')}); n = 0
    for sid, fu in urls.items():
        t0 = time.time()
        try: n += put(c, rss(fu, parent=sid), 'rss', fu, t0)
        except Exception as e: print('rss fail', fu, e)
    rep['rss_episodes'] = n
    for name, fn in (('commons', commons), ('dailymotion', dailymotion)):
        t0 = time.time()
        try: rep[name] = put(c, fn(term), name, term, t0)
        except Exception as e: rep[name] = f'erro: {e}'      # one failed source never stops the others
    return rep

if __name__ == '__main__':
    c = db(sys.argv[1]); cmd = sys.argv[2]
    if cmd == 'run':
        a = sys.argv; g = lambda k, d: a[a.index(k) + 1] if k in a else d
        print(json.dumps(run(c, g('--country', 'gb'), g('--term', 'stand up comedy'), int(g('--feeds', 5)))))
    elif cmd == 'stats':
        print(c.execute("SELECT source, kind, count(*), sum(media_url IS NOT NULL), sum(transcript_url IS NOT NULL) FROM items GROUP BY 1,2").fetchall())
        print(c.execute("SELECT source, query, n_new, n_seen, secs FROM searches ORDER BY ts DESC LIMIT 12").fetchall())
    elif cmd == 'find':
        for r in c.execute("SELECT f.source, f.title, f.creator FROM fts f WHERE fts MATCH ? LIMIT 15", (sys.argv[3],)): print(r)
