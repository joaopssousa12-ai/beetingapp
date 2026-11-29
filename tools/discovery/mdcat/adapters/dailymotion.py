"""Dailymotion public API (no key): metadata only — no file access."""
import json, time, urllib.parse
from .. import db, net

NAME = 'dailymotion'

def run(c, terms=('stand up comedy', 'crowd work', 'comedy podcast'), limit=30, language='en', **_):
    tot = {'found': 0, 'new': 0, 'errors': []}
    for t in terms:
        t0 = time.time()
        try:
            q = {'search': t, 'fields': 'id,title,owner.screenname,duration,views_total,created_time,url,language,description',
                 'limit': limit, 'sort': 'relevance'}
            if language: q['languages'] = language
            rows = json.loads(net.get('https://api.dailymotion.com/videos?' + urllib.parse.urlencode(q)))['list']; new = 0
            for v in rows:
                rec = {'kind': 'video', 'title': v['title'], 'creator': v.get('owner.screenname'), 'duration_s': v.get('duration'),
                       'published': time.strftime('%Y-%m-%d', time.gmtime(v['created_time'])), 'page_url': v.get('url'),
                       'language': v.get('language'), 'description': (v.get('description') or '')[:2000], 'content_type': 'video',
                       'metrics': {'views': v.get('views_total')}}
                _, n = db.upsert(c, rec, NAME, v['id'], 'dailymotion:' + v['id']); new += n
            db.log_run(c, NAME, t, len(rows), new, time.time() - t0); tot['found'] += len(rows); tot['new'] += new
        except Exception as e:
            db.log_run(c, NAME, t, 0, 0, time.time() - t0, False, str(e)[:200]); tot['errors'].append(str(e))
    return tot
