"""Ledger do Mic Drop (auditoria 19-12, proposta 1): uma linha por vídeo publicado.

Junta data/publicacoes.csv (escrito ao agendar: quem encontrou, programa, braço T-ESP, nota do Crítico)
com as leituras (data/hourly/*.json e data/social_video_list_*.json) e calcula views às 1 h / 24 h / 48 h / 7 d
e seguidores. A ligação faz-se pelo início da caption (o item_id só existe depois de publicar).
Também gera data/fontes.csv: programa → nº de clips, mediana de views a 48 h, seguidores/1000.

Uso: python3 tools/growth/ledger.py
"""
import csv, glob, json, os, re, statistics, datetime as dt

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')
UTC = dt.timezone.utc


def vids(obj):
    if isinstance(obj, list):
        if obj and isinstance(obj[0], dict) and 'item_id' in obj[0]:
            return obj
        for x in obj:
            r = vids(x)
            if r:
                return r
    elif isinstance(obj, dict):
        for v in obj.values():
            r = vids(v)
            if r:
                return r
    return []


def read_time(path, obj):
    if isinstance(obj, dict) and obj.get('read_at'):
        return dt.datetime.fromisoformat(obj['read_at'].replace('Z', '+00:00'))
    m = re.search(r'(\d{4}-\d{2}-\d{2})(?:T(\d{2}))?', os.path.basename(path))
    return dt.datetime.strptime(m.group(1) + (m.group(2) or '00'), '%Y-%m-%d%H').replace(tzinfo=UTC)


def norm(s):
    return re.sub(r'[^a-z0-9]', '', (s or '').lower())


def main():
    obs = {}   # item_id -> {'created', 'caption', 'pts': [(t, views, followers)]}
    files = glob.glob(os.path.join(DATA, 'hourly', '*.json')) + glob.glob(os.path.join(DATA, 'social_video_list_*.json'))
    for p in files:
        try:
            o = json.load(open(p))
            t = read_time(p, o)
        except Exception:
            continue
        for v in vids(o):
            if v.get('video_views') is None or not v.get('create_time'):
                continue
            r = obs.setdefault(str(v['item_id']), {'pts': []})
            r['created'] = dt.datetime.fromtimestamp(int(v['create_time']), UTC)
            r['caption'] = v.get('caption') or r.get('caption', '')
            r['pts'].append((t, int(v['video_views']), v.get('new_followers')))

    def at(r, hours):
        lim = r['created'] + dt.timedelta(hours=hours)
        pts = sorted(p for p in r['pts'] if p[0] <= lim + dt.timedelta(hours=max(1, hours * 0.15)))
        ok = [p for p in pts if p[0] >= lim - dt.timedelta(hours=max(1, hours * 0.15))]
        return ok[-1][1] if ok else ''

    pubs = list(csv.DictReader(open(os.path.join(DATA, 'publicacoes.csv'))))
    rows = []
    for p in pubs:
        key = norm(p['caption_inicio'])[:25]
        hit = next((i for i, r in obs.items() if key and norm(r['caption']).startswith(key)), None)
        r = obs.get(hit, {})
        last = max(r.get('pts', []), default=(None, '', ''))
        rows.append({**p, 'item_id': hit or '[PENDENTE]',
                     'v1h': at(r, 1) if r else '', 'v24h': at(r, 24) if r else '',
                     'v48h': at(r, 48) if r else '', 'v7d': at(r, 168) if r else '',
                     'views_ultima': last[1], 'seguidores': last[2] if last[2] is not None else ''})
    cols = list(pubs[0].keys()) + ['item_id', 'v1h', 'v24h', 'v48h', 'v7d', 'views_ultima', 'seguidores'] if pubs else []
    with open(os.path.join(HERE, 'ledger.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, cols); w.writeheader(); w.writerows(rows)

    by = {}
    for r in rows:
        v = r['v48h'] or r['views_ultima']
        if r['programa'] and v != '':
            by.setdefault(r['programa'], []).append((int(v), int(r['seguidores'] or 0)))
    with open(os.path.join(DATA, 'fontes.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['programa', 'clips', 'mediana_views', 'seguidores_por_1000'])
        for k, L in sorted(by.items(), key=lambda kv: -statistics.median(x[0] for x in kv[1])):
            tv = sum(x[0] for x in L)
            w.writerow([k, len(L), int(statistics.median(x[0] for x in L)), round(1000 * sum(x[1] for x in L) / tv, 2) if tv else ''])
    print(f'ledger.csv: {len(rows)} publicações, {sum(1 for r in rows if r["item_id"] != "[PENDENTE]")} ligadas a vídeos; fontes.csv: {len(by)} programas')


if __name__ == '__main__':
    main()
