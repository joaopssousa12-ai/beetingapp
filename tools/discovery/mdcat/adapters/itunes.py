"""iTunes Search + Lookup (public, no key): find podcasts by term or name, get feedUrl."""
import json, time, urllib.parse
from .. import db, net

NAME = 'itunes'
ISO = {'USA': 'US', 'GBR': 'GB', 'IRL': 'IE', 'AUS': 'AU', 'CAN': 'CA', 'US': 'US', 'GB': 'GB', 'IE': 'IE', 'AU': 'AU', 'CA': 'CA'}

def search(term, country='us', limit=25):
    q = urllib.parse.urlencode({'media': 'podcast', 'term': term, 'limit': limit, 'country': country})
    return json.loads(net.get('https://itunes.apple.com/search?' + q))['results']

def lookup(ids):
    out = []
    for i in range(0, len(ids), 150):
        out += json.loads(net.get('https://itunes.apple.com/lookup?id=' + ','.join(ids[i:i + 150])))['results']
    return out

def store(c, r, country=None, pillar=None, content_type='podcast'):
    rec = {'kind': 'podcast', 'title': r.get('collectionName'), 'creator': r.get('artistName'), 'page_url': r.get('collectionViewUrl'),
           'country': ISO.get((country or r.get('country') or '').upper(), (country or '').upper() or None), 'pillar': pillar, 'content_type': content_type,
           'metrics': {'episodes': r.get('trackCount'), 'genre': r.get('primaryGenreName'), 'genres': r.get('genres')},
           'published': r.get('releaseDate')}
    iid, new = db.upsert(c, rec, 'apple', str(r['collectionId']), 'podcast:apple:' + str(r['collectionId']))
    if r.get('feedUrl'):
        c.execute("INSERT OR IGNORE INTO feeds(show_id, feed_url) VALUES(?,?)", (iid, r['feedUrl']))
    return iid, new

def run(c, terms=(), country='us', **_):
    tot = {'found': 0, 'new': 0, 'errors': []}
    for t in terms:
        t0 = time.time()
        try:
            rows = search(t, country); new = sum(store(c, r, country)[1] for r in rows)
            db.log_run(c, NAME, t, len(rows), new, time.time() - t0); tot['found'] += len(rows); tot['new'] += new
        except Exception as e:
            db.log_run(c, NAME, t, 0, 0, time.time() - t0, False, str(e)[:200]); tot['errors'].append(str(e))
    return tot

def resolve_feeds(c):
    """Podcasts found via charts (no feedUrl yet) -> Lookup -> feeds table."""
    ids = [r[0] for r in c.execute("""SELECT a.source_id FROM aliases a JOIN items i ON i.id=a.item_id
           LEFT JOIN feeds f ON f.show_id=i.id WHERE a.source='apple' AND i.kind='podcast' AND f.feed_url IS NULL""")]
    n = 0
    for r in lookup(ids) if ids else []:
        if r.get('feedUrl'):
            iid = c.execute("SELECT item_id FROM aliases WHERE source='apple' AND source_id=?", (str(r['collectionId']),)).fetchone()[0]
            n += c.execute("INSERT OR IGNORE INTO feeds(show_id, feed_url) VALUES(?,?)", (iid, r['feedUrl'])).rowcount
    c.commit(); return n
