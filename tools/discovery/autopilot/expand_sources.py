"""Automatic source expansion (Ronda 7): finds NEW official channels by category/country so discovery is not tied to a fixed list.
search.list (type=channel, 1 unit of the search bucket each) -> channels.list (country, subscribers, uploads) -> keep channels with
>= MIN_SUBS subscribers that are not music/news/kids, add them to sources_auto.json with status 'probation'.
A probation source graduates or is dropped by results (metrics.learn / editorial verdicts), never by hand-edited lists.
Usage: expand_sources.py [--max-searches 8]"""
import sys, os, json, re, argparse
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..', 'yt_api'))
import yt_api_search as y
QUERIES = [('stand up comedy crowd work', 'GB', '1'), ('stand up comedy special clips', 'US', '1'), ('comedy podcast clips', 'GB', '2'),
           ('comedy podcast full episode', 'US', '2'), ('late night talk show interview', 'US', '3'), ('british panel show clips', 'GB', '3'),
           ('sketch comedy', 'GB', '3'), ('storytelling podcast true stories', 'US', '4'), ('irish comedy', 'IE', '1'), ('australian comedy', 'AU', '1')]
BAD = re.compile(r'\b(music|records|vevo|news|kids|cartoon|nursery|gaming|asmr|reaction)\b', re.I)
MIN_SUBS = 200_000

def main(max_searches):
    cl = y.Client(); path = os.path.join(HERE, 'sources_auto.json')
    known = {s['handle'] for s in json.load(open(os.path.join(HERE, 'sources.json')))['channels']}
    auto = json.load(open(path)) if os.path.exists(path) else {'channels': []}
    known |= {s['handle'] for s in auto['channels']}
    found = []
    for q, region, pillar in QUERIES[:max_searches]:
        b = cl.call('search', {'part': 'snippet', 'type': 'channel', 'q': q, 'maxResults': 15, 'regionCode': region, 'relevanceLanguage': 'en'})
        ids = [i['snippet']['channelId'] for i in b.get('items', [])]
        if not ids: continue
        ch = cl.call('channels', {'part': 'snippet,statistics', 'id': ','.join(ids), 'maxResults': 50})
        for x in ch.get('items', []):
            subs = int(x['statistics'].get('subscriberCount', 0) or 0); t = x['snippet']['title']
            if x['id'] in known or subs < MIN_SUBS or BAD.search(t + ' ' + x['snippet'].get('description', '')[:200]): continue
            rec = {'handle': x['id'], 'title': t, 'country': x['snippet'].get('country') or region, 'pillar': pillar, 'subs': subs,
                   'status': 'probation', 'found_by': q}
            auto['channels'].append(rec); known.add(x['id']); found.append(rec)
    json.dump(auto, open(path, 'w'), ensure_ascii=False, indent=1)
    for f in found: print(f"+ {f['country']} P{f['pillar']} {f['subs']:>10,} {f['title'][:50]} ({f['found_by']})")
    print('novas fontes:', len(found), '| total auto:', len(auto['channels']), '| quota', y.quota_used_today())

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--max-searches', type=int, default=8); main(ap.parse_args().max_searches)
