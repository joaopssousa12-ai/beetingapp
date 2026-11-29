"""Public podcast RSS feeds: episodes, audio enclosure (official file distribution), publisher transcripts
(podcast:transcript). Episode dedup: GUID alias + canonical (show + normalised title + date)."""
import email.utils, time, xml.etree.ElementTree as ET
from .. import db, net

NAME = 'rss'
NS = {'itunes': 'http://www.itunes.com/dtds/podcast-1.0.dtd', 'podcast': 'https://podcastindex.org/namespace/1.0',
      'content': 'http://purl.org/rss/1.0/modules/content/'}
TX_PREF = ['application/x-subrip', 'text/vtt', 'application/json', 'text/html', 'text/plain']

def _dur(s):
    try: return sum(int(float(x)) * 60 ** i for i, x in enumerate(reversed((s or '').split(':')))) or None
    except ValueError: return None

def _date(s):
    try: return email.utils.parsedate_to_datetime(s).strftime('%Y-%m-%d')
    except Exception: return None

def parse(xml):
    ch = ET.fromstring(xml).find('channel')
    show = {'title': ch.findtext('title'), 'language': (ch.findtext('language') or '')[:5] or None,
            'description': (ch.findtext('description') or '')[:2000], 'author': ch.findtext('itunes:author', namespaces=NS)}
    eps = []
    for it in ch.findall('item'):
        e = it.find('enclosure')
        trs = it.findall('podcast:transcript', NS)
        trs.sort(key=lambda t: TX_PREF.index(t.get('type')) if t.get('type') in TX_PREF else 9)
        eps.append({'guid': (it.findtext('guid') or (e.get('url') if e is not None else '') or it.findtext('title') or '')[:300],
                    'title': it.findtext('title'), 'date': _date(it.findtext('pubDate')),
                    'duration_s': _dur(it.findtext('itunes:duration', namespaces=NS)), 'page_url': it.findtext('link'),
                    'media_url': e.get('url') if e is not None else None, 'media_type': e.get('type') if e is not None else None,
                    'transcript_url': trs[0].get('url') if trs else None, 'transcript_type': trs[0].get('type') if trs else None,
                    'description': (it.findtext('description') or it.findtext('itunes:summary', namespaces=NS) or '')[:3000]})
    return show, eps

def ingest(c, show_id, feed_url, max_items=None):
    t0 = time.time()
    try:
        show, eps = parse(net.get(feed_url))
    except Exception as e:
        c.execute("UPDATE feeds SET last_fetch=?, ok=0, error=? WHERE show_id=?", (db.now(), str(e)[:200], show_id))
        db.log_run(c, NAME, feed_url, 0, 0, time.time() - t0, False, str(e)[:200]); return 0, 0
    srow = c.execute("SELECT title, country, pillar FROM items WHERE id=?", (show_id,)).fetchone()
    stitle = srow['title'] or show['title']
    c.execute("UPDATE items SET language=COALESCE(language, ?), description=COALESCE(description, ?) WHERE id=?",
              (show['language'], show['description'], show_id))
    new = 0
    for ep in eps[:max_items]:
        rec = {'kind': 'episode', 'show_id': show_id, 'title': ep['title'], 'creator': stitle, 'country': srow['country'],
               'pillar': srow['pillar'], 'content_type': 'podcast_episode', 'published': ep['date'], 'duration_s': ep['duration_s'],
               'page_url': ep['page_url'], 'media_url': ep['media_url'], 'media_type': ep['media_type'],
               'transcript_url': ep['transcript_url'], 'language': show['language'], 'description': ep['description'],
               'metrics': {'transcript_type': ep['transcript_type']} if ep['transcript_type'] else None}
        _, n = db.upsert(c, rec, 'rss:' + str(show_id), ep['guid'], db.key('ep', stitle, ep['title'], ep['date']))
        new += n
    c.execute("UPDATE feeds SET last_fetch=?, n_items=?, ok=1, error=NULL WHERE show_id=?", (db.now(), len(eps), show_id))
    db.log_run(c, NAME, feed_url, len(eps), new, time.time() - t0)
    return len(eps), new

def run(c, max_feeds=None, max_items=None, only_new=False, **_):
    q = "SELECT show_id, feed_url FROM feeds" + (" WHERE last_fetch IS NULL" if only_new else "")
    tot = {'found': 0, 'new': 0, 'feeds': 0, 'errors': 0}
    for sid, url in c.execute(q).fetchall()[:max_feeds]:
        f, n = ingest(c, sid, url, max_items); tot['found'] += f; tot['new'] += n; tot['feeds'] += 1; tot['errors'] += (f == 0)
    return tot
