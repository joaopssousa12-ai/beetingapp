# music.py WAV... : AudioSet AST classifier per 5 s window (hop 5), report music-related probabilities
import sys,json,wave,numpy as np,torch
from transformers import ASTFeatureExtractor, ASTForAudioClassification
name='MIT/ast-finetuned-audioset-10-10-0.4593'
fe=ASTFeatureExtractor.from_pretrained(name); m=ASTForAudioClassification.from_pretrained(name).eval()
lab=m.config.id2label
MUS=[i for i,l in lab.items() if l in ('Music','Musical instrument','Singing','Song','Background music','Theme music','Jingle (music)','Piano','Guitar','Drum','Electronic music','Pop music','Soundtrack music','Synthesizer')]
torch.set_num_threads(4); out={}
for f in sys.argv[1:]:
    a=np.frombuffer(wave.open(f).readframes(10**9),np.int16).astype(np.float32)/32768
    rows=[]
    for st in range(0,max(1,len(a)-16000),16000*5):
        x=a[st:st+16000*5]
        if len(x)<16000: break
        with torch.no_grad(): p=torch.sigmoid(m(**fe(x,sampling_rate=16000,return_tensors='pt')).logits)[0]
        top=[(lab[i],round(float(p[i]),2)) for i in p.argsort(descending=True)[:3].tolist()]
        mus=max((float(p[i]),lab[i]) for i in MUS)
        rows.append((st/16000,round(mus[0],2),mus[1],top))
    out[f]=rows
    mx=max(rows,key=lambda r:r[1])
    print(f,'max music-type prob',mx[1],mx[2],'at',mx[0],'s', '| windows>0.3:',[(r[0],r[1],r[2]) for r in rows if r[1]>0.3],flush=True)
json.dump(out,open('work/music.json','w'),indent=0)
