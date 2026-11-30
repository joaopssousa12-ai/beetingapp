"""Metrics & learning (Ronda 7).
Sources:
  - Metricool (MCP, session only): views, likes, comments, shares, duration per TikTok post (TKPO02/05/06/07/08/09/10);
    retention fields (TKPO13 % completion, TKPO15 avg watch) come back EMPTY for this account.
  - TikTok Studio (manual, weekly): retention/avg watch/completion/new followers per post -> import_tiktok_csv().
Linking: post -> production row by caption/hashtags + publish date (link_posts) or by explicit post_id.
Learning: compares groups (duration bucket, pillar, series, programme, country, format) only with n >= MIN_N per group,
reports a bootstrap 90 % interval of the difference vs. the rest, and never treats correlation as cause."""
import csv, json, random, statistics, re
import registry as RG
MIN_N = 8

def import_metricool(rows, snapshot):
    """rows: Metricool getAnalyticsDataByMetrics rows for metrics [TKPO02,TKPO05,TKPO06,TKPO07,TKPO08,TKPO09?,TKPO10,TKPO13,TKPO15]."""
    c = RG.conn(); n = 0
    for r in rows:
        post, desc, dur, views, likes = r[0], r[1], r[2], r[3], r[4]
        shares = r[5] if len(r) > 5 else None; compl = r[6] if len(r) > 6 else None; avgw = r[7] if len(r) > 7 else None
        pid = link_post(c, desc, post)
        c.execute("INSERT OR REPLACE INTO post_metrics (post_id, production_id, platform, published, snapshot, views, likes, shares, completion_pct, avg_watch_s) VALUES (?,?,?,?,?,?,?,?,?,?)",
                  (post, pid, 'tiktok', post, snapshot, int(views or 0), int(likes or 0), int(shares or 0), compl, avgw)); n += 1
    c.commit(); return n

def link_post(c, desc, post_ts):
    """Match a post to a produced clip via hashtags/caption words; None when ambiguous."""
    words = set(re.findall(r'#?([a-z]{4,})', (desc or '').lower()))
    best, bv = None, 0
    for pid, prog, person, hook in c.execute("SELECT id, programme, person, hook FROM production"):
        keys = set(re.findall(r'[a-z]{4,}', f'{prog} {person} {hook}'.lower()))
        v = len(words & keys)
        if v > bv: best, bv = pid, v
    return best if bv >= 2 else None

def import_tiktok_csv(path, snapshot):
    """TikTok Studio export / hand-filled CSV with columns: post_id,views,avg_watch_s,completion_pct,new_followers,profile_visits[,production_id]."""
    c = RG.conn(); n = 0
    for r in csv.DictReader(open(path)):
        c.execute("""INSERT INTO post_metrics (post_id, production_id, platform, snapshot, views, avg_watch_s, completion_pct, followers_gained, profile_visits)
                     VALUES (?,?,?,?,?,?,?,?,?) ON CONFLICT(post_id, snapshot) DO UPDATE SET avg_watch_s=excluded.avg_watch_s, completion_pct=excluded.completion_pct,
                     followers_gained=excluded.followers_gained, profile_visits=excluded.profile_visits, production_id=coalesce(excluded.production_id, production_id)""",
                  (r['post_id'], r.get('production_id') or None, 'tiktok', snapshot, int(r.get('views') or 0), float(r.get('avg_watch_s') or 0) or None,
                   float(r.get('completion_pct') or 0) or None, int(r.get('new_followers') or 0), int(r.get('profile_visits') or 0))); n += 1
    c.commit(); return n

def _boot_diff(a, b, k=2000):
    if not a or not b: return None
    ds = sorted(statistics.mean(random.choices(a, k=len(a))) - statistics.mean(random.choices(b, k=len(b))) for _ in range(k))
    return round(ds[int(0.05 * k)], 3), round(ds[int(0.95 * k)], 3)

def learn(metric='likes_per_view'):
    c = RG.conn()
    rows = c.execute("""SELECT m.views, m.likes, m.shares, m.completion_pct, m.followers_gained, p.pillar, p.series, p.programme, p.country, p.format, p.duration_s
                        FROM post_metrics m JOIN production p ON p.id = m.production_id WHERE m.views > 0""").fetchall()
    def val(r):
        return {'likes_per_view': r[1] / r[0], 'shares_per_view': (r[2] or 0) / r[0], 'completion': r[3], 'followers_per_1k': (r[4] or 0) * 1000 / r[0]}[metric]
    out = [f'{metric}: {len(rows)} posts ligados a produções']
    for dim, fn in (('duração', lambda r: RG.bucket(r[10])), ('pilar', lambda r: r[5]), ('série', lambda r: r[6]), ('programa', lambda r: r[7]), ('formato', lambda r: r[9])):
        groups = {}
        for r in rows:
            v = val(r)
            if v is not None: groups.setdefault(fn(r), []).append(v)
        for g, vs in groups.items():
            rest = [val(r) for r in rows if fn(r) != g and val(r) is not None]
            if len(vs) < MIN_N or len(rest) < MIN_N: out.append(f'  {dim}={g}: n={len(vs)} (< {MIN_N}: sem conclusão)'); continue
            ci = _boot_diff(vs, rest)
            sig = 'diferença provável' if ci and (ci[0] > 0 or ci[1] < 0) else 'sem diferença clara'
            out.append(f'  {dim}={g}: n={len(vs)} média={statistics.mean(vs):.3f} vs resto IC90%={ci} → {sig} (correlação, não causa)')
    return '\n'.join(out)
