"""Voz 14a (Kokoro local am_echo, en-gb, 1.3x) para as 2 partes do Yamaguchi. Grátis, sem créditos.
Uso: python3 tts.py   -> p1/voice.wav, p1/timeline.json, p2/...
Silêncios do guião: gap maior depois do flash (p1_05), do 'Nagasaki' (p1_14) e da janela branca (p2_05)."""
import json, os, sys
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

D = os.path.dirname(os.path.abspath(__file__))
M = '/home/user/beetingapp/tools/originais/models/'
k = Kokoro(M + 'kokoro-v1.0.onnx', M + 'voices-v1.0.bin')
SIL = {'p1_05_flash': 1.2, 'p1_14_reveal': 1.1, 'p2_05_white': 1.3}   # segundos de silêncio depois da linha
LEAD = {'p1_06_ditch': 0.0, 'p2_06_floor': 0.0}

d = json.load(open(os.path.join(D, 'script.json')))
for part in d['parts']:
    out_dir = os.path.join(D, 'p%d' % part['part']); os.makedirs(out_dir, exist_ok=True)
    sr = 24000; t = 0.25; out = [np.zeros(int(sr * 0.25))]; tl = []
    for ln in part['lines']:
        a, sr = k.create(ln['text'], voice='am_echo', speed=1.3, lang='en-gb')
        gap = SIL.get(ln['scene'], 0.35)
        tl.append({'scene': ln['scene'], 'text': ln['text'], 'start': round(t, 3), 'end': round(t + len(a) / sr, 3),
                   'silence': ln['scene'] in SIL})
        out += [a, np.zeros(int(sr * gap))]; t += len(a) / sr + gap
    sf.write(os.path.join(out_dir, 'voice.wav'), np.concatenate(out), sr)
    json.dump(tl, open(os.path.join(out_dir, 'timeline.json'), 'w'), indent=1)
    print('part', part['part'], round(t, 1), 's')
