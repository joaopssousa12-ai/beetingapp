"""YouTube: metadata ONLY (the API never provides video files).

Two backends, chosen automatically:
  api      — YouTube Data API v3 (official). Used only when YT_API_ENABLED=1, i.e. once a valid key exists
             (env YT_API_KEY, or a network secret injected by the proxy into the X-Goog-Api-Key header).
             Reuses tools/yt_api/yt_api_search.py (quota ledger + caps).
  fallback — the CURRENT system (public results page, same logic as ytsearch_rel.py). Kept as fallback until
             the API is validated with a real key. If YouTube shows a verification page, it fails: we never get around it.

Functions: search(q) · details(ids) (duration, description, metrics) · chapters(description) ·
           timestamp_comments(video_id) (API only) · find_twin(c, episode_id) (video version of an RSS episode).
"""
import difflib, json, os, re, subprocess, sys, time, urllib.parse
from .. import db, net

NAME = 'youtube'
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, '..', '..', '..', 'yt_api')))
API_ON = os.environ.get('YT_API_ENABLED') == '1'

# ---------------- backends ----------------
def _api():
    import yt_api_search as y
    return y, y.Client()

def _fallback_search(q, sp=''):
    """Current system: public results page. Returns [{id,title,channel,views_text,age_text,duration_s}]."""
    h = net.get('https://www.youtube.com/results?' + urllib.parse.urlencode({'search_query': q}) + sp,
                headers={'Accept-Language': 'en-US'}).decode('utf8', 'ignore')
    m = re.search(r'var ytInitialData = (\{.*?\});</script>', h)
    if not m: raise net.Blocked('results page without data (possible verification) — not bypassed')
    out = []
    def walk(o):
        if isinstance(o, dict):
            if 'videoRenderer' in o:
                v = o['videoRenderer']; g = lambda k: (v.get(k, {}).get('simpleText') or ''.join(r.get('text', '') for r in v.get(k, {}).get('runs', [])))
                out.append({'id': v['videoId'], 'title': g('title'), 'channel': g('ownerText'), 'views_text': g('viewCountText'),
                            'age_text': g('publishedTimeText'), 'duration_s': _hms(g('lengthText'))})
            for x in o.values(): walk(x)
        elif isinstance(o, list):
            for x in o: walk(x)
    walk(json.loads(m.group(1))); return out

def _hms(s):
    try: return sum(int(x) * 60 ** i for i, x in enumerate(reversed(s.split(':')))) if s else None
    except ValueError: return None

def search(q, channel_id=None, max_results=15):
    if API_ON:
        y, cl = _api()
        ids = y.search_ids(cl, q, channel_id=channel_id)[:max_results]
        return [{'id': v['id'], 'title': v['snippet']['title'], 'channel': v['snippet']['channelTitle'],
                 'channel_id': v['snippet']['channelId'], 'duration_s': y.iso_dur(v['contentDetails']['duration']),
                 'views': int(v.get('statistics', {}).get('viewCount', 0)), 'published': v['snippet']['publishedAt'],
                 'description': v['snippet'].get('description', ''), 'backend': 'api'} for v in y.video_details(cl, ids)]
    return [dict(r, backend='fallback') for r in _fallback_search(q)[:max_results]]

# ---------------- chapters and comments ----------------
TS = re.compile(r'(?<![\d:])(\d{1,2}:)?\d{1,2}:\d{2}(?![\d:])')

def chapters(description):
    """'00:00 Intro' lines in the description -> [(seconds, label)] (needs ≥3 lines starting at 0:00)."""
    out = []
    for line in (description or '').splitlines():
        m = re.match(r'\s*((?:\d{1,2}:)?\d{1,2}:\d{2})\s*[-–—:|]?\s*(.+)', line)
        if m: out.append((_hms(m.group(1)), m.group(2).strip()[:120]))
    return out if len(out) >= 3 and out[0][0] == 0 else []

def timestamp_comments(video_id, pages=1, include_owner=False):
    """API only (commentThreads.list, 1 unit/page): comments with timestamps = moments the audience liked."""
    if not API_ON: return {'status': 'requires API key', 'items': []}
    y, cl = _api(); y.COST.setdefault('commentThreads', ('general', 1)); out, tok = [], None
    for _ in range(pages):
        p = {'part': 'snippet', 'videoId': video_id, 'maxResults': 100, 'order': 'relevance', 'textFormat': 'plainText'}
        if tok: p['pageToken'] = tok
        b = cl.call('commentThreads', p)
        for t in b.get('items', []):
            s = t['snippet']['topLevelComment']['snippet']; txt = s.get('textDisplay', '')
            # the channel's own (usually pinned) comment lists its chapters/promo -> not an audience signal
            owner = bool((s.get('authorChannelId') or {}).get('value')) and s['authorChannelId']['value'] == t['snippet'].get('channelId')
            if owner and not include_owner: continue
            for m in TS.finditer(txt):
                out.append({'t': _hms(m.group(0)), 'likes': s.get('likeCount', 0), 'text': txt[:300], 'owner': owner})
        tok = b.get('nextPageToken')
        if not tok: break
    return {'status': 'ok', 'items': sorted(out, key=lambda x: -x['likes'])}

# ---------------- video twin of an episode ----------------
def _sim(a, b):
    A, B = set(db.norm(a).split()), set(db.norm(b).split())
    if not A or not B: return 0.0
    return max(len(A & B) / min(len(A), len(B)) * 0.6 + difflib.SequenceMatcher(None, db.norm(a), db.norm(b)).ratio() * 0.4, 0)

def find_twin(c, episode_id, min_score=0.62):
    e = c.execute("SELECT i.*, s.title AS show_title, s.creator AS show_creator FROM items i LEFT JOIN items s ON s.id=i.show_id WHERE i.id=?",
                  (episode_id,)).fetchone()
    title = re.sub(r'\s*[|\-–]\s*(episode|ep)\s*\d+.*$', '', e['title'] or '', flags=re.I)
    q = f"{e['show_title'] or e['creator'] or ''} {title}"[:150]
    t0 = time.time()
    try: res = search(q)
    except Exception as ex:
        db.log_run(c, 'youtube_twin', q, 0, 0, time.time() - t0, False, str(ex)[:200]); return None
    best = None
    for r in res:
        s = _sim(title, r['title'])
        ch = max(_sim(e['show_title'] or '', r['channel']), _sim(e['show_creator'] or '', r['channel']))
        d = (r['duration_s'] - e['duration_s']) if (r.get('duration_s') and e['duration_s']) else None
        dur_ok = d is None or abs(d) <= max(90, 0.12 * (e['duration_s'] or 0))
        score = s * 0.7 + ch * 0.3 - (0 if dur_ok else 0.25)
        if not best or score > best[0]: best = (score, r, d, ch)
    db.log_run(c, 'youtube_twin', q, len(res), 0, time.time() - t0)
    if not best or best[0] < min_score: return {'match': None, 'best_score': round(best[0], 2) if best else 0, 'query': q}
    score, r, d, ch = best
    avail = 'desconhecido'
    try:
        net.get('https://www.youtube.com/oembed?' + urllib.parse.urlencode({'url': 'https://www.youtube.com/watch?v=' + r['id'], 'format': 'json'}), tries=1)
        avail = 'publico'
    except Exception: avail = 'indisponivel ou restrito'
    c.execute("""INSERT OR REPLACE INTO video_links(item_id, platform, video_id, url, channel, channel_official, title, duration_s,
                 delta_s, match_score, method, availability, access_method, file_status, checked_at)
                 VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
              (episode_id, 'youtube', r['id'], 'https://www.youtube.com/watch?v=' + r['id'], r['channel'], int(ch >= 0.6), r['title'],
               r.get('duration_s'), d, round(score, 3), r['backend'], avail,
               'nenhum automático: metadados apenas. Possível: import vidIQ (técnico, direitos por verificar), ficheiro do titular (Drive) ou campanha',
               'sem ficheiro', db.now()))
    c.commit()
    return {'match': r['id'], 'score': round(score, 2), 'delta_s': d, 'official_guess': ch >= 0.6, 'availability': avail}

def run(c, terms=(), **_):
    """Video search -> catalogue (kind=video). Metadata only."""
    tot = {'found': 0, 'new': 0, 'errors': []}
    for t in terms:
        t0 = time.time()
        try:
            rows = search(t); new = 0
            for r in rows:
                _, n = db.upsert(c, {'kind': 'video', 'title': r['title'], 'creator': r['channel'], 'duration_s': r.get('duration_s'),
                                     'page_url': 'https://www.youtube.com/watch?v=' + r['id'], 'content_type': 'video',
                                     'description': r.get('description'), 'metrics': {k: r.get(k) for k in ('views', 'views_text', 'age_text') if r.get(k)}},
                                 'youtube', r['id'], 'youtube:' + r['id'])
                new += n
            db.log_run(c, NAME + ':' + rows[0]['backend'] if rows else NAME, t, len(rows), new, time.time() - t0)
            tot['found'] += len(rows); tot['new'] += new
        except Exception as e:
            db.log_run(c, NAME, t, 0, 0, time.time() - t0, False, str(e)[:200]); tot['errors'].append(str(e))
    return tot

# ======================= Phase 3 (prepared 29/11): twin v2 + official channel =======================
def _age_to_days(s):
    """'3 weeks ago' -> ~21 (fallback, approximate)."""
    m = re.search(r'(\d+)\s+(second|minute|hour|day|week|month|year)', s or '')
    if not m: return None
    k = {'second': 0, 'minute': 0, 'hour': 0, 'day': 1, 'week': 7, 'month': 30, 'year': 365}[m.group(2)]
    return int(m.group(1)) * k

def channel_uploads(handle, max_items=200):
    """API only: official channel uploads (channels.list forHandle + playlistItems.list). 1 unit per call."""
    if not API_ON: return {'status': 'requires API key', 'items': []}
    y, cl = _api(); ids = y.channel_uploads(cl, handle, max_items)
    vids = y.video_details(cl, ids)
    return {'status': 'ok', 'items': [{'id': v['id'], 'title': v['snippet']['title'], 'channel': v['snippet']['channelTitle'],
            'published': v['snippet']['publishedAt'][:10], 'duration_s': y.iso_dur(v['contentDetails']['duration']),
            'description': v['snippet'].get('description', ''), 'backend': 'api'} for v in vids]}

GUEST_RX = re.compile(r"(?:^|[|:–-]\s*|with |w/ |feat\.? )([A-Z][a-z'.-]+(?: [A-Z][a-z'.-]+){1,2})")

def find_twin_v2(c, episode_id, official_handle=None, min_score=0.62):
    """Video version of an RSS episode. Signals: title, GUEST, show/official channel, DATE, DURATION (tolerates
    edited versions). Several queries (show+title, show+guest, official channel). Records the score breakdown."""
    e = c.execute("SELECT i.*, s.title AS show_title, s.creator AS show_creator FROM items i LEFT JOIN items s ON s.id=i.show_id WHERE i.id=?",
                  (episode_id,)).fetchone()
    title = re.sub(r'^\s*(#?\d+\s*[-:|]\s*|S\d+\s*E?P?\d+\s*[:|-]\s*|Ep(isode)?\.?\s*\d+\s*[:|-]\s*)', '', e['title'] or '', flags=re.I)
    title = re.sub(r'\s*[|\-–]\s*(episode|ep)\s*\d+.*$', '', title, flags=re.I).strip()
    m_pre = re.match(r'^([^:|]{3,40})[:|]\s*(.+)$', title)
    if m_pre and e['show_id'] and c.execute("SELECT count(*) FROM items WHERE show_id=? AND title LIKE ?",
                                            (e['show_id'], m_pre.group(1).strip() + '%')).fetchone()[0] >= 4:
        series_label, title = m_pre.group(1).strip(), m_pre.group(2).strip()   # recurring series: compare only the specific part
    g = GUEST_RX.search(e['title'] or ''); guest = g.group(1) if g else None
    if guest and guest.split()[0] in ('The', 'A', 'An', 'My', 'Our', 'Your', 'This', 'That', 'Grand', 'Most'): guest = None
    if guest and e['show_id']:   # recurring series label ("Armchair Anonymous") is not a guest
        n_rep = c.execute("SELECT count(*) FROM items WHERE show_id=? AND title LIKE ?", (e['show_id'], f'%{guest}%')).fetchone()[0]
        if n_rep >= 4 or db.norm(guest) in db.norm(e['show_title'] or ''): guest = None
    show = e['show_title'] or e['creator'] or ''
    queries = [f'{show} {title}'[:150]] + ([f'{show} {guest}'] if guest else []) + [title[:120]]
    cands = {}
    t0 = time.time()
    if official_handle and API_ON:
        for r in channel_uploads(official_handle).get('items', []): cands[r['id']] = dict(r, via='official_channel')
    for q in queries:
        try:
            for r in search(q): cands.setdefault(r['id'], dict(r, via=q))
        except Exception as ex:
            db.log_run(c, 'youtube_twin_v2', q, 0, 0, time.time() - t0, False, str(ex)[:200])
    ep_date = e['published']; scored = []
    for r in cands.values():
        st = max(_sim(title, r['title']), difflib.SequenceMatcher(None, db.norm(title).replace(' ', ''),
                 db.norm(r['title']).replace(' ', '')[:len(db.norm(title).replace(' ', '')) + 10]).ratio()); sc_show = max(_sim(show, r.get('channel', '')), _sim(e['show_creator'] or '', r.get('channel', '')))
        sg = 1.0 if guest and db.norm(guest) in db.norm(r['title']) else 0.0
        d = (r['duration_s'] - e['duration_s']) if (r.get('duration_s') and e['duration_s']) else None
        ratio = (r['duration_s'] / e['duration_s']) if d is not None and e['duration_s'] else None
        dur = 1.0 if d is not None and abs(d) <= max(120, 0.08 * e['duration_s']) else (0.5 if ratio and 0.6 <= ratio <= 1.3 else 0.0)
        days = None
        if ep_date and r.get('published'): days = abs((time.mktime(time.strptime(r['published'][:10], '%Y-%m-%d')) - time.mktime(time.strptime(ep_date, '%Y-%m-%d'))) / 86400)
        elif ep_date and r.get('age_text'):
            ad = _age_to_days(r['age_text']); ep_age = (time.time() - time.mktime(time.strptime(ep_date, '%Y-%m-%d'))) / 86400
            days = abs(ad - ep_age) if ad is not None else None
        sd = 1.0 if days is not None and days <= 3 else (0.5 if days is not None and days <= 21 else 0.0)
        score = 0.40 * max(st, sg) + 0.20 * sc_show + 0.15 * sg + 0.15 * dur + 0.10 * sd
        na = re.findall(r'\b(?:episode|ep|part|pt)\.?\s*(\d+)', e['title'] or '', re.I)
        nb = re.findall(r'\b(?:episode|ep|part|pt)\.?\s*(\d+)', r['title'] or '', re.I)
        if na and nb and na[-1] != nb[-1]: score = min(score, 0.5)   # "Episode 1" != "Episode 4"
        if sc_show < 0.4 and r.get('via') != 'official_channel':
            score = min(score, 0.55)      # channel unrelated to the show -> not trusted (even with a "guest")
        kind = 'episodio_completo' if dur == 1.0 else ('versao_editada' if dur == 0.5 else ('clip' if (r.get('duration_s') or 0) < 0.5 * (e['duration_s'] or 1) else 'desconhecido'))
        if kind == 'clip' and not sg: score = min(score, 0.55)   # a short clip only counts with the guest's name (e.g. gaming channel 'Moth' != The Moth)
        scored.append((score, r, d, sc_show, {'title': round(st, 2), 'guest': sg, 'channel': round(sc_show, 2), 'duration': dur, 'date': sd, 'days': days, 'type': kind}))
    scored.sort(key=lambda x: -x[0])
    db.log_run(c, 'youtube_twin_v2', queries[0], len(cands), 0, time.time() - t0)
    if not scored or scored[0][0] < min_score:
        return {'match': None, 'best': round(scored[0][0], 2) if scored else 0, 'n_candidates': len(cands), 'guest': guest}
    score, r, d, ch, br = scored[0]
    avail = 'desconhecido'
    try:
        net.get('https://www.youtube.com/oembed?' + urllib.parse.urlencode({'url': 'https://www.youtube.com/watch?v=' + r['id'], 'format': 'json'}), tries=1); avail = 'publico'
    except Exception: avail = 'indisponivel ou restrito'
    c.execute("""INSERT OR REPLACE INTO video_links(item_id, platform, video_id, url, channel, channel_official, title, duration_s,
                 delta_s, match_score, method, availability, access_method, file_status, checked_at) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
              (episode_id, 'youtube', r['id'], 'https://www.youtube.com/watch?v=' + r['id'], r.get('channel'), int(ch >= 0.6 or r.get('via') == 'official_channel'),
               r['title'], r.get('duration_s'), d, round(score, 3), f"v2:{r.get('backend')}:{br['type']}", avail,
               'metadados apenas — ficheiro por via autorizada (ver acquisition)', 'sem ficheiro', db.now()))
    c.commit()
    return {'match': r['id'], 'title': r['title'][:80], 'channel': r.get('channel'), 'score': round(score, 2), 'delta_s': d, 'breakdown': br,
            'availability': avail, 'n_candidates': len(cands), 'guest': guest}
