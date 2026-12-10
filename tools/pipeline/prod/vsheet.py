# vsheet.py VIDEO OUT.jpg t1 t2 ... (vertical frames 216x384, 8 per row)
import sys,subprocess,io
from PIL import Image,ImageDraw,ImageFont
v,out=sys.argv[1],sys.argv[2]; ts=[float(x) for x in sys.argv[3:]]; ims=[]
for t in ts:
    raw=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',v,'-frames:v','1','-vf','scale=216:384','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
    im=Image.open(io.BytesIO(raw)).convert('RGB'); d=ImageDraw.Draw(im); d.rectangle((0,0,60,18),fill='black'); d.text((3,2),f'{t:.1f}',fill='yellow'); ims.append(im)
c=8; r=(len(ims)+c-1)//c; S=Image.new('RGB',(216*c,384*r),'gray')
for i,im in enumerate(ims): S.paste(im,((i%c)*216,(i//c)*384))
S.save(out,quality=85)
