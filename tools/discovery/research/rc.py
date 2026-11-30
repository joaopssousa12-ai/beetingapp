import json,sys
d=json.load(open(sys.argv[1])); segs=d['segs']
st=next((s[0] for s in segs if 'red chair' in s[3].lower() and s[0]>d['dur']*0.6),None)
en=next((s[0] for s in segs if st and s[0]>st and ('good night' in s[3].lower() or 'huge thanks' in s[3].lower() or 'huge thank you' in s[3].lower())),d['dur'])
print(d['title'][:70],'| red chair',st,'->',en)
if st: print('|'.join(f"{int(s[0]//60)}:{int(s[0]%60):02d} {s[3]}" for s in segs if st-5<=s[0]<=en))
