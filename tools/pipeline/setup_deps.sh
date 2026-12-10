#!/usr/bin/env bash
# setup_deps.sh: verifica as dependências Python do pipeline do Mic Drop e instala SÓ as que faltam,
# em versões fixas e testadas. Não altera nenhum ficheiro do pipeline.
# Uso: bash tools/pipeline/setup_deps.sh [python]   (por defeito: python3)
# Idempotente: se já estiver tudo instalado, não faz nada. Sai com código 1 se a validação final falhar.
PY="${1:-python3}"
OPENCV="opencv-python-headless==5.1.0.95"   # precisa de cv2.FaceDetectorYN (>=4.5.4)
WHISPER="faster-whisper==1.2.1"            # transcrição (words.py) e QC (prod/qc.py)

have() { "$PY" -c "$1" >/dev/null 2>&1; }

if have "import cv2; cv2.FaceDetectorYN"; then echo "ok    OpenCV já instalado"; else
  echo "falta OpenCV -> a instalar $OPENCV"; "$PY" -m pip install -q "$OPENCV"; fi
if have "import faster_whisper"; then echo "ok    faster-whisper já instalado"; else
  echo "falta faster-whisper -> a instalar $WHISPER"; "$PY" -m pip install -q "$WHISPER"; fi

# validação final
if "$PY" -c "import cv2, faster_whisper, numpy, PIL; cv2.FaceDetectorYN; print('validado: OpenCV', cv2.__version__, '| faster-whisper', faster_whisper.__version__)"; then
  exit 0
else
  echo "ERRO: dependências do pipeline não validadas"; exit 1
fi
