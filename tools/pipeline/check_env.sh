#!/usr/bin/env bash
# check_env.sh — verifica se o pipeline do Mic Drop tem tudo o que precisa. Não instala nada.
cd "$(dirname "$0")"; ok=1
need(){ if eval "$2" >/dev/null 2>&1; then echo "ok    $1"; else echo "FALTA $1"; ok=0; fi; }
need ffmpeg "command -v ffmpeg"
need ffprobe "command -v ffprobe"
need "fonte Inter (fonts-inter)" "test -f /usr/share/fonts/opentype/inter/Inter-ExtraBold.otf && test -f /usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
need "Python Pillow" "python3 -c 'import PIL'"
need "Python numpy" "python3 -c 'import numpy'"
need "Python OpenCV + FaceDetectorYN" "python3 -c 'import cv2; cv2.FaceDetectorYN'"
need "Python faster-whisper" "python3 -c 'import faster_whisper'"
need "modelo de caras prod/models/yunet.onnx" "test -s prod/models/yunet.onnx"
need "fontes da marca (Anton, PermanentMarker)" "test -s brand/fonts/Anton.ttf && test -s brand/fonts/PermanentMarker.ttf"
need "selo brand/A_badge.png" "test -s brand/A_badge.png"
need "config prod/clips.json" "python3 -c 'import json;json.load(open(\"prod/clips.json\"))'"
need "transcritor ../discovery/autopilot/words.py" "test -f ../discovery/autopilot/words.py"
[ $ok = 1 ] && echo "PIPELINE PRONTO" || { echo "PIPELINE INCOMPLETO"; exit 1; }
