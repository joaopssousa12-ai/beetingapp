"""Final cream banner (no avatar) + cream version of logo 3 (14-12)."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = HERE + '/final_creme/'; os.makedirs(OUT, exist_ok=True)
F = '/home/user/beetingapp/tools/pipeline/brand/fonts/'
Y, K, G, OFF = (255, 214, 10), (10, 10, 10), (110, 110, 110), (246, 244, 238)
W, H = 1920, 750
# banner
im = Image.new('RGB', (W, H), OFF); d = ImageDraw.Draw(im); d.rectangle((0, 0, W, 14), fill=Y)
f = ImageFont.truetype(F + 'DMSerifDisplay-Regular.ttf', 230)
fs = ImageFont.truetype(F + 'Montserrat[wght].ttf', 44); fs.set_variation_by_axes([600])
cy = 440; s = 'mic drop'; w = d.textlength(s, font=f); wd = d.textlength('.', font=f); x = (W - w - wd) / 2
l, t, r, bt = d.textbbox((0, 0), s, font=f); y = cy - (bt - t) / 2 - t
d.text((x, y), s, font=f, fill=K); d.text((x + w, y), '.', font=f, fill=Y)
ss = ' '.join('STORIES WORTH WATCHING')   # letters spaced, words one gap apart
d.text(((W - d.textlength(ss, font=fs)) / 2, cy + (bt - t) / 2 + 50), ss, font=fs, fill=G)
im.save(OUT + 'fundo_perfil_creme.jpg', quality=95)
# logo 3 on cream: reuse the helpers from make_logos2.py
src = open(HERE + '/logos/make_logos2.py').read().split("f250, f210 = serif(250), serif(210)")[0]
src = src.replace("OUT = os.path.dirname(os.path.abspath(__file__)) + '/'", "OUT = ''")
g = {}; exec(src, g)
S = g['S']; Cr = OFF + (255,)
lg = Image.new('RGBA', (S, S), Cr); f250 = g['serif'](250)
blk = g['stack']([g['word']('mic', f250, g['K']), g['word']('drop', f250, g['K'])], 10); g['paste_c'](lg, blk, S / 2 - 60, S / 2)
g['paste_c'](lg, g['mic'](250, g['Y'], g['K'], tilt=-35), S / 2 - 60 + blk.width / 2 + 95, S / 2 + blk.height / 2 - 95)
lg.convert('RGB').save(OUT + 'foto_perfil_creme.png')
# preview: profile as TikTok shows it (banner, round avatar below)
pv = Image.new('RGB', (1080, 900), (255, 255, 255)); b = im.resize((1080, 422), Image.LANCZOS); pv.paste(b, (0, 0))
a = lg.convert('RGB').resize((260, 260), Image.LANCZOS); m = Image.new('L', (260, 260), 0); ImageDraw.Draw(m).ellipse((0, 0, 259, 259), fill=255)
ImageDraw.Draw(pv).ellipse((404, 316, 676, 588), fill=(255, 255, 255)); pv.paste(a, (410, 322), m)
ImageDraw.Draw(pv).ellipse((410, 322, 669, 581), outline=(220, 220, 220), width=2)
pv.save(OUT + 'preview_perfil.jpg', quality=90)
print('ok')
