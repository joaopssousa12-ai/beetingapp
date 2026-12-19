import json, soundfile as sf, numpy as np, sys
from kokoro_onnx import Kokoro
M='/home/user/beetingapp/tools/originais/models/'
k=Kokoro(M+'kokoro-v1.0.onnx', M+'voices-v1.0.bin')
d=json.load(open(sys.argv[1])); sr=24000; out=[]; t=0.3; tl=[]
out.append(np.zeros(int(sr*0.3)))
for ln in d['lines']:
    a,sr=k.create(ln['text'], voice='am_echo', speed=1.3, lang='en-gb')
    tl.append({'scene':ln['scene'],'text':ln['text'],'start':round(t,3),'end':round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(sr*0.35))]; t+=len(a)/sr+0.35
sf.write('voice.wav', np.concatenate(out), sr); json.dump(tl,open('timeline.json','w'),indent=1)
print(round(t,1),'s')
