#!/usr/bin/env python3
"""Offline tests (no network, no key): dedup, transcript parsers, chapters, YouTube API adapter with
simulated responses, twin matching. Run: python3 -E -s -m tools.discovery.mdcat.test_offline"""
import json, os, tempfile
os.environ['YT_API_STATE'] = tempfile.mkdtemp(); os.environ['YT_API_ENABLED'] = '1'
from . import db, transcripts as TX
from .adapters import youtube as YT

c = db.connect(os.path.join(tempfile.mkdtemp(), 't.sqlite'))
# 1) dedup: same source+id, and same episode via another source (canonical)
a, n1 = db.upsert(c, {'kind': 'episode', 'title': 'Ep 5: Hello'}, 'rss:1', 'guid-1', db.key('ep', 'Show', 'Ep 5: Hello', '2026-01-01'))
b, n2 = db.upsert(c, {'kind': 'episode', 'title': 'Ep 5: Hello', 'duration_s': 60}, 'rss:1', 'guid-1', 'x')
d, n3 = db.upsert(c, {'kind': 'episode', 'title': 'Hello'}, 'other', 'zzz', db.key('ep', 'Show', 'Hello', '2026-01-01'))
assert (n1, n2, n3) == (True, False, False) and a == b == d, (a, b, d, n1, n2, n3)
assert c.execute("SELECT duration_s FROM items WHERE id=?", (a,)).fetchone()[0] == 60       # fills blanks
# 2) transcript parsers
srt = b"1\n00:00:02,640 --> 00:00:04,200\nS1: A listener production.\n\n2\n00:01:07,480 --> 00:01:13,119\nS2: Hello there\n"
fmt, s = TX.parse(srt, 'application/x-subrip'); assert fmt == 'srt' and s[1][0] == 67.48 and s[1][2] == 'S2', s
vtt = b"WEBVTT\n\n00:00:01.000 --> 00:00:02.500\n<v Host>Welcome back\n"
fmt, s = TX.parse(vtt, 'text/vtt'); assert fmt == 'vtt' and s[0][2] == 'Host' and s[0][3] == 'Welcome back', s
js = json.dumps({'segments': [{'startTime': 1.5, 'endTime': 3, 'speaker': 'A', 'body': 'Hi'}]}).encode()
fmt, s = TX.parse(js, 'application/json'); assert fmt == 'json' and s == [[1.5, 3.0, 'A', 'Hi']], s
# 3) chapters
desc = "Great ep\n00:00 Intro\n02:15 The worst job\n1:02:03 Wrap up\n"
assert YT.chapters(desc) == [(0, 'Intro'), (135, 'The worst job'), (3723, 'Wrap up')]
assert YT.chapters("no chapters 3:00 here") == []
# 4) YouTube API path with simulated responses (no network)
import yt_api_search as Y
calls = []
def fake(method, p):
    calls.append(method)
    if method == 'search': return 200, {'items': [{'id': {'videoId': 'v1'}}]}
    if method == 'videos': return 200, {'items': [{'id': 'v1', 'snippet': {'title': 'Ep 5 Hello | Show', 'channelTitle': 'Show',
        'channelId': 'UC1', 'publishedAt': '2026-01-01T00:00:00Z', 'description': desc},
        'contentDetails': {'duration': 'PT1M5S'}, 'statistics': {'viewCount': '10'}}]}
    if method == 'commentThreads': return 200, {'items': [{'snippet': {'topLevelComment': {'snippet': {
        'textDisplay': '12:34 had me dying', 'likeCount': 50}}}}]}
    if method == 'channels': return 200, {'items': [{'contentDetails': {'relatedPlaylists': {'uploads': 'UU1'}}}]}
    if method == 'playlistItems': return 200, {'items': [{'contentDetails': {'videoId': 'v1'}}]}
    return 404, {}
Y.http_get = fake
_orig = Y.Client.__init__
def _init(self, transport=fake, dry_run=False): _orig(self, transport, dry_run)
Y.Client.__init__ = _init
r = YT.search('Show Hello'); assert r[0]['id'] == 'v1' and r[0]['duration_s'] == 65 and r[0]['backend'] == 'api', r
cm = YT.timestamp_comments('v1'); assert cm['items'][0]['t'] == 754 and cm['items'][0]['likes'] == 50, cm
assert calls == ['search', 'videos', 'commentThreads'], calls
up = YT.channel_uploads('@Show'); assert up['status'] == 'ok' and up['items'][0]['id'] == 'v1', up   # official channel via API
assert calls[-3:] == ['channels', 'playlistItems', 'videos'], calls
assert YT._sim('Katt Williams', 'Katt Williams | This Past Weekend w/ Theo Von #696') > 0.6
print('OK — mdcat offline tests passed (dedup, SRT/VTT/JSON, chapters, YouTube API simulated, comments, matching)')
