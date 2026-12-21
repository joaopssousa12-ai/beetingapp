"""Render das 2 partes do Yamaguchi (1080x1920, 30 fps) + mistura de áudio + capas. Tudo local e grátis.
Uso: python3 tts.py && python3 make.py [1|2]
Áudio: voz 14a normalizada a -16 LUFS, Hidden Agenda (Kevin MacLeod, CC BY 4.0) a ~-25 LUFS com ducking,
música cortada nos 3 silêncios do guião (flash, 'Nagasaki', janela branca); master final a -18 LUFS / -1.5 dBTP."""
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D); sys.path.insert(0, os.path.dirname(D))
import scenes as S
from render2d import chunks, FONT

FW, FH, FPS = 1080, 1920, 30
MUSIC = os.path.join(D, 'm_Hidden_Agenda.mp3')          # cópia de tools/originais/cooper/m_Hidden_Agenda.mp3
CUT_SCENES = {'p1_05_flash', 'p1_14_reveal', 'p2_05_white'}   # entrada seca (sem crossfade)
TAIL = {1: 1.8, 2: 1.6}
F_CAP = ImageFont.truetype(FONT, 100)
F_LAB = ImageFont.truetype(FONT, 30)


def run(cmd):
    return subprocess.run(cmd, check=True, capture_output=True, text=True)


def overlay(im, part, t, caps):
    d = ImageDraw.Draw(im)
    lab = 'AI-GENERATED VOICE & ANIMATION'
    w = d.textlength(lab, font=F_LAB)
    d.rounded_rectangle([36, 40, 36 + w + 28, 90], radius=10, fill=(0, 0, 0))
    d.text((50, 46), lab, font=F_LAB, fill=(235, 235, 235))
    for c0, c1, txt in caps:
        if c0 <= t < c1:
            f2 = F_CAP; txt = txt.upper()
            while d.textlength(txt, font=f2) > FW - 120:
                f2 = ImageFont.truetype(FONT, f2.size - 6)
            d.text((FW / 2, 1330), txt, font=f2, fill=(255, 255, 255), anchor='mm', stroke_width=9, stroke_fill=(0, 0, 0))
            break
    return im


def scene_frame(tl, k, t, total):
    a = tl[k]['start'] - 0.15 if k else 0
    b = tl[k + 1]['start'] - 0.15 if k + 1 < len(tl) else total
    return S.SCENES[tl[k]['scene']](t - a, b - a), a


def render(part):
    P = os.path.join(D, 'p%d' % part)
    tl = json.load(open(os.path.join(P, 'timeline.json')))
    total = tl[-1]['end'] + TAIL[part]
    caps = chunks([ln for ln in tl if ln['scene'] != 'p1_15_card'])   # o cartão já diz PART 2 · TONIGHT
    out = os.path.join(P, 'video_noaudio.mp4')
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{FW}x{FH}', '-r', str(FPS),
                           '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for i in range(int(total * FPS)):
        t = i / FPS
        k = max(j for j, ln in enumerate(tl) if j == 0 or t >= ln['start'] - 0.15)
        im, a = scene_frame(tl, k, t, total)
        if k and t - a < 0.25 and tl[k]['scene'] not in CUT_SCENES and tl[k - 1]['scene'] not in CUT_SCENES:
            prev, _ = scene_frame(tl, k - 1, a - 0.001, total)
            im = Image.blend(prev, im, (t - a) / 0.25)
        im = overlay(im.resize((FW, FH), Image.BICUBIC), part, t, caps)
        ff.stdin.write(im.tobytes())
    ff.stdin.close(); ff.wait()
    return tl, total


def loud(path, filt=''):
    r = run(['ffmpeg', '-hide_banner', '-i', path, '-af', (filt + ',' if filt else '') + 'loudnorm=print_format=json', '-f', 'null', '-'])
    return json.loads(re.findall(r'\{[^{}]*\}', r.stderr, re.S)[-1])


def mix(part, tl, total):
    P = os.path.join(D, 'p%d' % part)
    sil = []
    for j, ln in enumerate(tl):
        if ln['scene'] in CUT_SCENES:
            a = ln['start'] - 0.1 if ln['scene'] == 'p1_14_reveal' else ln['end'] - 0.05   # 'Nagasaki': corta já na palavra
            sil.append((a, tl[j + 1]['start'] - 0.1))
    mute = ''.join(",volume=enable='between(t,%.2f,%.2f)':volume=0" % s for s in sil)
    m_off = {1: 0.0, 2: 0.0}[part]
    mi = float(loud(MUSIC)['input_i'])
    g_music = -25.0 - mi
    fc = (f"[0:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-2:LRA=11,apad=whole_dur={total:.2f}[v];"
          f"[v]asplit=2[v1][vsc];"
          f"[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim={m_off}:{m_off + total:.2f},asetpts=N/SR/TB,volume={g_music:.2f}dB,"
          f"afade=t=out:st={total - 2.5:.2f}:d=2.5{mute}[m];"
          f"[m][vsc]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=350[md];"
          f"[v1][md]amix=inputs=2:normalize=0:duration=first[mx]")
    pre = os.path.join(P, 'mix_pre.wav')
    run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(P, 'voice.wav'), '-i', MUSIC, '-filter_complex', fc, '-map', '[mx]',
         '-t', f'{total:.2f}', pre])
    m = loud(pre)
    ln = (f"loudnorm=I=-18:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
          f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000")
    final = os.path.join(P, 'Original_03_Yamaguchi_P%d.mp4' % part)
    run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(P, 'video_noaudio.mp4'), '-i', pre, '-af', ln, '-map', '0:v', '-map', '1:a',
         '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', final])
    return final, sil


def cover(part, tl, total):
    P = os.path.join(D, 'p%d' % part)
    scene, tt, l1, l2 = {1: ('p1_platform', 2.0, 'HE SURVIVED HIROSHIMA', 'THEN HE TOOK THE TRAIN HOME'),
                         2: ('p2_meeting', 1.5, '3 DAYS LATER', 'THE WINDOW TURNED WHITE')}[part]
    im = S.SCENES[scene](tt, 4.0).resize((FW, FH), Image.BICUBIC)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([60, 330, 300, 420], radius=14, fill=(236, 160, 60))
    d.text((180, 375), 'PART %d' % part, font=ImageFont.truetype(FONT, 66), fill=(20, 16, 13), anchor='mm')
    for y, txt, col in ((560, l1, (255, 255, 255)), (700, l2, (255, 214, 10))):
        f = ImageFont.truetype(FONT, 120)
        while d.textlength(txt, font=f) > FW - 100:
            f = ImageFont.truetype(FONT, f.size - 4)
        d.text((FW / 2, y), txt, font=f, fill=col, anchor='mm', stroke_width=10, stroke_fill=(0, 0, 0))
    overlay(im, part, -1, [])
    out = os.path.join(P, 'capa_P%d.jpg' % part)
    im.save(out, quality=92)
    return out


if __name__ == '__main__':
    S.prep()
    for part in ([int(a) for a in sys.argv[1:] if a.isdigit()] or [1, 2]):
        tl, total = render(part) if '--audio' not in sys.argv else (json.load(open(os.path.join(D, 'p%d' % part, 'timeline.json'))), None)
        total = total or json.load(open(os.path.join(D, 'p%d' % part, 'timeline.json')))[-1]['end'] + TAIL[part]
        final, sil = mix(part, tl, total)
        print(part, final, round(total, 2), 'silencios', sil, cover(part, tl, total))
