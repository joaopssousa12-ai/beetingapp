---
name: capas
description: Seleciona frames e cria/verifica as capas do Mic Drop no estilo v2 aprovado - meio corpo, sem close-ups, sem desfocagem, cor natural sem dominante amarela, pessoa certa, verificação em tamanho real e na grelha do perfil. Usar sempre que um clip novo precisa de capa ou o utilizador pede para mudar uma capa.
---

# capas: frame, capa e verificação

## Passo 0: regras
1. Ler `.claude/skills/ronda/REGRAS.md`: N0, N1 3.6 e os conflitos C3, C4 e C10.
2. Ler as Diretrizes §7 (thumbnails) e, no `tools/growth/LEARNINGS.md`, "Capas, estilo v2" e o erro Kevin Bridges / David Mitchell.
3. **Resultados das capas anteriores (REGRAS §3.8):** ler "Aplicar na próxima ronda" (marcadas `capas`), os testes de capa no "Registo de experiências" e, no último relatório semanal, o que as capas dos clips do top e do bottom tinham em comum:
   - tipo de frame (expressão, olhar, uma ou duas pessoas);
   - título (palavras, curiosidade, nome);
   - legibilidade na grelha.

   **Ressalva:** a capa pesa pouco no "Para Ti", onde a maioria das views chega sem ver a capa, e mais na grelha do perfil. Não atribuir views à capa sem um teste.

## Regras aprovadas (não mudam sem autorização)
- **Estilo v2:**
  - amarelo `#FFD60A`, preto e branco;
  - Permanent Marker no nome e Anton no título;
  - selo do microfone a 0,6×;
  - tamanho e posição do texto atuais, subidos para não tapar as views da grelha.
  - **Não reduzir o texto.**
- **Meio corpo**, do peito ou da cintura para cima. **Sem close-ups**, sem zoom artificial e sem grandes planos da cara.
- **Nitidez inegociável:** nunca usar frames com motion blur nem desfocados. Sem frame bom, procurar outro momento.
- **Cor natural, sem dominante amarela** (nem na pele, nem no fundo desfocado).
- **Pessoa certa:** confirmar quem está no frame. Já aconteceram erros: Kevin Bridges, Max Fosh, Lisa Walker.
- **Evitar lower thirds e grafismos da fonte**, e partes que a edição original deixou no ecrã, quando há alternativa.
- **Título curto** (2–4 palavras), com o amarelo na linha-chave.
- **Partes:** no campo do nome, "Part 1" / "Part 2" (ou "Nome · Part 1").
- **Capas aprovadas não se alteram** sem autorização. As capas antigas (`v=1`) ficam como estão.

## Aprender sem sair do estilo v2
- **Pode variar e testar** (uma variável de cada vez, nos clips designados):
  - a escolha do frame: expressão, olhar ou momento;
  - o enquadramento, dentro do meio corpo;
  - as palavras do título e o nome.
- **Não pode variar sem aprovação:** cores, fontes, tamanho e posição do texto, selo, barra, nem nada do estilo v2 (N1).
- Uma ideia de capa vinda dos virais que saia do v2 vai para "Propostas para aprovação".

## Como escolher o frame
1. **Folha de candidatos:** `python3 $P/scripts/frames.py SRC t1 t2 ... OUT.jpg` (`P` = `/home/user/beetingapp/tools/pipeline`), com 8–14 tempos ao longo do segmento do clip. A nitidez só se compara dentro da mesma fonte.
2. **Preferir:**
   - planos médios em que a pessoa já aparece de meio corpo;
   - expressão natural e simpática, a olhar para a frente;
   - nos clips de rua, o frame que mostra a interação.
3. **Cuidado com o salto de plano:** o `cover2_v2.py` escolhe o frame mais nítido em ±2 s de `t`. Se nesse intervalo houver um corte para outro plano, pode saltar para ele. Aconteceu no Robin Williams: saltou para um plano aberto e o resultado foi uma cara ampliada e mole. Escolher `t` no meio de um plano estável de ≥4 s e confirmar o "frame" impresso.

## Parâmetros (por capa, no bloco `cover` do spec)
- `t`: tempo do frame.
- `xs`: centro horizontal (−1 a 1). Se o sujeito está na fração `p` da largura do frame: `xs = (p·w − w/2)/((w − 1080)/2)`, com `w = 1920·z/1080·1920` em 16:9.
- `z`: fração da altura que o vídeo ocupa. O valor por defeito do script (0,86) **é demasiado próximo para planos médios**. Para meio corpo:
  - **z 0,45–0,6 com `y0` 200–280**, quando a fonte é um plano médio ou próximo;
  - z mais alto só quando a fonte é um plano aberto e a pessoa continua nítida.
- `y0`: deslocamento vertical da imagem.
- `zoom`: não usar. O zoom num plano aberto dá uma imagem mole (rejeitado a 05-12).
- **Cor natural (opcional, desligada por defeito, não afeta capas antigas):**
  - `"ac": "lum"`: contraste só na luminância, sem a dominante que o autocontraste por canal cria em fundos azuis ou escuros.
  - `"cool": 0.06, "sat": 0.85`: retira o tom amarelo ou laranja da pele **e do fundo desfocado**.
  - Usar quando a capa sair amarelada. Comparar sempre com o frame original.

  > Estes três parâmetros foram acrescentados a 09-12 ao `cover2_v2.py` e à lista de chaves do `prod.py`, a pedido do utilizador (capa do Robin Williams). São opcionais e só atuam quando estão presentes no spec. Para confirmar que as capas aprovadas não mudam, usar a regressão `python3 $P/scripts/test_covers.py ID:capa_aprovada.jpg ...`.

## Gerar
- **Durante a ronda:** a capa é gerada pelo render da skill `edicao` (`prod.py <ID> all`), a partir do bloco `cover` do spec.
- **Testar variações sem render:**
  ```bash
  python3 -I tools/cover2.py <src> <t> <xs> OUT.jpg "Nome" "LINHA1|LINHA2" '{"name":"PermanentMarker.ttf","tf":"Anton.ttf","ts":190,"z":0.5,"y0":240,"v":2,"ac":"lum","cool":0.06,"sat":0.85}'
  ```
  Correr a partir de `$P`, porque as fontes da marca e o selo são relativos a essa pasta.
- **Mudar a capa de um clip já renderizado:**
  1. Atualizar o spec e voltar a correr `cd $P && python3 scripts/mk.py spec.json`. Atenção: isto regenera o tsv desse clip; reaplicar as edições manuais ao tsv, se as houver.
  2. Correr `cd $P/prod && python3 prod.py <ID> final` (usar `all` se os segmentos mudaram; ver a skill `edicao`). **A capa é o primeiro frame (0,1 s) do vídeo**, por isso este passo **altera o vídeo**.
  3. Só para clips **não aprovados**, ou com autorização explícita do utilizador.

## Verificação (obrigatória, antes de entregar)
1. **Tamanho real (1080×1920):** ver a imagem completa e um recorte da zona da cara. Confirmar:
   - nitidez;
   - meio corpo;
   - pessoa certa;
   - cor natural;
   - texto completo e legível;
   - nada importante nos ~270 px de baixo.
2. **Tamanho de telemóvel:** reduzir para 540 px (`ffmpeg -v error -y -i capa -vf scale=540:-1 out.jpg`) e confirmar a leitura.
3. **Grelha do perfil:** `python3 $P/scripts/gridcheck.py OUT capas...`. Ver o recorte da grelha: o texto e a pessoa devem ficar na zona central.
4. **Vídeo:** extrair o 1.º frame do clip final (`ffmpeg -i clip -frames:v 1 ...`) e confirmar que é a capa aprovada.
5. **Cópias:** `entrega_rondaN/capas/R{N}_{NN}_capa.jpg` e a grelha atualizada `capas/grelha_R{N}.jpg`.

## Nunca
- Close-ups, zoom artificial ou frames desfocados.
- Mudar as fontes, as cores, o tamanho ou a posição do texto.
- Gerar a cara de uma pessoa real com IA: risco de imitação e de rotulagem de conteúdo IA no TikTok.
- Alterar capas aprovadas sem autorização.
