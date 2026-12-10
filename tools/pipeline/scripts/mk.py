"""mk.py spec.json -> writes prod/caps/ID.tsv + clips.json[ID] (source-absolute word times, only inside segs)."""
import json, sys, re
import os
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'   # raiz do pipeline (tools/pipeline/)
BLEEP = ["^nigg", "fuck", "^motherf", "^fag$", "^faggot", "^retard", "^cunt", "^bitch", "^pussy", "^shit"]
spec = json.load(open(sys.argv[1]))
for cid, s in spec.items():
    words = json.load(open(P + s['src'].rsplit('.', 1)[0] + '.words.json'))
    fix = s.pop('fix', {}); hide = s.pop('hide', [])
    out = []
    for a, b, t in words:
        if not any(x - 0.3 <= a < y for x, y in s['segs']): continue
        if any(x <= a < y for x, y in hide): t = '~' + t
        for k, v in fix.items(): t = re.sub(k, v, t)
        if t.strip(): out.append(f'{a:.2f}\t{b:.2f}\t{t}')
    open(P + f'prod/caps/{cid}.tsv', 'w').write('\n'.join(out) + '\n')
    cfg = json.load(open(P + 'prod/clips.json'))
    s.setdefault('mode', 'letterbox'); s.setdefault('part', 0); s.setdefault('bleep', BLEEP); s.setdefault('fadeout', 0.12)
    cfg[cid] = s; json.dump(cfg, open(P + 'prod/clips.json', 'w'), indent=1, ensure_ascii=False)
    print(cid, len(out), 'words', round(sum(y - x for x, y in s['segs']), 1), 's')
