# cover2.py SRC T XS OUT "NAME" "TITLE" STYLEJSON
import sys,subprocess,io,json
from PIL import Image,ImageDraw,ImageFont
src,t,xs,out,name,title,st=sys.argv[1:8]; xs=float(xs); S=json.loads(st)
if S.get('v',1)==2:   # estilo v2 (aprovado R13): só clips novos; v1 abaixo fica intacto
    import runpy; sys.argv=[__file__]+sys.argv[1:]; runpy.run_path(__file__.replace('cover2.py','cover2_v2.py'),run_name='__main__'); sys.exit(0)
raw=subprocess.run(['ffmpeg','-v','error','-ss',t,'-i',src,'-frames:v','1','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
from PIL import ImageFilter
fr0=Image.open(io.BytesIO(raw)).convert('RGB'); W,H=1080,1920; z=S.get('z',0.72)
k=H/fr0.height; big=fr0.resize((int(fr0.width*k),H),Image.LANCZOS); bx=(big.width-W)//2
im=big.crop((bx,0,bx+W,H)).filter(ImageFilter.GaussianBlur(40)).convert('RGBA')
dk=Image.new('RGBA',(W,H),(0,0,0,110)); im.alpha_composite(dk)
fh=int(H*z); k2=fh/fr0.height; fr=fr0.resize((int(fr0.width*k2),fh),Image.LANCZOS)
cx=fr.width/2+xs*(fr.width-W)/2; cx=max(W/2,min(fr.width-W/2,cx)); fg=fr.crop((int(cx-W/2),0,int(cx+W/2),fh))
y0=S.get('y0',110); im.paste(fg,(0,y0))
g=Image.new('L',(1,H))
for y in range(H): g.putpixel((0,y),int(max(0,min(235,(y-800)/650*235))))
sh=Image.new('RGBA',(W,H),(0,0,0,255)); sh.putalpha(g.resize((W,H))); im.alpha_composite(sh)
F='brand/fonts/'; Y=(255,214,10,255); WH=(255,255,255,255); BK=(0,0,0,255)
def fit(font,txt,maxw,size):
    while size>30 and ImageFont.truetype(font,size).getlength(txt)>maxw: size-=4
    return ImageFont.truetype(font,size)
lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay); y=S.get('y',1160)
nm=S.get('name','marker')
if nm=='chip':
    f1=fit('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',name.upper(),860,S.get('ns',46)); w=int(f1.getlength(name.upper()))+70; h=f1.size+34
    d.rounded_rectangle((W//2-w//2,y-h//2,W//2+w//2,y+h//2),radius=h//2,fill=Y); d.text((W//2,y),name.upper(),font=f1,fill=(17,17,17,255),anchor='mm'); y+=h//2+20
elif nm!='none':
    f1=fit(F+nm,name,900,S.get('ns',115)); d.text((W//2,y),name,font=f1,fill=S.get('nc',WH) if isinstance(S.get('nc'),list) else WH,anchor='mm',stroke_width=6,stroke_fill=BK); y+=int(f1.size*0.6)
up=S.get('upper',True); lines=(title.upper() if up else title).split('|')
for i,l in enumerate(lines):
    f2=fit(F+S['tf'],l,S.get('tw',960),S.get('ts',190)); col=Y if i==len(lines)-1 else WH
    y+=int(f2.size*0.55); d.text((W//2,y),l,font=f2,fill=col,anchor='mm',stroke_width=S.get('sw',8),stroke_fill=BK); y+=int(f2.size*0.5)
if S.get('bar',True): d.rounded_rectangle((W//2-300,y+18,W//2+300,y+34),radius=8,fill=Y)
lay=lay.rotate(S.get('rot',4),center=(W//2,1300),resample=Image.BICUBIC); im.alpha_composite(lay)
b=Image.open('brand/A_badge.png').convert('RGBA'); b=b.resize((int(b.width*0.8),int(b.height*0.8))); im.alpha_composite(b,(W-b.width-40,300))
im.convert('RGB').save(out,quality=90)
