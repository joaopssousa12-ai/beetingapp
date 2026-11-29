"""Acquisition router for finalists. Records 4 SEPARATE states, never merged:
  1) discovery (item in the catalogue)  2) video access (video_links: URL/metadata)
  3) obtaining the FILE (file_accessible + file_route)  4) rights (rights_status, independent)
A YouTube URL is never an obtained file. Strong candidates without a file are NOT dropped: they stay
in the queue with the reason and the next action."""
import json
from . import db

ROUTES = {
    'commons': ('sim', 'download direto (Commons)', 'licença livre registada — confirmar o titular e a atribuição'),
    'rss_video': ('sim', 'enclosure de vídeo no RSS (distribuição oficial do editor)', 'distribuição para visualização ≠ autorização de reutilização'),
    'youtube': ('nao', 'sem ficheiro: URL e metadados apenas', 'vias: ficheiro do titular (Drive), campanha com licença, ou import técnico (vidIQ) com direitos por verificar'),
    'none': ('nao', 'sem vídeo conhecido', 'procurar uma versão em vídeo (API/canal oficial) ou usar só o áudio (formato áudio + visual próprio)'),
}

def route(c, item_id):
    it = c.execute("SELECT * FROM items WHERE id=?", (item_id,)).fetchone()
    vl = c.execute("SELECT * FROM video_links WHERE item_id=? ORDER BY match_score DESC LIMIT 1", (item_id,)).fetchone()
    if it['canonical_key'].startswith('commons:'): key = 'commons'
    elif (it['media_type'] or '').startswith('video/'): key = 'rss_video'
    elif vl: key = 'youtube'
    else: key = 'none'
    acc, rt, nxt = ROUTES[key]
    rec = {'video_found': int(bool(vl) or key in ('commons', 'rss_video')), 'video_official': int(bool(vl and vl['channel_official'])),
           'video_url': vl['url'] if vl else (it['media_url'] if key in ('commons', 'rss_video') else None),
           'file_accessible': int(acc == 'sim'), 'file_route': rt, 'licence': it['licence'],
           'rights_status': it['rights_status'],      # never changed here
           'next_action': nxt, 'reason': f"rota={key}" + (f"; match={vl['match_score']} ({vl['method']})" if vl else '')}
    c.execute("INSERT OR REPLACE INTO acquisition VALUES(?,?,?,?,?,?,?,?,?,?,?)", (item_id, *rec.values(), db.now())); c.commit()
    return rec
