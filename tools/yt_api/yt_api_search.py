#!/usr/bin/env python3
"""Mic Drop: discovery search via the YouTube Data API v3 (metadata only).

PREPARED, NOT YET ENABLED. It does not replace tools/ytsearch_rel.py.

What it does
- search.list (bucket "search": 100 calls/day, 1 per call, every page counts)
- channels.list + playlistItems.list for channel recents (general quota, 1 unit each).
  The official search.list docs recommend this instead of search for a channel's latest uploads.
- videos.list in batches of up to 50 IDs (general quota, 1 unit per call)
- Filters, deduplication, a result cache and a quota ledger
- Output as JSONL + CSV, ready for editorial evaluation

What it does NOT do (on purpose)
- download videos, audio or captions; get files; get around any YouTube restriction.
  The API is used for search and metadata only.

Authentication
- API key in the X-Goog-Api-Key header. Value read from the YT_API_KEY env variable.
- In this cloud environment the key can be stored as an environment network secret
  (header X-Goog-Api-Key, host www.googleapis.com). The proxy then injects it and
  YT_API_KEY can stay as a placeholder. Never put the key in code or in chat.

Quotas (official docs, checked 29/11/2026, pages "Last updated 2026-11-12"):
  https://developers.google.com/youtube/v3/determine_quota_cost
  https://developers.google.com/youtube/v3/docs/search/list
  - search.list: own bucket, 100 calls/day, cost 1 per call; extra pages count.
  - other endpoints: 10,000 units/day combined; videos/channels/playlistItems.list = 1.
  - reset at midnight Pacific Time.
"""
import argparse, csv, datetime as dt, hashlib, json, os, re, sys, time
import urllib.parse, urllib.request
from zoneinfo import ZoneInfo

API = "https://www.googleapis.com/youtube/v3/"
HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.environ.get("YT_API_STATE", os.path.join(HERE, "state"))
COST = {"search": ("search", 1), "videos": ("general", 1), "channels": ("general", 1),
        "playlistItems": ("general", 1), "commentThreads": ("general", 1)}
# Safety caps below the official limits (configurable).
CAPS = {"search": int(os.environ.get("YT_CAP_SEARCH", 90)),
        "general": int(os.environ.get("YT_CAP_GENERAL", 9000))}
PT = ZoneInfo("America/Los_Angeles")


# ---------------- quota ledger ----------------
def _ledger_path(): return os.path.join(STATE, "quota_log.jsonl")

def quota_used_today():
    today = dt.datetime.now(PT).date().isoformat(); used = {"search": 0, "general": 0}
    try:
        for line in open(_ledger_path()):
            r = json.loads(line)
            if r["pt_day"] == today: used[r["bucket"]] += r["units"]
    except FileNotFoundError: pass
    return used

def log_call(method, params, status, n_items):
    bucket, units = COST[method]; os.makedirs(STATE, exist_ok=True)
    rec = {"ts": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
           "pt_day": dt.datetime.now(PT).date().isoformat(), "method": method + ".list",
           "bucket": bucket, "units": units, "status": status, "items": n_items,
           "params": {k: v for k, v in params.items() if k != "key"}}
    with open(_ledger_path(), "a") as f: f.write(json.dumps(rec) + "\n")


class QuotaGuard(Exception): pass


# ---------------- transport (replaceable in tests) ----------------
def http_get(method, params):
    url = API + method + "?" + urllib.parse.urlencode(params, doseq=True)
    req = urllib.request.Request(url, headers={"X-Goog-Api-Key": os.environ.get("YT_API_KEY", "PROXY_INJECTED"),
                                               "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=40) as r: return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        try: body = json.loads(e.read())
        except Exception: body = {}
        return e.code, body


class Client:
    def __init__(self, transport=http_get, dry_run=False):
        self.t, self.dry, self.plan = transport, dry_run, []

    def call(self, method, params):
        bucket, units = COST[method]; used = quota_used_today()
        if used[bucket] + units > CAPS[bucket]:
            raise QuotaGuard(f"{bucket} cap reached ({used[bucket]}/{CAPS[bucket]}) — stopping before {method}.list")
        if self.dry:
            self.plan.append((method, params)); return {"items": [], "_dry": True}
        if self.t is http_get and not os.environ.get("YT_API_STATE"):
            # Without an explicit ledger the guard would count against an empty default file and could overrun the quota.
            raise QuotaGuard("YT_API_STATE not set — refusing real API calls without the shared quota ledger")
        status, body = self.t(method, params)
        log_call(method, params, status, len(body.get("items", [])))
        if status != 200:
            err = body.get("error", {}); reason = (err.get("errors") or [{}])[0].get("reason", "")
            raise RuntimeError(f"{method}.list HTTP {status} {reason}: {err.get('message','')}")
        return body


# ---------------- cache (avoids repeating identical searches) ----------------
def cache_get(key, ttl_h):
    p = os.path.join(STATE, "cache", key + ".json")
    if os.path.exists(p) and time.time() - os.path.getmtime(p) < ttl_h * 3600: return json.load(open(p))
def cache_put(key, data):
    d = os.path.join(STATE, "cache"); os.makedirs(d, exist_ok=True); json.dump(data, open(os.path.join(d, key + ".json"), "w"))
def ckey(*parts): return hashlib.sha1(json.dumps(parts, sort_keys=True).encode()).hexdigest()[:16]


# ---------------- API operations ----------------
def search_ids(cl, q, *, pages=1, order="relevance", region=None, lang="en", duration=None,
               after=None, before=None, channel_id=None, cc_only=False, ttl_h=72):
    """search.list type=video. 1 search call per page. Returns video IDs."""
    params = {"part": "snippet", "type": "video", "q": q, "maxResults": 50, "order": order,
              "relevanceLanguage": lang, "safeSearch": "none"}
    if region: params["regionCode"] = region
    if duration: params["videoDuration"] = duration            # short <4m, medium 4–20m, long >20m
    if after: params["publishedAfter"] = after                 # RFC3339
    if before: params["publishedBefore"] = before
    if channel_id: params["channelId"] = channel_id
    if cc_only: params["videoLicense"] = "creativeCommon"
    key = ckey("search", params, pages); hit = cache_get(key, ttl_h)
    if hit is not None: return hit
    ids, tok = [], None
    for _ in range(pages):
        p = dict(params); p.update({"pageToken": tok} if tok else {})
        b = cl.call("search", p)
        ids += [i["id"]["videoId"] for i in b.get("items", []) if i.get("id", {}).get("videoId")]
        tok = b.get("nextPageToken")
        if not tok: break
    if not cl.dry: cache_put(key, ids)
    return ids


def channel_uploads(cl, handle_or_id, max_items=50, ttl_h=24):
    """Channel recents without search.list: channels.list (1) + playlistItems.list (1/page)."""
    key = ckey("chan", handle_or_id, max_items); hit = cache_get(key, ttl_h)
    if hit is not None: return hit
    p = {"part": "contentDetails,snippet"}
    if handle_or_id.startswith("UC"): p["id"] = handle_or_id
    else: p["forHandle"] = handle_or_id.lstrip("@")
    b = cl.call("channels", p); items = b.get("items", [])
    if not items: return []
    up = items[0]["contentDetails"]["relatedPlaylists"]["uploads"]; ids, tok = [], None
    while len(ids) < max_items:
        q = {"part": "contentDetails", "playlistId": up, "maxResults": 50}
        if tok: q["pageToken"] = tok
        b = cl.call("playlistItems", q)
        ids += [i["contentDetails"]["videoId"] for i in b.get("items", [])]
        tok = b.get("nextPageToken")
        if not tok: break
    ids = ids[:max_items]
    if not cl.dry: cache_put(key, ids)
    return ids


def video_details(cl, ids):
    """videos.list in batches of 50 (1 unit per call)."""
    out = []
    for i in range(0, len(ids), 50):
        b = cl.call("videos", {"part": "snippet,contentDetails,statistics,status", "id": ",".join(ids[i:i+50]), "maxResults": 50})
        out += b.get("items", [])
    return out


# ---------------- normalisation and filters ----------------
def iso_dur(s):
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", s or "")
    if not m: return None
    d, h, mi, se = (int(x) if x else 0 for x in m.groups()); return d*86400 + h*3600 + mi*60 + se

def row(v, meta):
    sn, cd, st, stt = v["snippet"], v["contentDetails"], v.get("statistics", {}), v.get("status", {})
    pub = dt.datetime.fromisoformat(sn["publishedAt"].replace("Z", "+00:00"))
    age_d = max((dt.datetime.now(dt.timezone.utc) - pub).total_seconds() / 86400, 0.5)
    views = int(st.get("viewCount", 0))
    return {"video_id": v["id"], "url": f"https://www.youtube.com/watch?v={v['id']}", "title": sn["title"],
            "channel": sn["channelTitle"], "channel_id": sn["channelId"], "published": sn["publishedAt"],
            "duration_s": iso_dur(cd.get("duration")), "definition": cd.get("definition"),
            "has_captions": cd.get("caption") == "true", "licensed_content": cd.get("licensedContent"),
            "license": stt.get("license"),                 # "youtube" | "creativeCommon" (metadata, NOT authorisation)
            "embeddable": stt.get("embeddable"), "views": views, "likes": int(st.get("likeCount", 0) or 0),
            "comments": int(st.get("commentCount", 0) or 0), "views_per_day": round(views / age_d),
            "default_audio_lang": sn.get("defaultAudioLanguage"), "tags": "|".join(sn.get("tags", [])[:15]),
            "preset": meta.get("preset"), "pillar": meta.get("pillar"), "country": meta.get("country"),
            "query": meta.get("query"),
            "rights_status": "DIREITOS POR VERIFICAR",     # never automatic: see MIC_DROP_RIGHTS_REGISTRY.md
            "editorial_status": "POR AVALIAR"}

def keep(r, f):
    d = r["duration_s"] or 0
    if d < f.get("min_dur_s", 0) or d > f.get("max_dur_s", 10**9): return False
    if r["views"] < f.get("min_views", 0) or r["views_per_day"] < f.get("min_views_per_day", 0): return False
    if f.get("after") and r["published"] < f["after"]: return False
    t = (r["title"] + " " + r["channel"]).lower()
    if any(x.lower() in t for x in f.get("exclude_terms", [])): return False
    if f.get("hd_only") and r["definition"] != "hd": return False
    return True


# ---------------- run ----------------
def run(cfg, presets, cl, out_prefix, seen_path):
    seen = set(json.load(open(seen_path))) if os.path.exists(seen_path) else set()
    rows, pending = {}, {}
    for name in presets:
        p = cfg["presets"][name]; meta = {"preset": name, "pillar": p.get("pillar"), "country": p.get("country")}
        for q in p.get("queries", []):
            for vid in search_ids(cl, q, pages=p.get("pages", 1), order=p.get("order", "relevance"),
                                  region=p.get("region"), duration=p.get("duration"), after=p.get("after"),
                                  cc_only=p.get("cc_only", False)):
                pending.setdefault(vid, dict(meta, query=q))
        for ch in p.get("channels", []):
            for vid in channel_uploads(cl, ch, p.get("channel_max", 50)):
                pending.setdefault(vid, dict(meta, query="channel:" + ch))
    new_ids = [v for v in pending if v not in seen]                         # dedup across runs
    for v in video_details(cl, new_ids):
        r = row(v, pending[v["id"]]); f = dict(cfg.get("filters", {}), **cfg["presets"][r["preset"]].get("filters", {}))
        if keep(r, f): rows[r["video_id"]] = r
    if cl.dry: return [], len(new_ids)
    out = sorted(rows.values(), key=lambda r: -r["views_per_day"])
    with open(out_prefix + ".jsonl", "w") as fj:
        for r in out: fj.write(json.dumps(r, ensure_ascii=False) + "\n")
    if out:
        with open(out_prefix + ".csv", "w", newline="") as fc:
            w = csv.DictWriter(fc, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    json.dump(sorted(seen | set(new_ids)), open(seen_path, "w"))
    return out, len(new_ids)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", default=os.path.join(HERE, "presets.json"))
    ap.add_argument("--preset", action="append", help="preset name (repeatable); default = all")
    ap.add_argument("--out", default=None, help="output prefix (default state/results_<UTC>)")
    ap.add_argument("--dry-run", action="store_true", help="show planned calls and quota; no network")
    ap.add_argument("--quota", action="store_true", help="show quota used today (PT) from the ledger")
    a = ap.parse_args()
    if a.quota:
        print(json.dumps({"used_today_PT": quota_used_today(), "caps": CAPS}, indent=1)); return
    cfg = json.load(open(a.config)); presets = a.preset or list(cfg["presets"])
    cl = Client(dry_run=a.dry_run); os.makedirs(STATE, exist_ok=True)
    out = a.out or os.path.join(STATE, "results_" + dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M"))
    try:
        rows, n = run(cfg, presets, cl, out, os.path.join(STATE, "seen_ids.json"))
    except QuotaGuard as e:
        print("STOP:", e); sys.exit(2)
    if a.dry_run:
        s = sum(1 for m, _ in cl.plan if m == "search"); g = sum(1 for m, _ in cl.plan if m != "search")
        print(f"DRY RUN: {s} search.list calls (bucket 100/day) + {g} channels/playlistItems calls "
              f"(+ ~1 videos.list per 50 new IDs). Quota used today: {quota_used_today()}")
        for m, p in cl.plan: print(" ", m + ".list", {k: p[k] for k in ("q", "forHandle", "id", "playlistId", "regionCode", "videoDuration") if k in p})
        return
    print(f"{len(rows)} results kept from {n} new IDs -> {out}.jsonl / .csv | quota today: {quota_used_today()}")


if __name__ == "__main__":
    main()
