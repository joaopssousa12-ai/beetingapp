import json,sys
d=json.load(open('r4/r4_tx.json')); x=d[int(sys.argv[1])]; r=float(sys.argv[2]) if len(sys.argv)>2 else 90
c=float(sys.argv[3]) if len(sys.argv)>3 else x['t_audio_hit']
print(x['show'],'|',x['title'][:60],'| v',x['t_video']//60,':',x['t_video']%60,'| hit',int(x['t_audio_hit']//60),':',int(x['t_audio_hit']%60),x['how'],x['words'][:6])
print('  >>',' || '.join(t.replace('\n',' ')[:150] for t in x['texts'][:2]))
for s in x['segs']:
    if abs(s[0]-c)<=r: print(f"{int(s[0]//60)}:{int(s[0]%60):02d} {s[3]}")
