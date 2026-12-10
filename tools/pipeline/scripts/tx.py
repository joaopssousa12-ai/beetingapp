import json,sys
w=json.load(open(sys.argv[1])); a=float(sys.argv[2]) if len(sys.argv)>2 else 0; b=float(sys.argv[3]) if len(sys.argv)>3 else 1e9
line=[];t0=None
for s,e,t in w:
    if s<a or s>b: continue
    if t0 is None: t0=s
    line.append(t)
    if t.endswith(('.','?','!')) or len(line)>25:
        print(f'{t0:7.1f} {" ".join(line)}'); line=[]; t0=None
if line: print(f'{t0:7.1f} {" ".join(line)}')
