# joins.py ID : frames just before/after each internal cut in the final (sheet), + same-shot test
import sys,json,subprocess,io
from PIL import Image,ImageDraw
import numpy as np
cid=sys.argv[1]; c=json.load(open('clips.json'))[cid]; f='final/'+c['file']
offs=[];o=0.1
for sg in c['segs'][:-1]: o+=sg[1]-sg[0]; offs.append((o,sg[1]))
def fr(t):
    raw=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',f,'-frames:v','1','-vf','crop=1080:608:0:656,scale=480:270','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
    return Image.open(io.BytesIO(raw)).convert('RGB')
rows=[]
for T,src in offs:
    a,b=fr(T-0.07),fr(T+0.04)
    mad=float(np.mean(np.abs(np.asarray(a.convert('L'),np.float32)-np.asarray(b.convert('L'),np.float32))))
    rows.append((T,src,a,b,mad)); print(f'join at {T:.2f}s (source {src}) mad={mad:.1f}', 'SAME SHOT (jump cut)' if mad<12 else 'shot change')
S=Image.new('RGB',(960,270*len(rows)))
for i,(T,src,a,b,m) in enumerate(rows):
    S.paste(a,(0,i*270));S.paste(b,(480,i*270));d=ImageDraw.Draw(S);d.text((5,i*270+5),f'{T:.2f}s src {src} mad {m:.0f}',fill='yellow')
S.save(f'sheets/joins_{cid}.jpg',quality=80)
