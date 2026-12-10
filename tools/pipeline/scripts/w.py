import json,sys
w=json.load(open(sys.argv[1]))
for r in sys.argv[2:]:
    a,b=map(float,r.split('-'))
    print(f'[{a}-{b}]',' '.join(f'{t}@{s:.1f}' for s,e,t in w if a<=s<=b))
