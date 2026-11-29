"""Apple Podcasts top charts (public JSON, no key). Comedy filter optional."""
import json, time
from .. import db, net

NAME = 'apple_charts'
COUNTRIES = ['us', 'gb', 'ie', 'au', 'ca']

def fetch(country, genre_filter=('Comedy',)):
    d = json.loads(net.get(f'https://rss.marketingtools.apple.com/api/v2/{country}/podcasts/top/50/podcasts.json'))['feed']['results']
    out = []
    for rank, r in enumerate(d, 1):
        genres = [g.get('name') for g in r.get('genres', [])]
        if genre_filter and not set(genres) & set(genre_filter): continue
        out.append({'apple_id': r['id'], 'title': r['name'], 'creator': r.get('artistName'), 'page_url': r.get('url'),
                    'country': country.upper(), 'metrics': {'chart': country, 'rank': rank, 'genres': genres}})
    return out

def run(c, countries=COUNTRIES, genre_filter=('Comedy',), **_):
    tot = {'found': 0, 'new': 0, 'errors': []}
    for cc in countries:
        t0 = time.time()
        try:
            rows = fetch(cc, genre_filter); new = 0
            for r in rows:
                _, n = db.upsert(c, {'kind': 'podcast', 'title': r['title'], 'creator': r['creator'], 'page_url': r['page_url'],
                                     'country': r['country'], 'content_type': 'podcast', 'metrics': r['metrics']},
                                 'apple', r['apple_id'], 'podcast:apple:' + r['apple_id'])
                new += n
            db.log_run(c, NAME, cc, len(rows), new, time.time() - t0); tot['found'] += len(rows); tot['new'] += new
        except Exception as e:
            db.log_run(c, NAME, cc, 0, 0, time.time() - t0, False, str(e)[:200]); tot['errors'].append(f'{cc}: {e}')
    return tot
