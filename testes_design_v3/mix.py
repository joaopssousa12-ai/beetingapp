import importlib.util, os
from PIL import Image, ImageDraw
spec=importlib.util.spec_from_file_location('m',os.path.dirname(os.path.abspath(__file__))+'/mock.py'); m=importlib.util.module_from_spec(spec)
exec(open(spec.origin).read().split('DES = [')[0], m.__dict__)
fspec=importlib.util.spec_from_file_location('f',os.path.dirname(os.path.abspath(__file__))+'/full.py'); f=importlib.util.module_from_spec(fspec)
exec(open(fspec.origin).read().split("out=m.S+'out/'")[0], f.__dict__)
W,H,Y=m.W,m.H,m.Y
def nameshow(d, cy):
    pass
def label(d,c,cy):
    d.text((W//2,cy),c['name'],font=m.font('Oswald[wght].ttf',46),fill='white',anchor='mm',stroke_width=3,stroke_fill='black')
    d.text((W//2,cy+46),c['show'],font=m.font('Oswald[wght].ttf',30),fill=Y,anchor='mm',stroke_width=3,stroke_fill='black')
def a(c):  # padrão atual (vídeo + fundo desfocado), nome/programa estilo cinema no lugar do chip
    src=Image.open(m.S+c['src']).convert('RGB'); im=m.bg(src).convert('RGBA')
    v=m.band(src,c['cx'],0.57); y=(H-v.height)//2; im.paste(v,(0,y)); d=ImageDraw.Draw(im)
    m.caption(d,c['words'],c['act'],W//2,y+int(v.height*0.70)); label(d,c,y+v.height-75); m.badge(im)
    d.rectangle((0,y+v.height+30,int(W*0.45),y+v.height+40),fill=Y); return im
def b(c):  # mesmo, em ecrã inteiro
    im=f.full(c); f.grad(im,top=False,a=170,hgt=600); d=ImageDraw.Draw(im)
    m.caption(d,c['words'],c['act'],W//2,int(H*0.70)); label(d,c,int(H*0.70)+130); m.badge(im)
    d.rectangle((0,H-300,int(W*0.45),H-290),fill=Y); return im
out=m.S+'out/'
for name,fn in [('T1_atual_nome_cinema',a),('T2_ecra_inteiro_nome_cinema',b)]:
    ims=[fn(c).convert('RGB') for c in m.CLIPS]
    sh=Image.new('RGB',(3*540+40,960+90),(20,20,20)); dd=ImageDraw.Draw(sh)
    dd.text((20,45),name.split('_',1)[1].replace('_',' ').upper(),font=m.font(m.INTER,40),fill=Y,anchor='lm')
    for i,im in enumerate(ims): sh.paste(im.resize((540,960)),(10+i*550,90))
    sh.save(out+name+'.jpg',quality=88); ims[1].save(out+name+'_full.jpg',quality=90)
print('ok')
