# Full-episode review: laughter/applause peaks ranked, with the text just before each peak.
import json, sys
d = json.load(open(sys.argv[1])); mode = sys.argv[2] if len(sys.argv) > 2 else 'peaks'
segs, cur = d['segs'], d['curve']
if mode == 'peaks':
    ev = []
    for i, (t, la, ap, mu, sp) in enumerate(cur):
        s = la + 0.5 * ap
        if s >= float(__import__("os").environ.get("THR", "0.45")): ev.append([t, s])
    merged = []
    for t, s in ev:
        if merged and t - merged[-1][1] <= 10: merged[-1][1] = t; merged[-1][2] += s
        else: merged.append([t, t, s])
    merged.sort(key=lambda m: -m[2])
    print(d['title'], round(d['dur'] / 60, 1), 'min', len(merged), 'peaks')
    for a, b, s in merged[:int(sys.argv[3]) if len(sys.argv) > 3 else 15]:
        ctx = ' '.join(x[3] for x in segs if a - 25 <= x[0] <= a + 8)
        print(f"{int(a//60)}:{int(a%60):02d}-{int(b//60)}:{int(b%60):02d} sc={s:.1f} | {ctx[:260]}")
else:
    a, b = float(sys.argv[2]), float(sys.argv[3])
    for x in segs:
        if a <= x[0] <= b: print(f"{int(x[0]//60)}:{int(x[0]%60):02d} {x[3]}")
