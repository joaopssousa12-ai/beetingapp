#!/usr/bin/env python3
"""Offline test: simulated API responses. No network, no key, no quota spent.
Run: YT_API_STATE=$(mktemp -d) python3 -I tools/yt_api/test_offline.py
"""
import json, os, sys, tempfile
os.environ.setdefault("YT_API_STATE", tempfile.mkdtemp())
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yt_api_search as y

calls = []
def fake(method, params):
    calls.append(method)
    if method == "search":
        if params.get("pageToken"): return 200, {"items": [{"id": {"videoId": "vid3"}}]}
        return 200, {"items": [{"id": {"videoId": "vid1"}}, {"id": {"videoId": "vid2"}}], "nextPageToken": "P2"}
    if method == "channels":
        return 200, {"items": [{"contentDetails": {"relatedPlaylists": {"uploads": "UUx"}}}]}
    if method == "playlistItems":
        return 200, {"items": [{"contentDetails": {"videoId": "vid2"}}, {"contentDetails": {"videoId": "vid4"}}]}
    if method == "videos":
        mk = lambda i, d, v, t: {"id": i, "snippet": {"title": t, "channelTitle": "Chan", "channelId": "UC1",
             "publishedAt": "2026-10-01T00:00:00Z"}, "contentDetails": {"duration": d, "definition": "hd",
             "caption": "true", "licensedContent": True}, "statistics": {"viewCount": str(v), "likeCount": "10"},
             "status": {"license": "youtube", "embeddable": True}}
        db = {"vid1": mk("vid1", "PT8M3S", 900000, "Great crowd work"), "vid2": mk("vid2", "PT45S", 2000000, "Too short"),
              "vid3": mk("vid3", "PT1H2M", 30000, "Low views"), "vid4": mk("vid4", "PT12M", 70000, "Comedian #shorts reaction")}
        return 200, {"items": [db[i] for i in params["id"].split(",")]}
    return 404, {}

cfg = {"filters": {"min_dur_s": 60, "min_views": 50000, "exclude_terms": ["reaction"]},
       "presets": {"t": {"pillar": 1, "country": "US", "pages": 2, "queries": ["crowd work"], "channels": ["@x"]}}}
cl = y.Client(transport=fake)
out, n = y.run(cfg, ["t"], cl, os.path.join(os.environ["YT_API_STATE"], "res"), os.path.join(os.environ["YT_API_STATE"], "seen.json"))
assert n == 4, n
assert [r["video_id"] for r in out] == ["vid1"], out                       # filters: duration, views, terms
assert out[0]["rights_status"] == "DIREITOS POR VERIFICAR" and out[0]["duration_s"] == 483
assert calls == ["search", "search", "channels", "playlistItems", "videos"], calls
u = y.quota_used_today(); assert u == {"search": 2, "general": 3}, u       # 2 pages = 2 search calls
calls.clear(); y.run(cfg, ["t"], cl, os.path.join(os.environ["YT_API_STATE"], "res2"), os.path.join(os.environ["YT_API_STATE"], "seen.json"))
assert calls == [], calls                                                   # cache + seen avoid repeats
os.environ["YT_CAP_SEARCH"] = "0"; y.CAPS["search"] = 0
try: y.search_ids(y.Client(transport=fake), "new query"); assert False
except y.QuotaGuard: pass                                                    # cap stops before spending
assert y.iso_dur("PT1H2M3S") == 3723 and y.iso_dur("P1DT1S") == 86401
print("OK — offline tests passed:", json.dumps(u))
