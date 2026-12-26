---
name: edicao
description: Produz os clips do Mic Drop a partir de candidatos validados - transcrição, escolha dos segmentos (abertura no acontecimento, nunca cortar o essencial), decisão de Parte 1/2, hook, legendas EN palavra a palavra, render, loudness e QC técnico. Usar para editar, refazer legendas ou fazer o QC de clips.
---

# edicao: clips, legendas, hooks e QC

## Passo 0: regras
1. Ler `.claude/skills/ronda/REGRAS.md`, em especial N0, N1 3.4–3.5 e os conflitos C1, C2 e C6.
2. Ler as Diretrizes §5 (produção e entrega) e, no `tools/growth/LEARNINGS.md`, "O que funcionou" e "O que não funcionou".
3. **Aprendizagens (REGRAS §3.8):** ler "Aplicar na próxima ronda" (marcadas `edicao`) e os testes ativos da ronda no "Registo de experiências".

## Regras editoriais da edição
- **Nunca cortar o essencial da história** (N1). Quem vê tem de perceber a história sem ter visto o original.
- **Duração:** 60–75 s é uma **hipótese** de edição, não uma obrigação (N1, 10-12). O princípio é a duração mínima que preserva o contexto, a progressão e o payoff.
  - Os dados (N5) mostram quedas fortes em clips longos com início lento.
  - Também mostram que uma história forte longa pode funcionar (Phil Collins, 187 s).
- **Partes:**
  - Se a história não cabe sem cortar o essencial: **Parte 1/2**, e a Parte 1 acaba num cliffhanger.
  - Se parecer precisar de 3 partes: **parar e perguntar ao utilizador** (conflito C2). Não decidir sozinho.
- **Abertura no acontecimento ou na tensão.** Não abrir com setup lento nem com cartão estático.
- **Clips: sem narração nem voz de IA** (N0; originais à parte, ver REGRAS «Atualização 19-12»). A história é contada pelo próprio clip.
- **Hook:** frase curta **retirada da própria história**, entre aspas, no campo `hook` já existente (mesmo tamanho e posição). Sem elementos novos.
- **Chip:** `PESSOA × PROGRAMA`, em maiúsculas.
- **Legendas:** inglês, palavra a palavra, revistas. Corrigir erros da transcrição; asteriscos em palavrões fortes (por exemplo `d***!`).
- **Linguagem pouco clara** (por exemplo, outra língua mal transcrita): retirar essas legendas em vez de inventar texto.

## Aplicar e testar melhorias (REGRAS §3.8)
- **Em todos os clips:** aplicar as aprendizagens [CONFIRMADO] sobre o hook, a abertura, os cortes, o ritmo e a duração.
- **Só nos clips designados para teste:**
  - mudar **uma variável**: a frase do hook, o ponto de abertura, a densidade dos cortes, o ritmo (pausas e silêncios) ou a duração;
  - manter o resto igual aos clips de comparação;
  - gravar a variante no spec: `"test": "T#:variante"`. Fica no `clips.json` e é só registo, não muda o render.
- **Limites:** nunca cortar o essencial para testar uma duração. Nunca acrescentar elementos visuais novos nem narração.
- **O template do pipeline não se testa:** posição do hook, chip, barra e legendas. Mudanças aí são propostas para aprovação.

## Pipeline (preservado, não alterar)
`P` = `/home/user/beetingapp/tools/pipeline` (versionado; ver `$P/README.md`). Confirmar primeiro com `bash $P/check_env.sh` (Passo 1 da skill `ronda`). Os caminhos `engine/src/...` do spec são relativos a `$P`.

1. **Transcrição** (em background):
   ```bash
   mkdir -p $P/engine/src $P/prod/work && cd $P/engine/src && nohup python3 -E -s /home/user/beetingapp/tools/discovery/autopilot/words.py r{N}_<id>.mp4 ... > $P/prod/work/words_r{N}.log 2>&1 &
   ```
   Gera `<nome>.words.json`.
2. **Ler a transcrição:** `python3 $P/scripts/tx.py f.words.json` (frases com o tempo) e `python3 $P/scripts/w.py f.words.json A-B ...` (palavra@tempo para cortes exatos).
3. **Spec JSON** em `$P/prod/work/r{N}_<id>.json` (fora do git; os parâmetros finais ficam no `clips.json`):
   ```json
   {"r{N}_<id>": {"file": "R{N}_{NN}_<Fonte>_<Pessoa>_<Titulo>.mp4", "src": "engine/src/r{N}_<ytid>.mp4",
     "segs": [[ini, fim], ...], "hook": "\"...\"", "chip": "PESSOA × PROGRAMA",
     "fix": {"^regex$": "substituto"},
     "cover": {"t": ..., "xs": ..., "z": ..., "y0": ..., "name": "...", "title": "LINHA1|LINHA2", "v": 2}}}
   ```
   - Nas partes, o ficheiro é `R{N}_{NN}_P1_...` e na capa `"name": "Part 1"` (ou "Nome · Part 1").
   - Os parâmetros da capa são definidos pela skill `capas`.
4. **Gerar legendas:** `cd $P && python3 scripts/mk.py prod/work/r{N}_<id>.json` → escreve `prod/caps/<ID>.tsv` e atualiza `prod/clips.json`.
   - As palavras entram se `a >= seg_start - 0.3`, por isso **aparecem palavras soltas na fronteira**: ajustar o início do segmento ou apagar as linhas no tsv.
   - Os `fix` regex podem afetar outras palavras: confirmar.
   - Montantes: juntar as linhas que começam por ",000" ao token anterior.
   - **Edições manuais ao tsv:** fazê-las depois do `mk.py`. Voltar a correr o `mk.py` apaga-as.
5. **Render (OBRIGATÓRIO a seguir: c3fix.py + check_c3.py, formato novo C3/L23; nunca entregar legendas antigas amarelas):** `cd $P/prod && python3 prod.py <ID> all` (em background para clips longos).
   - `final` refaz só o final, incluindo a capa no primeiro frame, **e reaproveita o corte `work/<ID>_cut.mkv`**. Se os segmentos mudaram, usar `all`: um corte antigo deixa áudio a mais depois do último frame (aconteceu no R17_03 entregue).
   - Saída em `prod/final/<file>`; capa em `prod/work/img/<ID>_cover.jpg`.

   - **Desde 26-12, usar o render direto no formato aprovado:** `cd $P && python3 scripts/render_l23.py ID CX "Nome" "Programa"`. Faz corte, áudio, capa e C3/L23 de uma vez e nunca deixa em `final/` um clip com as legendas antigas. Com o corte retocado à mão, juntar `--keep-cut`. Depois: `python3 scripts/check_c3.py ID`.

## QC técnico (obrigatório, por clip)
- **Folha de frames:** `bash $P/scripts/qc.sh FILE OUT.jpg` (a linha de loudness deste script não imprime: medir com o comando abaixo ou com `cd $P/prod && python3 qc.py <ID>`). Ver o enquadramento, as legendas, o chip, o hook e se não há logótipo ou legendas da fonte a colidir.
- **Loudness:** `ffmpeg -nostats -i f -af ebur128 -f null - 2>&1 | grep ' I:' | tail -n 1` → alvo **−18 LUFS** (±0,5).
- **Duração:** `ffprobe -v error -show_entries stream=codec_type,duration -of csv=p=0 f`. A diferença entre o vídeo e o áudio tem de ser ≤0,2 s.
- **Texto das legendas:** ler o texto completo do tsv (`awk -F'\t' '{printf "%s ", $3}'`) e procurar palavras soltas, erros e frases cortadas.
- **História:** confirmar que o essencial está todo lá e que não há lacunas lógicas, como uma referência a algo cortado. Se houver, reportar e propor Parte 1/2.
- **Nota de shell:** `tail -2 a b` falha; usar `tail -n 2`.

## Saída
Clips em `$P/prod/final/`, com QC "OK" ou problemas objetivos. Depois segue-se a skill `capas` e a entrega da `ronda`.

## Nunca
- Alterar clips já aprovados sem autorização.
- Usar narração ou voz de IA em clips de terceiros.
- Acrescentar elementos visuais novos.
- Alterar o `prod.py` ou outras peças do pipeline sem autorização.

## Enquadramento por plano e capa exata (26-12)
- `"cxk": [[t_corte, cx], ...]` no spec: centro horizontal por plano (tempo já no corte). Usar sempre que a fonte alterna close-ups e planos de dois. Sem `cxk`, vale o CX único.
- `"exact": 1` no bloco `cover`: usa o frame `t` tal como pedido (sem procurar o mais nítido em ±2 s). Confirmar a olho os olhos abertos e a nitidez.
- Uma foto da lenda que a fonte mostre por instantes pode ficar no ecrã enquanto se diz o nome (retocar `work/ID_cut.mkv` e render com `--keep-cut`).
- Confirmar a sincronia dos cortes antes do render: nunca correr dois cortes do mesmo clip ao mesmo tempo.
