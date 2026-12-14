"""Logo 3 preview + 'mic drop' pill / hashtag marks for the cover+clip test (14-12).
usage: make_brand_test.py BASE_COVER OUTDIR"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
base_cover, OUTD = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
F = '/home/user/beetingapp/tools/pipeline/brand/fonts/'
Y, K, Wt = (255, 214, 10, 255), (12, 12, 12, 255), (255, 255, 255, 255)


def serif(size, wght=900):
    f = ImageFont.truetype(F + 'PlayfairDisplay[wght].ttf', size)
    f.set_variation_by_axes([wght]); return f


def mic(h, col=Y, line=K, tilt=0):
    w = int(h * 0.62)
    im = Image.new('RGBA', (w * 3, h * 3), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx, top = w * 1.5, h; hw, hh = h * 0.30, h * 0.56
    d.rounded_rectangle((cx - hw / 2, top, cx + hw / 2, top + hh), radius=hw / 2, fill=col)
    lw = max(2, int(h * 0.045))
    for k in (0.30, 0.47, 0.64):
        y = top + hh * k; d.line((cx - hw / 2 + lw, y, cx - hw * 0.05, y), fill=line, width=lw)
    t = max(3, int(h * 0.075))
    d.arc((cx - hw * 0.95, top + hh * 0.25, cx + hw * 0.95, top + hh * 1.17), 0, 180, fill=col, width=t)
    d.line((cx, top + hh * 1.17, cx, top + h * 0.92), fill=col, width=t)
    d.line((cx - hw * 0.6, top + h * 0.95, cx + hw * 0.6, top + h * 0.95), fill=col, width=t)
    im = im.rotate(-tilt, resample=Image.BICUBIC); return im.crop(im.getbbox())


def word(t, f, col):
    tmp = ImageDraw.Draw(Image.new('RGBA', (1, 1))); l, tp, r, b = tmp.textbbox((0, 0), t, font=f)
    im = Image.new('RGBA', (r - l, b - tp), (0, 0, 0, 0)); ImageDraw.Draw(im).text((-l, -tp), t, font=f, fill=col); return im


def mark(h, txt=K):
    """one-line logo 3: 'mic drop' + falling mic as the full stop."""
    wm = word('mic drop', serif(int(h * 0.62)), txt); mm = mic(int(h * 0.95), Y, K, tilt=-35)
    im = Image.new('RGBA', (wm.width + mm.width + 4, max(wm.height, mm.height)), (0, 0, 0, 0))
    im.alpha_composite(wm, (0, im.height - wm.height)); im.alpha_composite(mm, (wm.width + 4, im.height - mm.height + int(h * 0.04)))
    return im


def pill(h=64):
    m = mark(h); p = Image.new('RGBA', (m.width + int(h * 0.9), h), (0, 0, 0, 0))
    ImageDraw.Draw(p).rounded_rectangle((0, 0, p.width - 1, h - 1), radius=h // 2, fill=Wt)
    p.alpha_composite(m, ((p.width - m.width) // 2, (h - m.height) // 2)); return p


# logo 3 preview: big + profile size
S = 1080
lg = Image.open(HERE + 'logo6_03.png').convert('RGBA')
mask = Image.new('L', (S, S), 0); ImageDraw.Draw(mask).ellipse((0, 0, S, S), fill=255)
c = Image.new('RGBA', (S, S), (0, 0, 0, 0)); c.paste(lg, (0, 0), mask)
pv = Image.new('RGB', (1500, 760), (232, 232, 232))
big = c.resize((700, 700), Image.LANCZOS); pv.paste(big, (30, 30), big)
for i, sz in enumerate((200, 110, 64)):
    sm = c.resize((sz, sz), Image.LANCZOS); pv.paste(sm, (800 + i * 240, 300), sm)
pv.save(OUTD + '/logo3_preview.jpg', quality=92)

# cover F with the new mark
cv = Image.open(base_cover).convert('RGBA'); p = pill()
cv.alpha_composite(p, ((1080 - p.width) // 2, 1920 - 320)); cv.convert('RGB').save(OUTD + '/capa_F_logo3.jpg', quality=93)

# clip overlays (1080x1920 transparent): pill under the image, or a hashtag
ov = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); p = pill(66); ov.alpha_composite(p, ((1080 - p.width) // 2, 1545)); ov.save(OUTD + '/ov_pill.png')
ov = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); hf = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf', 46)
d = ImageDraw.Draw(ov); t = '#micdrop'; w = d.textlength(t, font=hf); d.text(((1080 - w) / 2, 1548), t, font=hf, fill=Y)
ov.save(OUTD + '/ov_hashtag.png')
print('ok')
