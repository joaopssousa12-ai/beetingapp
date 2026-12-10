# mkcaps.py ID ASRJSON OFFSET A B : asr words (+offset -> source time) in [A,B] -> caps/ID.tsv, applying caps/ID.fix
# fix lines: T|old words|new words   (replaces the run of words starting nearest T; new may be '~' to hide, or '//' to force block break)
import sys,json,re,os
cid,f,off,a,b=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5])
w=[]
for s,e,t in json.load(open(f)):
    if not (a-0.05<=s+off<=b): continue
    if t[:1] in "-'." and len(t)>1 and w: w[-1][2]+=t; w[-1][1]=e+off; continue
    w.append([s+off,e+off,t])
def norm(x): return re.sub(r"[^a-z0-9']",'',x.lower())
fx=f'caps/{cid}.fix'; miss=[]
if os.path.exists(fx):
    for ln in open(fx):
        ln=ln.strip()
        if not ln or ln.startswith('#'): continue
        T,old,new=ln.split('|'); T=float(T); ow=old.split()
        cands=[i for i in range(len(w)-len(ow)+1) if all(norm(w[i+k][2])==norm(ow[k]) for k in range(len(ow)))]
        if not cands: miss.append(ln); continue
        i=min(cands,key=lambda i:abs(w[i][0]-T))
        if abs(w[i][0]-T)>4: miss.append(ln+'  (far)'); continue
        s,e=w[i][0],w[i+len(ow)-1][1]
        if new=='~': rep=[[x[0],x[1],'~'+x[2]] for x in w[i:i+len(ow)]]
        else:
            nw=new.split(); d=(e-s)/len(nw)
            rep=[[x[0],x[1],nw[k]] for k,x in enumerate(w[i:i+len(ow)])] if len(nw)==len(ow) else [[s+k*d,s+(k+1)*d,t] for k,t in enumerate(nw)]
        w[i:i+len(ow)]=rep
ex=f'caps/{cid}.extra'
if os.path.exists(ex):  # explicit replacement rows: 'DEL a b' removes words starting in [a,b]; 's e word' adds
    for ln in open(ex):
        p=ln.split()
        if not p or p[0].startswith('#'): continue
        if p[0]=='DEL': w=[x for x in w if not (float(p[1])<=x[0]<=float(p[2]))]
        else: w.append([float(p[0]),float(p[1]),' '.join(p[2:])])
    w.sort(key=lambda x:x[0])
with open(f'caps/{cid}.tsv','w') as o:
    for s,e,t in w: o.write(f'{s:.2f}\t{e:.2f}\t{t}\n')
print(cid,len(w),'words; MISSING FIXES:' if miss else '', *miss, sep='\n' if miss else ' ')
