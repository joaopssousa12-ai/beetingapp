# qc.py ID... : technical + transcript QC of finals
import sys,json,subprocess,re,difflib,wave,numpy as np
from faster_whisper import WhisperModel
C=json.load(open('clips.json')); m=None; rep={}
def sh(c): return subprocess.run(c,capture_output=True,text=True)
for cid in sys.argv[1:]:
    c=C[cid]; f='final/'+c['file']; r={}
    p=json.loads(sh(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,bit_rate,sample_rate,channels,profile,pix_fmt:format=duration,bit_rate','-of','json',f]).stdout)
    v=[s for s in p['streams'] if s['codec_name']=='h264'][0]; a=[s for s in p['streams'] if s['codec_name']=='aac'][0]
    r['video']=f"{v['width']}x{v['height']} {v['r_frame_rate']} {v['codec_name']} {v['profile']} {v['pix_fmt']} {int(v['bit_rate'])//1000} kbps"
    r['audio']=f"{a['codec_name']} {a['sample_rate']} Hz {a['channels']}ch {int(a['bit_rate'])//1000} kbps"
    r['duration']=round(float(p['format']['duration']),2)
    e=sh(['ffmpeg','-nostdin','-ss','0.1','-i',f,'-map','0:a','-af','ebur128=peak=true','-f','null','-']).stderr
    s=e[e.rfind('Summary:'):]
    r['loudness_I']=re.search(r'I:\s+(-?[\d.]+) LUFS',s).group(1); r['true_peak']=re.search(r'Peak:\s+(-?[\d.]+) dBFS',s).group(1); r['LRA']=re.search(r'LRA:\s+(-?[\d.]+) LU',s).group(1)
    # transcript of final vs captions
    sh(['ffmpeg','-v','error','-y','-ss','0.1','-i',f,'-ac','1','-ar','16000',f'work/{cid}_qc.wav'])
    if m is None: m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=4)
    au=np.frombuffer(wave.open(f'work/{cid}_qc.wav').readframes(10**9),np.int16).astype(np.float32)/32768
    segs,_=m.transcribe(au,language='en',word_timestamps=True,beam_size=5,condition_on_previous_text=False)
    got=[(round(x.start,2),x.word.strip()) for s_ in segs for x in s_.words]
    json.dump(got,open(f'work/{cid}_qc.json','w'))
    caps=[l.rstrip('\n').split('\t')[2] for l in open(f'caps/{cid}.tsv')]
    n=lambda x:re.sub(r"[^a-z0-9]",'',x.lower().lstrip('~'))
    A=[n(x) for x in caps]; B=[n(x[1]) for x in got]
    sm=difflib.SequenceMatcher(None,A,B,autojunk=False)
    r['match_ratio']=round(sm.ratio(),3)
    r['first_words']=' '.join(x[1] for x in got[:8]); r['last_words']=' '.join(x[1] for x in got[-8:])
    r['diffs']=[f"{got[j1][0] if j1<len(got) else '-'}s cap:{' '.join(caps[i1:i2])!r} heard:{' '.join(x[1] for x in got[j1:j2])!r}" for op,i1,i2,j1,j2 in sm.get_opcodes() if op!='equal']
    rep[cid]=r; print(cid,json.dumps(r,indent=1),flush=True)
old=json.load(open('work/qc.json')) if __import__('os').path.exists('work/qc.json') else {}
old.update(rep); json.dump(old,open('work/qc.json','w'),indent=1)
