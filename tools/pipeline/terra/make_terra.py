"""Teste 'Terra' (15-12): clips verticais simples de paisagens (fontes CC BY), sem musica.
usage: make_terra.py SRC OUT 'a-b@cx,a-b@cx,...' [TEXT] [VOICE_WAV VOICE_START]"""
import sys, subprocess, os, tempfile
src, out, shots = sys.argv[1], sys.argv[2], sys.argv[3]
text = sys.argv[4] if len(sys.argv) > 4 else ''
voice = sys.argv[5] if len(sys.argv) > 5 else ''
vstart = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
W, H, FPS, XF = 1080, 1920, 30, 0.5
parts = []
for s in shots.split(','):
    rng, _, cx = s.partition('@'); a, b = map(float, rng.split('-')); parts.append((a, b, float(cx or 0.5)))
inp, fc, labels = [], [], []
for i, (a, b, cx) in enumerate(parts):
    inp += ['-ss', str(a), '-t', str(b - a), '-i', src]
    fc.append(f"[{i}:v]crop=ih*9/16:ih:(iw-ih*9/16)*{cx}:0,scale={W}:{H}:flags=lanczos,unsharp=5:5:0.6,fps={FPS},format=yuv420p,setpts=PTS-STARTPTS[v{i}]")
# crossfades
cur, t = 'v0', parts[0][1] - parts[0][0]
for i in range(1, len(parts)):
    t -= XF
    fc.append(f"[{cur}][v{i}]xfade=transition=fade:duration={XF}:offset={t:.3f}[x{i}]"); cur = f'x{i}'
    t += parts[i][1] - parts[i][0]
total = t
if text:
    tf = tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False); tf.write(text); tf.close()
    fc.append(f"[{cur}]drawtext=fontfile=/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf:textfile={tf.name}:fontsize=76:fontcolor=white:shadowcolor=black@0.55:shadowx=2:shadowy=2:x=(w-text_w)/2:y=h*0.36:line_spacing=10:enable='between(t,0.6,{total-0.3:.2f})'[vt]"); cur = 'vt'
n = len(parts)
if voice:
    inp += ['-i', voice]
    fc.append(f"[{n}:a]adelay={int(vstart*1000)}:all=1,apad,atrim=0:{total:.3f},loudnorm=I=-16:TP=-1.5[a]")
else:
    inp += ['-f', 'lavfi', '-t', f'{total:.3f}', '-i', 'anullsrc=r=48000:cl=stereo']
    fc.append(f"[{n}:a]anull[a]")
cmd = ['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', f'[{cur}]', '-map', '[a]',
       '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', f'{total:.3f}', '-movflags', '+faststart', out]
subprocess.run(cmd, check=True); print('ok', out, round(total, 1), 's')
