# Pipeline de produção do Mic Drop

Motor de edição, capas e QC dos clips. Copiado a 10-12-2026 da pasta temporária da sessão, **sem mudar o comportamento**:
as 12 capas aprovadas das R16 e R17 saem iguais pixel a pixel e o render do R17_03 coincide nos frames e no volume.
A única alteração ao código é o caminho de `scripts/mk.py`, que deixou de estar fixo e passou a ser relativo a esta pasta.

## Estrutura
| Caminho | O que é |
|---|---|
| `prod/prod.py` | Render: `cd prod && python3 prod.py <ID> cut|frame|final|all`. O template é fixo: hook, legendas palavra a palavra, chip, barra, cartão "FOLLOW FOR PART N" e capa no 1.º frame (0,1 s) |
| `prod/clips.json` | Parâmetros de cada clip (fonte, segmentos, hook, chip, parte, capa, bleeps). Inclui o histórico das rondas |
| `prod/caps/` | Legendas `ID.tsv` (tempo da fonte, palavra) e correções `.fix` e `.extra` |
| `prod/qc.py` | QC técnico e de transcrição: `cd prod && python3 qc.py <ID>` (vídeo, áudio, LUFS, true peak, concordância legendas/fala) |
| `prod/joins.py`, `rms.py`, `vsheet.py`, `mkcaps.py`, `music.py` | Utilitários: cortes internos, RMS, folha de frames, legendas a partir de ASR, deteção de música (precisa de torch e transformers) |
| `prod/models/yunet.onnx` | Detetor de caras para o modo `crop` |
| `tools/cover2.py` → `tools/cover2_v2.py` | Capas. `v:2` é o estilo aprovado. Os parâmetros opcionais `ac`, `cool` e `sat` (cor natural, 09-12) estão **desligados por defeito** |
| `brand/` | Fontes da marca (Anton, Permanent Marker…) e selo `A_badge.png` |
| `scripts/mk.py` | `python3 scripts/mk.py spec.json`: escreve `prod/caps/ID.tsv` e `clips.json[ID]` |
| `scripts/tx.py`, `scripts/w.py` | Ler a transcrição (frases com tempo, ou palavras num intervalo) |
| `scripts/frames.py` | Folha de frames candidatos à capa, com a nitidez de cada um |
| `scripts/gridcheck.py` | Pré-visualização das capas como aparecem na grelha do perfil |
| `scripts/qc.sh` | Folha de contacto do clip final (e linha de loudness, ver "Problemas conhecidos") |
| `scripts/test_covers.py` | Teste de regressão: regera capas e compara-as com as capas aprovadas |
| `check_env.sh` | Verifica as dependências. Não instala nada |
| `setup_deps.sh` | Instala **só o que falta** (OpenCV 5.1.0.95, faster-whisper 1.2.1, versões fixas) e valida. Idempotente; não toca nos ficheiros do pipeline |

## Media (fora do git)
- **Fontes:** `engine/src/<id>.mp4`, com a transcrição ao lado em `<id>.words.json` (gerada por `../discovery/autopilot/words.py`).
- **Ficheiros de trabalho:** `prod/work/`.
- **Clips finais:** `prod/final/`.
- **Tudo isto está no `.gitignore`.** Os media são pesados e voltam a importar-se em cada sessão nova.

## Fluxo
```bash
bash tools/pipeline/check_env.sh
python3 tools/discovery/autopilot/words.py tools/pipeline/engine/src/<id>.mp4      # transcrição
cd tools/pipeline && python3 scripts/mk.py spec.json                               # legendas + config
cd prod && python3 prod.py <ID> all                                                # render (usar sempre "all" quando os segmentos mudam)
python3 qc.py <ID>                                                                 # QC
```

## Dependências
Nas sessões novas, o script de arranque do ambiente (aprovado a 10-12) instala o OpenCV e o faster-whisper se faltarem. Para o fazer à mão: `bash tools/pipeline/setup_deps.sh`, e depois `bash tools/pipeline/check_env.sh`.

Estão em `requirements.txt`: ffmpeg ≥6, fonts-inter (apt), Pillow, numpy, OpenCV com FaceDetectorYN e faster-whisper (modelo large-v3-turbo).

## Problemas conhecidos (encontrados no teste de 10-12, não corrigidos sem autorização)
1. **`scripts/qc.sh` não imprime o loudness.** Corre `ffmpeg -v error`, que esconde o resumo do loudnorm. Usar `prod/qc.py` para medir o LUFS.
2. **[Corrigido no R17_03 a 10-12]** **Correr só `final` reaproveita o corte `work/<ID>_cut.mkv`.** Se o corte for antigo, o áudio pode ficar mais longo do que o vídeo. Foi o que aconteceu no R17_03 entregue a 09-12, que tinha 2,5 s de áudio depois do último frame; foi substituído a 10-12. Quando os segmentos mudam, usar `all` e confirmar que a diferença entre a duração do vídeo e a do áudio é ≤0,2 s.
