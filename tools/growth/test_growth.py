"""Offline tests for growth.py (temp DB). The Social MCP payload below is a SYNTHETIC fixture to test the parser's handling of
present/missing fields; it is NOT evidence that the endpoint returns these fields (to be confirmed on the first real call)."""
import os, json, tempfile, sys
d = tempfile.mkdtemp(); os.environ['GROWTH_DB'] = os.path.join(d, 'g.sqlite'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import growth as G
c = G.conn()
p1 = os.path.join(d, 'm1.json'); json.dump({'retrieved_at': '2026-12-01T10:00:00+00:00', 'rows': [{'video_id': '1', 'published': '2026-11-30T10:00:00', 'duration_s': 60, 'views': 100, 'likes': 5, 'comments': 1, 'shares': 2}]}, open(p1, 'w'))
p2 = os.path.join(d, 'm2.json'); json.dump({'retrieved_at': '2026-12-02T10:00:00+00:00', 'rows': [{'video_id': '1', 'published': '2026-11-30T10:00:00', 'duration_s': 60, 'views': 180, 'likes': 9, 'comments': 1, 'shares': 3}]}, open(p2, 'w'))
G.ingest_metricool(c, p1); G.ingest_metricool(c, p2); G.ingest_metricool(c, p2)          # re-ingest is idempotent
s = c.execute("SELECT views, age_h FROM video_snapshot WHERE video_id='1' ORDER BY snapshot_ts").fetchall()
assert [r[0] for r in s] == [100, 180] and s[0][1] == 24.0 and s[1][1] == 48.0, s           # history kept, age at 24 h / 48 h
r = G.latest(c)[0]; dv = G.derive(r)
assert dv['followers_per_1k'] is None and dv['completion_rate'] is None                        # missing -> None, never 0
assert dv['shares_per_1k'] == 16.67 and dv['engagement_rate'] == 7.22
fx = os.path.join(d, 's.json'); json.dump({'retrieved_at': '2026-12-02T12:00:00+00:00', 'videos': [{'item_id': '1', 'create_time': 1796032800, 'video_views': 200,
      'likes': 10, 'comments': 2, 'shares': 3, 'new_followers': 4, 'average_time_watched': 30.0, 'video_duration': 60,
      'impression_sources': [{'impression_source': 'For You', 'percentage': 0.8}, {'impression_source': 'Search', 'percentage': 0.15}, {'impression_source': 'Sound', 'percentage': 0.05}]}]}, open(fx, 'w'))
G.ingest_social(c, fx)
r = G.latest(c)[0]; dv = G.derive(r)
assert r['source'] == 'tiktok_social_mcp' and dv['followers_per_1k'] == 20.0 and dv['watch_pct_of_duration'] == 50.0
assert r['src_for_you'] == 0.8 and r['src_search'] == 0.15 and abs(r['src_other'] - 0.05) < 1e-9 and r['reach'] is None
rep = G.report(c, 7); assert 'PENDENTE' not in rep.split('## 3.')[1].split('##')[0]
print('OK — growth tests passed (histórico, idempotência, idade 24/48 h, ausentes=None, MCP parser, origens de tráfego, relatório)')
