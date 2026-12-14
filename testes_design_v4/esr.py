"""Real-ESRGAN x4plus on CPU, plain torch (no basicsr). usage: esr.py IN.png OUT.png [prescale]"""
import sys, torch, numpy as np, torch.nn as nn, torch.nn.functional as Fn
from PIL import Image
class RDB(nn.Module):
    def __init__(s, nf=64, gc=32):
        super().__init__()
        s.conv1 = nn.Conv2d(nf, gc, 3, 1, 1); s.conv2 = nn.Conv2d(nf + gc, gc, 3, 1, 1); s.conv3 = nn.Conv2d(nf + 2 * gc, gc, 3, 1, 1)
        s.conv4 = nn.Conv2d(nf + 3 * gc, gc, 3, 1, 1); s.conv5 = nn.Conv2d(nf + 4 * gc, nf, 3, 1, 1); s.lrelu = nn.LeakyReLU(0.2, True)
    def forward(s, x):
        x1 = s.lrelu(s.conv1(x)); x2 = s.lrelu(s.conv2(torch.cat((x, x1), 1))); x3 = s.lrelu(s.conv3(torch.cat((x, x1, x2), 1)))
        x4 = s.lrelu(s.conv4(torch.cat((x, x1, x2, x3), 1))); x5 = s.conv5(torch.cat((x, x1, x2, x3, x4), 1)); return x5 * 0.2 + x
class RRDB(nn.Module):
    def __init__(s, nf=64, gc=32):
        super().__init__(); s.rdb1, s.rdb2, s.rdb3 = RDB(nf, gc), RDB(nf, gc), RDB(nf, gc)
    def forward(s, x): return s.rdb3(s.rdb2(s.rdb1(x))) * 0.2 + x
class Net(nn.Module):
    def __init__(s, nf=64, nb=23, gc=32):
        super().__init__()
        s.conv_first = nn.Conv2d(3, nf, 3, 1, 1); s.body = nn.Sequential(*[RRDB(nf, gc) for _ in range(nb)]); s.conv_body = nn.Conv2d(nf, nf, 3, 1, 1)
        s.conv_up1 = nn.Conv2d(nf, nf, 3, 1, 1); s.conv_up2 = nn.Conv2d(nf, nf, 3, 1, 1); s.conv_hr = nn.Conv2d(nf, nf, 3, 1, 1); s.conv_last = nn.Conv2d(nf, 3, 3, 1, 1)
        s.lrelu = nn.LeakyReLU(0.2, True)
    def forward(s, x):
        f = s.conv_first(x); f = f + s.conv_body(s.body(f))
        f = s.lrelu(s.conv_up1(Fn.interpolate(f, scale_factor=2, mode='nearest'))); f = s.lrelu(s.conv_up2(Fn.interpolate(f, scale_factor=2, mode='nearest')))
        return s.conv_last(s.lrelu(s.conv_hr(f)))
torch.set_num_threads(max(1, torch.get_num_threads()))
net = Net(); sd = torch.load(__import__('os').path.dirname(__import__('os').path.abspath(__file__)) + '/RealESRGAN_x4plus.pth', map_location='cpu'); net.load_state_dict(sd.get('params_ema', sd)); net.eval()
im = Image.open(sys.argv[1]).convert('RGB')
if len(sys.argv) > 3: ps = float(sys.argv[3]); im = im.resize((int(im.width * ps), int(im.height * ps)), Image.LANCZOS)
x = torch.from_numpy(np.asarray(im).astype(np.float32) / 255).permute(2, 0, 1)[None]
T, P = 192, 12; _, _, h, w = x.shape; out = torch.zeros(1, 3, h * 4, w * 4)
with torch.no_grad():
    for y0 in range(0, h, T):
        for x0 in range(0, w, T):
            ya, xa = max(0, y0 - P), max(0, x0 - P); yb, xb = min(h, y0 + T + P), min(w, x0 + T + P)
            o = net(x[:, :, ya:yb, xa:xb]); oy, ox = (y0 - ya) * 4, (x0 - xa) * 4
            th, tw = min(T, h - y0) * 4, min(T, w - x0) * 4
            out[:, :, y0 * 4:y0 * 4 + th, x0 * 4:x0 * 4 + tw] = o[:, :, oy:oy + th, ox:ox + tw]
Image.fromarray((out[0].clamp(0, 1).permute(1, 2, 0).numpy() * 255).round().astype(np.uint8)).save(sys.argv[2]); print('ok', out.shape)
