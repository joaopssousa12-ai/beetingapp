"""Teste T-ESP: velocidade (views/hora) por vídeo e canibalização.

Lê tools/growth/data/hourly/*.json (leituras horárias do TikTok Social MCP),
monta a série de views de cada vídeo e, para cada vídeo, compara as views/hora
na leitura antes vs depois de sair o vídeo seguinte. Escreve
reports/growth/hourly_latest.md.
"""
import glob, json, os, re, datetime as dt

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, 'data', 'hourly')
OUT = os.path.join(ROOT, '..', '..', 'reports', 'growth', 'hourly_latest.md')


def videos_in(obj):
    if isinstance(obj, list):
        if obj and isinstance(obj[0], dict) and 'item_id' in obj[0]:
            return obj
        for x in obj:
            r = videos_in(x)
            if r:
                return r
    elif isinstance(obj, dict):
        for v in obj.values():
            r = videos_in(v)
            if r:
                return r
    return []


def snap_time(path):
    m = re.search(r'(\d{4}-\d{2}-\d{2})T(\d{2})Z', os.path.basename(path))
    return dt.datetime.strptime(m.group(1) + m.group(2), '%Y-%m-%d%H').replace(tzinfo=dt.timezone.utc)


def main():
    series, created, caption = {}, {}, {}
    for p in sorted(glob.glob(os.path.join(DATA, '*.json'))):
        try:
            t = snap_time(p)
            vids = videos_in(json.load(open(p)))
        except Exception:
            continue
        for v in vids:
            i = str(v['item_id'])
            if v.get('video_views') is None:
                continue
            series.setdefault(i, []).append((t, int(v['video_views'])))
            if v.get('create_time'):
                created[i] = dt.datetime.fromtimestamp(int(v['create_time']), dt.timezone.utc)
            caption[i] = (v.get('caption') or v.get('title') or '')[:50]
    # 21-12: as leituras horárias não trazem caption -> ir buscá-la às listas completas (social_video_list_*.json)
    for p in glob.glob(os.path.join(ROOT, 'data', 'social_video_list_*.json')):
        try:
            for v in videos_in(json.load(open(p))):
                i = str(v.get('item_id'))
                if i in series and not caption.get(i) and v.get('caption'):
                    caption[i] = v['caption'][:50]
        except Exception:
            continue
    order = sorted(created, key=created.get)
    lines = ['# T-ESP — velocidade e canibalização', '',
             f'Gerado {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC; {len(series)} vídeos com leituras.', '',
             '| Vídeo | Publicado (UTC) | Próximo após | v/h antes | v/h depois | Variação |',
             '|---|---|---|---|---|---|']
    for k, i in enumerate(order[:-1]):
        nxt = order[k + 1]
        gap = (created[nxt] - created[i]).total_seconds() / 3600
        s = sorted(series.get(i, []))
        before = [(a, b) for a, b in zip(s, s[1:]) if b[0] <= created[nxt]]
        after = [(a, b) for a, b in zip(s, s[1:]) if a[0] >= created[nxt]]
        rate = lambda pr: (pr[1][1] - pr[0][1]) / max((pr[1][0] - pr[0][0]).total_seconds() / 3600, 0.25)
        if not before or not after:
            continue
        rb, ra = rate(before[-1]), rate(after[0])
        var = '[PENDENTE]' if rb == 0 else f'{(ra - rb) / rb:+.0%}'
        lines.append(f'| {caption.get(i, i)} | {created[i]:%d-%m %H:%M} | {gap:.1f} h | {rb:.0f} | {ra:.0f} | {var} |')
    lines += ['', 'Nota: a velocidade cai naturalmente com a idade do vídeo; comparar a variação entre braços '
              '(1 h / 1 h 30 / 2 h) com vídeos da mesma idade, não o valor absoluto.']
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w').write('\n'.join(lines) + '\n')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
