"""Offline tests for the Ronda 7 engine (temp DB, no network, no MCP). Run: python3 test_engine.py"""
import os, sys, tempfile, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ['MDCAT_DB'] = os.path.join(tempfile.mkdtemp(), 't.sqlite')
import engine_db as E, acquire as A, planner as P

c = E.conn()
base = {'source_kind': 'yt_clip', 'source_ref': 'yt:abc', 'video_id': 'abc', 'channel': 'X', 'programme': 'Show A', 'title': 'Funny guy story',
        'url': 'https://www.youtube.com/watch?v=abc', 'orig_duration': 7400, 'seg_start': 100.0, 'seg_end': 160.0, 'person': 'Funny Guy'}
# 1. dedup: overlapping segment of the same source = same moment
i1, new1 = E.upsert(c, dict(base)); i2, new2 = E.upsert(c, dict(base, seg_start=110.0, seg_end=165.0))
assert new1 and not new2 and i1 == i2, 'dedup falhou'
i3, new3 = E.upsert(c, dict(base, seg_start=400.0, seg_end=450.0)); assert new3 and i3 != i1
# 2. states are validated and independent
try: E.set_state(c, i1, editorial_state='TALVEZ'); raise SystemExit('estado inválido aceite')
except ValueError: pass
E.set_state(c, i1, editorial_state='APROVADO')
r = c.execute("SELECT * FROM candidates WHERE id=?", (i1,)).fetchone()
assert r['acquisition_state'] == 'NÃO PROCURADO' and r['rights_state'] == 'DIREITOS POR VERIFICAR'
# 3. never READY with a URL only
assert not E.ready_for_production(r)
# 4. acquisition: 7400 s source predicted too large -> logged, R2 not proposed, paid R5 flagged
acts = A.plan(c, r)
assert all(a['route'] != 'R2' for a in acts) and any(a['route'] == 'R5' and a.get('requires_approval') for a in acts)
assert c.execute("SELECT count(*) FROM acq_log WHERE cand_id=? AND result LIKE 'DEMASIADO%'", (i1,)).fetchone()[0] == 1
assert A.predict_vidiq(175)['res'] == 1080 and A.predict_vidiq(694)['res'] == 720 and A.predict_vidiq(2600)['res'] == 360
# official horizontal clip of the same moment is preferred
acts = A.plan(c, r, official_clips=[{'video': 'zzz', 'title': 'Funny Guy tells his story', 'dur': 140, 'horizontal': True}])
assert acts[0]['route'] == 'R1:zzz'
# a refused route is never retried
A.record_refusal(c, i1, 'R1:zzz', 'u', 'permission denied')
acts = A.plan(c, r, official_clips=[{'video': 'zzz', 'title': 'Funny Guy tells his story', 'dur': 140, 'horizontal': True}])
assert all(a['route'] != 'R1:zzz' for a in acts)
# 5. planner hard rules
cands = [dict(id=f'c{k}', score_27=s, pillar=p, country=co, programme=pr, person=pe, series='S', duration=d, red_chair=rc, source_ref=f'r{k}')
         for k, (s, p, co, pr, pe, d, rc) in enumerate([
            (25, '4', 'GB', 'The Graham Norton Show', 'A', 50, True), (25, '4', 'GB', 'The Graham Norton Show', 'B', 40, True),
            (24, '3', 'GB', 'The Graham Norton Show', 'Joe Lycett', 45, False), (23, '1', 'US', 'Kill Tony', 'C', 60, False),
            (23, '2', 'US', 'Theo Von', 'D', 38, False), (22, '1', 'GB', 'Jimmy Carr', 'Jimmy Carr', 35, False), (22, '1', 'GB', 'Jimmy Carr', 'Jimmy Carr', 40, False),
            (21, '3', 'US', 'Hot Ones', 'E', 70, False)])]
order, trace = P.plan_batch(cands, n=6)
progs = [o['programme'] for o in order]
assert sum('Graham Norton' in p for p in progs) == 1, progs
assert sum(o['red_chair'] for o in order) <= 1 and progs.count('Jimmy Carr') == 1
assert all(progs[k] != progs[k + 1] for k in range(len(progs) - 1))
# 2-part stories stay together and consecutive
cands2 = cands[3:] + [dict(id='p1', score_27=24, pillar='1', country='GB', programme='McIntyre', person='M', series='S', duration=88, red_chair=False, source_ref='rm', part_of='mat', part_no=1),
                      dict(id='p2', score_27=24, pillar='1', country='GB', programme='McIntyre', person='M', series='S', duration=85, red_chair=False, source_ref='rm2', part_of='mat', part_no=2)]
order, _ = P.plan_batch(cands2, n=6); ids = [o['id'] for o in order]
assert 'p1' in ids and ids.index('p2') == ids.index('p1') + 1, ids
# 6. recovery: an injected failure is logged, retried, and gives up after MAX_ATTEMPTS without losing the candidate
os.environ['MD_INJECT_FAIL'] = 'analyse'
import importlib, operate as O; importlib.reload(O)
for _ in range(4): O.job(c, 'ana', i1, 'analyse', lambda: 1)
st = c.execute("SELECT status, attempts FROM ops_jobs WHERE item=? AND stage='analyse'", (i1,)).fetchone()
assert st['status'] == 'failed' and st['attempts'] == 3 and O.job(c, 'ana', i1, 'analyse', lambda: 1) == 'gave-up'
assert c.execute("SELECT count(*) FROM candidates WHERE id=?", (i1,)).fetchone()[0] == 1
os.environ['MD_INJECT_FAIL'] = ''; importlib.reload(O)
assert O.job(c, 'ana', i3, 'analyse', lambda: 'ok') == 'ok' and O.job(c, 'ana', i3, 'analyse', lambda: 'again') == 'skip'
# 7. chip never cuts a word in half
assert O.chip('Michael Colyar', 'Chocolate Sundaes Comedy') == 'MICHAEL COLYAR × CHOCOLATE SUNDAES' and O.chip('A', '') == 'A'
print('OK — engine tests passed (dedup, estados, pronto≠URL, rotas/limites, recusa não repetida, planeador, partes, recuperação, chip)')
