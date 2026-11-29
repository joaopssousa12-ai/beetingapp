"""Wikimedia Commons: videos with free licences (licence read per file). File + licence = the only route
tested where access and reuse permission come together (attribution required). Licence is stored, but
rights_status stays 'DIREITOS POR VERIFICAR' until a person confirms the uploader had the right to license it."""
import json, time, urllib.parse
from .. import db, net

NAME = 'commons'

def run(c, terms=('stand-up comedy', 'comedy sketch', 'comedian'), limit=30, **_):
    tot = {'found': 0, 'new': 0, 'errors': []}
    for t in terms:
        t0 = time.time()
        try:
            d = json.loads(net.get('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({
                'action': 'query', 'generator': 'search', 'gsrsearch': t + ' filetype:video', 'gsrnamespace': 6,
                'gsrlimit': limit, 'prop': 'imageinfo', 'iiprop': 'url|size|extmetadata', 'format': 'json'})))
            pages = list(d.get('query', {}).get('pages', {}).values()); new = 0
            for p in pages:
                ii = (p.get('imageinfo') or [{}])[0]; m = ii.get('extmetadata', {})
                g = lambda k: (m.get(k, {}).get('value') or '')
                rec = {'kind': 'video', 'title': p['title'][5:], 'creator': g('Artist')[:300], 'page_url': ii.get('descriptionurl'),
                       'media_url': ii.get('url'), 'media_type': 'video/' + p['title'].rsplit('.', 1)[-1].lower(),
                       'licence': g('LicenseShortName'), 'duration_s': int(float(ii.get('duration') or 0)) or None,
                       'description': g('ImageDescription')[:2000], 'content_type': 'video_cc',
                       'metrics': {'w': ii.get('width'), 'h': ii.get('height'), 'bytes': ii.get('size')}}
                _, n = db.upsert(c, rec, NAME, p['title'], 'commons:' + p['title']); new += n
            db.log_run(c, NAME, t, len(pages), new, time.time() - t0); tot['found'] += len(pages); tot['new'] += new
            time.sleep(1.5)  # Commons returns 429 on bursts
        except Exception as e:
            db.log_run(c, NAME, t, 0, 0, time.time() - t0, False, str(e)[:200]); tot['errors'].append(str(e))
    return tot
