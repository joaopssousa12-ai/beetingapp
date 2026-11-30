import json,sys,os
sys.path.insert(0,'/home/user/beetingapp')
from tools.discovery.mdcat import ad_map as AM
d=json.load(open(sys.argv[1])); thr=float(os.environ.get('THR','0.3'))
segs,cur=d['segs'],d['curve']
ev=[]
for t,la,ap,mu,sp in cur:
    s=la+0.5*ap
    if s>=thr: ev.append([t,s])
mg=[]
for t,s in ev:
    if mg and t-mg[-1][1]<=15: mg[-1][1]=t; mg[-1][2]+=s
    else: mg.append([t,t,s])
mg.sort(key=lambda m:-m[2])
print(d['title'][:80], round(d['dur']/60,1),'min; ads', [(round(a),round(b)) for a,b in AM.ad_blocks(segs)])
for a,b,s in mg[:int(sys.argv[2]) if len(sys.argv)>2 else 10]:
    ctx=' '.join(x[3] for x in segs if a-40<=x[0]<=a+5)
    print(f"{int(a//60)}:{int(a%60):02d} sc={s:.1f} | {ctx[-330:]}")
