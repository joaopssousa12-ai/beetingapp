# rms.py SRC T [win] : RMS dB in 40ms bins around T (source time)
import sys,subprocess,numpy as np
src,t=sys.argv[1],float(sys.argv[2]); w=float(sys.argv[3]) if len(sys.argv)>3 else 0.8
raw=subprocess.run(['ffmpeg','-v','error','-ss',str(t-w),'-t',str(2*w),'-i',src,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
a=np.frombuffer(raw,np.int16).astype(np.float32)/32768; n=int(sys.argv[4]) if len(sys.argv)>4 else 640
out=[]
for i in range(0,len(a)-n,n):
    db=20*np.log10(np.sqrt(np.mean(a[i:i+n]**2))+1e-9); out.append(f'{t-w+i/16000:.2f}:{db:.0f}')
print(' '.join(out))
