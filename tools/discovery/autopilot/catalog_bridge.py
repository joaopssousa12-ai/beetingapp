"""Catalog bridge (Ronda 8): connects the mdcat RSS/podcast catalog to the active discovery flow.

Before this module, `operate.py discover` read ONLY YouTube channel uploads: 0 of the ~105k catalog episodes and 0 of the
5,790 already-detected moments ever became a candidate. This is the missing link:

  1. triage   - cheap metadata pass over EVERY episode of the P2/P4 (and linked P1/P3) shows: title, description, guest,
                publisher transcript, already-detected moments. No audio work. Keeps the best K per show.
  2. link     - looks for the official VIDEO of each shortlisted episode, OFFICIAL CLIP PAGE first (moment already
                isolated, short -> 1080p via free import), then the full episode on the official channel
                (long -> 360p: reserve). Uses the uploads of the channels in sources_p24.json (1 unit/50 videos, cached),
                plus at most --max-search targeted searches inside the official channel for the top episodes.
  3. promote  - one candidate per (episode, official video) in `candidates` with item_id kept; episodes without
                video stay registered as rss_episode / NÃO PROCURADO and never block the rest.
Usage: catalog_bridge.py [--per-show 12] [--max-search 15] [--promote 60]   (needs YT_API_ENABLED=1, YT_API_STATE)"""
import sys, os, re, json, argparse, difflib, datetime as dt, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'yt_api'))
import engine_db as E

STORY4 = re.compile(r"\b(surviv\w*|escap\w*|kidnap\w*|prison|jail|inmate|cult|near[- ]death|coma|abduct\w*|heist|lottery|rescu\w*|plane crash|"
                    r"shark|attack\w*|lightning|undercover|spy|cia|fbi|whistleblow\w*|stranded|lost at sea|wrongly|death row|mafia|cartel|homeless|"
                    r"bankrupt|millionaire|billionaire|ufo|haunted|paranormal|myster\w*|disappear\w*|bizarre|incredible|unbelievable|extraordinary|"
                    r"true story|strangest|craziest|wildest|secret\w*|confess\w*|revealed?|never told|first time|dangerous|deadliest|addict\w*|"
                    r"overdose|everest|astronaut|navy seal|sniper|hostage|scam\w*|conman|fraud|weird\w*|shocking|insane)\b", re.I)
FUNNY2 = re.compile(r"\b(story|stories|wild|crazy|insane|hilarious|embarrass\w*|awkward|drunk|prank\w*|caught|fight|arrest\w*|worst|"
                    r"weirdest|disaster|chaos|banned|roast\w*|heckl\w*|cringe|mortif\w*|naked|accident\w*|went wrong|kicked out)\b", re.I)
BAD = re.compile(r"\b(trailer|teaser|bonus|rerun|re-?release|best of|compilation|q ?& ?a|live tour|ad[- ]free|patreon|preview|announcement|"
                 r"trump|biden|harris|election|politic\w*|gaza|israel|ukraine|abortion)\b", re.I)
GUEST = re.compile(r"(?:^|[|:–—-]\s*|\bwith |\bw/ |\bft\.? |\bfeat\.? |#\d+\s*[-:|]?\s*)([A-Z][a-zA-Z'.-]+(?: [A-Z][a-zA-Z'.-]+){1,2})")
STOP = {'The', 'A', 'An', 'My', 'Our', 'Your', 'This', 'That', 'Episode', 'Part', 'Live', 'Best', 'Most', 'How', 'Why', 'What', 'When', 'Who',
        'Fight', 'Introducing', 'Armchair', 'Bonus', 'Special', 'New', 'Inside', 'World', 'Dr'}
TAILW = {'Is', 'Are', 'Was', 'Loses', 'Explains', 'On', 'And', 'Gets', 'Has', 'Talks', 'Reveals', 'Shares', 'Tells', 'Breaks', 'Returns', 'Goes', 'In', 'At'}

def norm(s): return re.sub(r'[^a-z0-9 ]', ' ', (s or '').lower())
def sim(a, b): return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()

def guest_of(title, show_title, recurring=()):
    for m in GUEST.finditer(title or ''):
        w = m.group(1).strip().split()
        while w and w[-1] in TAILW: w.pop()
        if len(w) < 2 or w[0] in STOP: continue
        g = ' '.join(w[:2] if len(w) == 3 and w[2][0].isupper() and len(w[2]) < 3 else w)
        if norm(g) in norm(show_title) or g in recurring: continue      # hosts and recurring series labels are not guests
        return g
    return None

def _has_name(name, text):
    return all(re.search(r'\b' + re.escape(x) + r'\b', text, re.I) for x in (name.split()[0], name.split()[-1]))

def sources():
    return json.load(open(os.path.join(HERE, 'sources_p24.json')))['channels']

def triage(c, per_show=12):
    """Metadata-only pass over every episode of the linked shows. Returns (shortlist, stats)."""
    by_show = collections.defaultdict(list)
    for s in sources():
        if s.get('show_id'): by_show[s['show_id']].append(s)
    mom = dict(c.execute("SELECT item_id, max(score) FROM moments GROUP BY item_id").fetchall())
    tx = {r[0] for r in c.execute("SELECT item_id FROM transcripts")}
    short, stats = [], {'shows': 0, 'episodes_scanned': 0, 'with_signal': 0}
    for sid, chans in by_show.items():
        show = c.execute("SELECT title, pillar, country FROM items WHERE id=?", (sid,)).fetchone()
        if not show: continue
        stats['shows'] += 1; pil = chans[0]['pillar']; scored = []
        eps = c.execute("SELECT id, title, description, published, duration_s FROM items WHERE show_id=? AND kind='episode'", (sid,)).fetchall()
        cnt = collections.Counter(g for g in (guest_of(e['title'], show['title']) for e in eps) if g)
        recurring = {g for g, n in cnt.items() if n >= 4}                 # hosts / recurring labels ("Bobby Lee", "Fight Companion")
        for it in eps:
            stats['episodes_scanned'] += 1
            text = (it['title'] or '') + ' ' + (it['description'] or '')[:1500]
            if BAD.search(it['title'] or ''): continue
            s4 = len(set(m.lower() for m in STORY4.findall(text))); s2 = len(set(m.lower() for m in FUNNY2.findall(text)))
            g = guest_of(it['title'], show['title'], recurring)
            sc = (1.6 * s4 + 0.6 * s2) if pil == '4' else (1.2 * s2 + 0.8 * s4)
            sc += 1.5 if g else 0
            sc += 2.0 * (mom.get(it['id']) or 0) + (1.0 if it['id'] in tx else 0)
            if (it['duration_s'] or 0) and it['duration_s'] < 600: sc -= 1          # minisodes / promos
            if sc <= 1.5: continue
            stats['with_signal'] += 1
            scored.append({'item_id': it['id'], 'show_id': sid, 'show': show['title'], 'pillar': pil, 'country': chans[0]['country'],
                           'series': chans[0]['series'], 'title': it['title'], 'guest': g, 'published': it['published'],
                           'duration': it['duration_s'], 'triage': round(sc, 2), 'story_hits': s4, 'fun_hits': s2,
                           'moments': mom.get(it['id']), 'transcript': it['id'] in tx, 'channels': [x['handle'] for x in chans]})
        scored.sort(key=lambda r: -r['triage']); short += scored[:per_show]
    return short, stats

def _uploads(cl, y, handle, n=300):
    ids = y.channel_uploads(cl, handle, max_items=n); asp = {}
    for k in range(0, len(ids), 50):            # aspect before import (vertical Shorts carry burned-in captions)
        for it in cl.call('videos', {'part': 'player', 'id': ','.join(ids[k:k + 50]), 'maxWidth': 480}).get('items', []):
            pl = it.get('player', {}); w, h = int(pl.get('embedWidth') or 0), int(pl.get('embedHeight') or 0)
            asp[it['id']] = (w / h) if h else None
    return [{'id': v['id'], 'title': v['snippet']['title'], 'published': v['snippet']['publishedAt'][:10],
             'dur': y.iso_dur(v['contentDetails'].get('duration')) or 0, 'views': int(v['statistics'].get('viewCount', 0) or 0),
             'handle': handle, 'horizontal': bool(asp.get(v['id']) and asp[v['id']] > 1.2)} for v in y.video_details(cl, ids)]

def _days(a, b):
    try: return (dt.date.fromisoformat(b[:10]) - dt.date.fromisoformat(a[:10])).days
    except Exception: return None

def match(ep, vids):
    """Best official video for an episode. Clip (guest named in title, published 0..180 days after) beats full episode."""
    best = None
    for v in vids:
        if v.get('horizontal') is False: continue
        if BAD.search(v['title']) or re.search(r'\b(introducing|trailer)\b', v['title'], re.I): continue
        d = _days(ep['published'], v['published']); g = ep['guest']
        gl = bool(g) and _has_name(g, v['title'])
        full = ep['duration'] and v['dur'] and abs(v['dur'] - ep['duration']) <= max(240, 0.12 * ep['duration'])
        ts = sim(re.sub(r'^\W*#?\d+\W*', '', ep['title']), v['title'])
        if gl and v['dur'] <= 900 and d is not None and -7 <= d <= 180: kind, sc = 'clip_oficial', 0.75 + 0.2 * (d <= 30) + min(v['views'], 2e6) / 2e7
        elif full and d is not None and abs(d) <= 4 and (gl or ts > 0.55): kind, sc = 'episodio_completo', 0.7 + 0.2 * ts
        elif ts > 0.72 and d is not None and abs(d) <= 30: kind, sc = ('clip_oficial' if v['dur'] <= 900 else 'episodio_completo'), 0.6 + 0.3 * ts
        else: continue
        if not best or sc > best[1]: best = (v, sc, kind)
    return best

def link(c, short, max_search=15):
    import yt_api_search as y
    cl = y.Client(); cache, out, searches = {}, [], 0
    for ep in sorted(short, key=lambda r: -r['triage']):
        vids = []
        for h in ep['channels']:
            if h not in cache:
                try: cache[h] = _uploads(cl, y, h)
                except Exception as e: cache[h] = []; print('  canal', h, 'falhou:', str(e)[:60])
            vids += cache[h]
        m = match(ep, vids)
        if not m and ep['guest'] and searches < max_search:          # targeted search INSIDE the official channel (search bucket)
            for h in ep['channels']:
                try:
                    chid = cl.call('channels', {'part': 'id', 'forHandle': h.lstrip('@')})['items'][0]['id']
                    ids = y.search_ids(cl, ep['guest'], channel_id=chid)[:10]; searches += 1
                    extra = [{'id': v['id'], 'title': v['snippet']['title'], 'published': v['snippet']['publishedAt'][:10],
                              'dur': y.iso_dur(v['contentDetails'].get('duration')) or 0, 'views': int(v['statistics'].get('viewCount', 0) or 0), 'handle': h, 'horizontal': None}
                             for v in y.video_details(cl, ids)]
                    m = match(ep, extra)
                    if m: break
                except y.QuotaGuard: searches = max_search; break
                except Exception as e: print('  pesquisa', h, ep['guest'], 'falhou:', str(e)[:60])
        out.append(dict(ep, video=m[0] if m else None, match_score=round(m[1], 2) if m else None, match_kind=m[2] if m else None))
    return out, searches, y.quota_used_today()

def promote(c, linked, limit=60):
    n_new = 0
    for ep in sorted(linked, key=lambda r: (r['video'] is None, -(r['triage'] or 0)))[:limit]:
        v = ep['video']
        sig = {'triage': ep['triage'], 'story_hits': ep['story_hits'], 'fun_hits': ep['fun_hits'], 'moments': ep['moments'],
               'transcript': ep['transcript'], 'episode_title': ep['title'], 'match': ep['match_kind'], 'match_score': ep['match_score']}
        base = {'item_id': ep['item_id'], 'programme': ep['show'], 'episode': ep['title'][:200], 'person': ep['guest'], 'country': ep['country'],
                'pillar': ep['pillar'], 'series': ep['series'], 'published': ep['published'], 'signals': sig}
        if v:
            rec = dict(base, source_kind='rss→' + ep['match_kind'], source_ref='yt:' + v['id'], video_id=v['id'], channel=v['handle'],
                       title=v['title'], url='https://www.youtube.com/watch?v=' + v['id'], orig_duration=v['dur'], seg_start=0.0, seg_end=float(v['dur']),
                       acquisition_state='VÍDEO IDENTIFICADO')
            c.execute("""INSERT OR REPLACE INTO video_links(item_id, platform, video_id, url, channel, channel_official, title, duration_s, delta_s,
                         match_score, method, availability, access_method, file_status, checked_at) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                      (ep['item_id'], 'youtube', v['id'], rec['url'], v['handle'], 1, v['title'], v['dur'], None, ep['match_score'],
                       'r8:bridge:' + ep['match_kind'], 'publico (API)', 'import vidIQ / Drive', 'sem ficheiro', E.now()))
        else:
            rec = dict(base, source_kind='rss_episode', source_ref='rss:%d' % ep['item_id'], title=ep['title'], orig_duration=ep['duration'],
                       seg_start=0.0, seg_end=float(ep['duration'] or 0), notes='sem vídeo oficial encontrado: fica registado, não bloqueia')
        cid, new = E.upsert(c, rec); n_new += new
    c.commit(); return n_new

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--per-show', type=int, default=12); ap.add_argument('--max-search', type=int, default=15)
    ap.add_argument('--promote', type=int, default=60); a = ap.parse_args()
    c = E.conn(); short, st = triage(c, a.per_show)
    print('triagem:', st, '| shortlist', len(short), collections.Counter(r['pillar'] for r in short))
    linked, ns, q = link(c, short, a.max_search)
    ok = [r for r in linked if r['video']]
    print('com vídeo oficial:', len(ok), collections.Counter((r['pillar'], r['match_kind']) for r in ok), '| pesquisas', ns, '| quota', q)
    for r in sorted(ok, key=lambda r: -r['triage'])[:40]:
        print(f"  P{r['pillar']} {r['triage']:5.1f} {r['match_kind'][:8]} {r['video']['dur']:>5}s | {r['show'][:24]} | {r['title'][:55]} -> {r['video']['title'][:60]}")
    print('novos candidatos:', promote(c, linked, a.promote))
    json.dump(linked, open(os.path.join(os.environ.get('MD_ROOT', '.'), 'bridge_last.json'), 'w'), ensure_ascii=False, default=str)
