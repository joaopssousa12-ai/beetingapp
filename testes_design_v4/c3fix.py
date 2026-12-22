"""Runs design3 C3 with captions mapped to the clip timeline (multi-segment safe), bleep-masked, hidden '~' words skipped.
usage: c3fix.py CID OUT CX NAME SHOW"""
import sys, json, os, re, subprocess
P='/home/user/beetingapp/tools/pipeline/prod'
cid,out,cx,name,show=sys.argv[1:6]
C=json.load(open(P+'/clips.json')); c=C[cid]
sm=[];off=0.0
for a,b in c['segs']: sm.append((a,b,off)); off+=b-a
def to_out(t):
    for a,b,o in sm:
        if a-1e-6<=t<b+1e-6: return o+(t-a)
pat=[re.compile(p,re.I) for p in c.get('bleep',[])]
mask=lambda t: re.sub(r'(?i)^([^aeiou]*)[aeiou]', lambda m: m.group(1)+'*', t, count=1)
rows=[]
for ln in open(f'{P}/caps/{cid}.tsv'):
    ln=ln.rstrip('\n')
    if not ln or ln.startswith('#'): continue
    a,b,t=ln.split('\t'); a=float(a); b=float(b)
    if t=='//' or t.startswith('~'): continue
    oa,ob=to_out(a),to_out(min(b,a+3))
    if oa is None:
        for sa,sb,so in sm:
            if sa-0.3<=a<sa and b>sa: oa=so; ob=to_out(min(b,sb-0.01)); break
    if oa is None: continue
    if ob is None: ob=oa+0.3
    if any(p.search(t) for p in pat): t=mask(t)
    rows.append(f'{oa:.3f}\t{ob:.3f}\t{t}')
x=cid+'_x'
open(f'{P}/caps/{x}.tsv','w').write('\n'.join(rows)+'\n')
for src,dst in [(f'{P}/work/{cid}_cut.mkv',f'{P}/work/{x}_cut.mkv'),(f'{P}/work/img/{cid}_cover.jpg',f'{P}/work/img/{x}_cover.jpg')]:
    if os.path.lexists(dst): os.remove(dst)
    os.symlink(src,dst)
cc=dict(c); cc['segs']=[[0.0,off]]
C=json.load(open(P+'/clips.json')); C[x]=cc; json.dump(C,open(P+'/clips.json','w'),indent=1,ensure_ascii=False)
try:
    r=subprocess.run(['python3','/home/user/beetingapp/testes_design_v4/design3.py',x,'C3',out,cx,'auto',name,show],cwd=P,capture_output=True,text=True)
    print(r.stdout[-300:],r.stderr[-500:])
finally:
    C=json.load(open(P+'/clips.json')); C.pop(x,None); json.dump(C,open(P+'/clips.json','w'),indent=1,ensure_ascii=False)
    for f in [f'{P}/caps/{x}.tsv',f'{P}/work/{x}_cut.mkv',f'{P}/work/img/{x}_cover.jpg']:
        if os.path.lexists(f): os.remove(f)
