import importlib.util, os
from PIL import Image, ImageDraw, ImageFont
spec=importlib.util.spec_from_file_location('m',os.path.dirname(os.path.abspath(__file__))+'/mock.py'); m=importlib.util.module_from_spec(spec)
import sys; sys.argv=['x']
src_code=open(spec.origin).read().split('DES = [')[0]; exec(src_code, m.__dict__)
W,H,Y=m.W,m.H,m.Y
def full(c):
    src=Image.open(m.S+c['src']).convert('RGB'); w,h=src.size; cw=int(h*W/H)
    x0=int(min(max(c['cx']*w-cw/2,0),w-cw)); return src.crop((x0,0,x0+cw,h)).resize((W,H)).convert('RGBA')
def grad(im, top=True, bottom=True, a=200, hgt=520):
    g=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(g)
    for i in range(hgt):
        al=int(a*(1-i/hgt)**1.6)
        if top: d.line((0,i,W,i),fill=(0,0,0,al))
        if bottom: d.line((0,H-1-i,W,H-1-i),fill=(0,0,0,al))
    im.alpha_composite(g)
def f0(c):
    im=full(c); d=ImageDraw.Draw(im); m.caption(d,c['words'],c['act'],W//2,int(H*0.70)); m.chip(im,c['name'],W//2,int(H*0.70)+150); m.badge(im)
    d.rectangle((0,H-300,int(W*0.45),H-290),fill=Y); return im
def f1(c):
    im=full(c); grad(im); d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,6),fill=Y); d.rectangle((0,H-6,W,H),fill=Y)
    d.text((W//2,150),c['name'],font=m.font('Oswald[wght].ttf',48),fill='white',anchor='mm')
    d.text((W//2,200),c['show'],font=m.font('Oswald[wght].ttf',30),fill=Y,anchor='mm')
    m.caption(d,c['words'],c['act'],W//2,int(H*0.74)); return im
def f3(c):
    im=full(c); grad(im,top=False); d=ImageDraw.Draw(im); gy=int(H*0.70)-230
    d.rectangle((50,gy,62,gy+100),fill=Y)
    d.text((82,gy+30),c['name'],font=m.font('Oswald[wght].ttf',50),fill='white',anchor='lm',stroke_width=2,stroke_fill='black')
    d.text((82,gy+80),c['show'],font=m.font('Oswald[wght].ttf',30),fill=Y,anchor='lm',stroke_width=2,stroke_fill='black')
    m.caption(d,c['words'],c['act'],W//2,int(H*0.72)); m.badge(im); return im
def f4(c):
    im=full(c); grad(im,top=False,a=170); d=ImageDraw.Draw(im)
    m.caption(d,c['words'],c['act'],W//2,int(H*0.72))
    d.text((W//2,int(H*0.72)+80),f"— {c['name'].title()}",font=m.font('Lora[wght].ttf',36),fill='white',anchor='mm',stroke_width=2,stroke_fill='black')
    m.badge(im,y=90,x=(W-int(Image.open(m.BADGE).width*0.5))//2,sc=0.5); return im
def f5(c):
    im=full(c); grad(im,top=True,bottom=True,a=150,hgt=380); d=ImageDraw.Draw(im)
    f=m.font('Anton.ttf',44); tw=int(f.getlength(c['name']))+60
    d.rectangle((0,170,tw+40,240),fill=Y); d.text((40+tw//2-20,205),c['name'],font=f,fill='#111',anchor='mm')
    d.text((tw+60,205),c['show'],font=m.font('Oswald[wght].ttf',30),fill='white',anchor='lm',stroke_width=2,stroke_fill='black')
    m.caption(d,c['words'],c['act'],W//2,int(H*0.72)); d.rectangle((0,H-12,int(W*0.45),H),fill=Y); m.badge(im); return im
out=m.S+'out/'
for name,fn in [('F0_atual_ecra_inteiro',f0),('F1_cinema_ecra_inteiro',f1),('F3_noticiario_ecra_inteiro',f3),('F4_minimal_ecra_inteiro',f4),('F5_separador_ecra_inteiro',f5)]:
    ims=[fn(c).convert('RGB') for c in m.CLIPS]
    sh=Image.new('RGB',(3*540+40,960+90),(20,20,20)); dd=ImageDraw.Draw(sh)
    dd.text((20,45),name.split('_',1)[1].replace('_',' ').upper(),font=m.font(m.INTER,40),fill=Y,anchor='lm')
    for i,im in enumerate(ims): sh.paste(im.resize((540,960)),(10+i*550,90))
    sh.save(out+name+'.jpg',quality=88)
print('ok')
