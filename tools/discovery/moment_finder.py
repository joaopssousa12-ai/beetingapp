#!/usr/bin/env python3
"""EXPERIMENTAL PROTOTYPE (Mic Drop). Isolated: does not touch the production pipeline.

Finds candidate moments in a long audio or video file (podcast, special, talk show):
  1. Laughter/applause detection with AudioSet AST (MIT/ast-finetuned-audioset), 2 s windows, 1 s hop.
  2. Transcription with faster-whisper large-v3-turbo (word timestamps), the same model as the pipeline.
  3. Groups laughter peaks into "events", scores them (intensity x duration) and attaches the
     preceding 45 s of transcript (likely setup) plus the punchline (the last ~12 words before the laugh).
Output: JSON + Markdown table, ready for editorial evaluation by Claude (Master Brief / Playbook).

Usage: python3 -I moment_finder.py AUDIO_OR_VIDEO OUT_PREFIX [--no-asr] [--max-min N]
"""
import sys, json, wave, subprocess, os, time
import numpy as np

def to_wav(src, dst, max_min=None):
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', src, '-ac', '1', '-ar', '16000']
    if max_min: cmd += ['-t', str(max_min * 60)]
    subprocess.run(cmd + [dst], check=True)
    return np.frombuffer(wave.open(dst).readframes(10**10), np.int16).astype(np.float32) / 32768

def laughter_curve(a, win=2.0, hop=1.0):
    import torch
    from transformers import ASTFeatureExtractor, ASTForAudioClassification
    name = 'MIT/ast-finetuned-audioset-10-10-0.4593'
    fe = ASTFeatureExtractor.from_pretrained(name); m = ASTForAudioClassification.from_pretrained(name).eval()
    lab = m.config.id2label
    L = [i for i, l in lab.items() if l in ('Laughter', 'Giggle', 'Chuckle, chortle', 'Belly laugh', 'Snicker')]
    A = [i for i, l in lab.items() if l in ('Applause', 'Cheering', 'Clapping')]
    M = [i for i, l in lab.items() if l in ('Music', 'Singing', 'Song')]
    torch.set_num_threads(4); rows = []; sr = 16000; W, H = int(win * sr), int(hop * sr)
    starts = list(range(0, max(1, len(a) - W), H)); B = 16
    for k in range(0, len(starts), B):
        chunk = [a[s:s + W] for s in starts[k:k + B]]
        x = fe(chunk, sampling_rate=sr, return_tensors='pt')
        with torch.no_grad(): p = torch.sigmoid(m(**x).logits).numpy()
        for j, s in enumerate(starts[k:k + B]):
            rows.append((s / sr, float(p[j, L].max()), float(p[j, A].max()), float(p[j, M].max())))
    return rows

def events(rows, thr=0.25, gap=2.0):
    ev, cur = [], None
    for t, l, ap, mu in rows:
        v = max(l, ap)
        if v >= thr:
            if cur and t - cur['end'] <= gap: cur['end'] = t + 2; cur['peak'] = max(cur['peak'], v); cur['sum'] += v
            else:
                cur = {'start': t, 'end': t + 2, 'peak': v, 'sum': v}; ev.append(cur)
    for e in ev: e['score'] = round(e['sum'], 2); e['dur'] = round(e['end'] - e['start'], 1)
    return sorted(ev, key=lambda e: -e['score'])

def transcribe(audio):
    from faster_whisper import WhisperModel
    m = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=4)
    segs, _ = m.transcribe(audio, language='en', word_timestamps=True, beam_size=1, vad_filter=True,
                           condition_on_previous_text=False)
    return [(round(w.start, 2), round(w.end, 2), w.word.strip()) for s in segs for w in s.words]

def fmt(t): return f"{int(t // 60)}:{t % 60:04.1f}"

def main():
    src, out = sys.argv[1], sys.argv[2]; asr = '--no-asr' not in sys.argv
    mx = int(sys.argv[sys.argv.index('--max-min') + 1]) if '--max-min' in sys.argv else None
    T = {}; t0 = time.time(); wav = out + '.wav'; a = to_wav(src, wav, mx); T['decode_s'] = round(time.time() - t0, 1)
    cp = out + '.curve.json'
    if os.path.exists(cp): rows = json.load(open(cp)); T['laughter_s'] = 'cache'
    else:
        t0 = time.time(); rows = laughter_curve(a); T['laughter_s'] = round(time.time() - t0, 1); json.dump(rows, open(cp, 'w'))
    ev = events(rows); words = []
    if asr: t0 = time.time(); words = transcribe(a); T['asr_s'] = round(time.time() - t0, 1)
    cands = []
    for e in ev[:12]:
        setup = [w for w in words if e['start'] - 45 <= w[0] < e['start']]
        cands.append({**{k: e[k] for k in ('start', 'end', 'dur', 'peak', 'score')},
                      'clip_suggestion': [max(0, round(e['start'] - 45, 1)), round(e['end'] + 1.5, 1)],
                      'punchline': ' '.join(w[2] for w in setup[-12:]),
                      'setup_text': ' '.join(w[2] for w in setup)})
    res = {'source': src, 'audio_min': round(len(a) / 16000 / 60, 1), 'timing': T, 'n_events': len(ev),
           'music_windows_gt_0.5': sum(1 for r in rows if r[3] > 0.5), 'candidates': cands}
    json.dump(res, open(out + '.json', 'w'), indent=1); json.dump(words, open(out + '.words.json', 'w'))
    with open(out + '.md', 'w') as f:
        f.write(f"# Candidatos: {os.path.basename(src)}\n\nÁudio {res['audio_min']} min · tempos {T} · eventos de riso {len(ev)}\n\n")
        f.write("| # | Riso | Pico | Score | Corte sugerido | Punchline (últimas palavras antes do riso) |\n|---|---|---|---|---|---|\n")
        for i, c in enumerate(cands, 1):
            f.write(f"| {i} | {fmt(c['start'])}–{fmt(c['end'])} | {c['peak']:.2f} | {c['score']} | {fmt(c['clip_suggestion'][0])}–{fmt(c['clip_suggestion'][1])} | {c['punchline']} |\n")
    os.remove(wav); print(json.dumps({k: res[k] for k in ('audio_min', 'timing', 'n_events', 'music_windows_gt_0.5')}))

if __name__ == '__main__':
    main()
