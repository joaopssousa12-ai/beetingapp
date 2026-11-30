"""Offline tests for catalog_bridge (Ronda 8): guest extraction and episode -> official video matching."""
import os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ['MDCAT_DB'] = os.path.join(tempfile.mkdtemp(), 't.sqlite')
import catalog_bridge as B
assert B.guest_of("Sal Vulcano Is Shocked This Is On YouTube | Your Mom's House Ep. 845", "Your Mom's House") == 'Sal Vulcano'
assert B.guest_of('#691 - Johnny Hamcheck', 'This Past Weekend') == 'Johnny Hamcheck'
assert B.guest_of('Bobby Lee Loses Control w/ Ivy Wolk', 'TigerBelly', recurring={'Bobby Lee'}) == 'Ivy Wolk'
ep = {'title': '#691 - Johnny Hamcheck', 'guest': 'Johnny Hamcheck', 'published': '2026-07-01', 'duration': 5400}
vids = [{'id': 'a', 'title': 'Theo and Johnny Hamcheck Share Hitchhiker Stories', 'published': '2026-07-10', 'dur': 438, 'views': 1, 'horizontal': True},
        {'id': 'b', 'title': 'Amazon Prime Body Disposal w/ Duncan Trussell', 'published': '2026-07-02', 'dur': 300, 'views': 9, 'horizontal': True},
        {'id': 'c', 'title': 'Johnny Hamcheck #shorts', 'published': '2026-07-03', 'dur': 40, 'views': 9, 'horizontal': False},
        {'id': 'd', 'title': 'Johnny Hamcheck | This Past Weekend #691', 'published': '2026-07-01', 'dur': 5390, 'views': 9, 'horizontal': True}]
v, sc, kind = B.match(ep, vids); assert v['id'] == 'a' and kind == 'clip_oficial', (v['id'], kind)    # official clip beats full episode
v, sc, kind = B.match(ep, vids[1:]); assert v['id'] == 'd' and kind == 'episodio_completo'          # vertical Short never chosen
assert B.match(dict(ep, guest=None, title='#700 - Someone Else'), vids[:2]) is None                    # no false positive
print('OK — bridge tests passed (convidado, anfitrião recorrente, clip oficial > episódio, vertical excluído, sem falsos positivos)')
