import json,sys
d=json.load(open('hotspot_tx.json')); i=int(sys.argv[1]); x=d[i]
print(x['show'],'|',x['title'][:60],'| hit',int(x['t_audio_hit']//60),':',int(x['t_audio_hit']%60),x['how'])
for s in x['segs']:
    if abs(s[0]-x['t_audio_hit'])<=float(sys.argv[2] if len(sys.argv)>2 else 200): print(f"{int(s[0]//60)}:{int(s[0]%60):02d} {s[3]}")
