# MIC DROP — Produção das Rondas 1 e 2: entrega e controlo de qualidade

**Data:** 28/11/2026
**Estado:** 11 vídeos exportados **para a tua revisão**.
- Nada publicado nem agendado.
- Nenhuma automação ativada.
- Nenhum material original alterado.

**Direitos:** **todos por verificar.** A publicação num canal oficial não autoriza a republicação. A edição, as legendas, o crédito e a marca Mic Drop não resolvem os direitos. Nenhum destes vídeos é apresentado como autorizado ou sem risco.

### Convenções
- **[V]** verificado: transcrição, energia do áudio ou fotogramas.
- **[NC]** não confirmado.
- **Tempos** em minutos:segundos do vídeo original.

---

## 0. O que mudou em relação às decisões aprovadas

Nenhum candidato, corte ou decisão editorial foi alterado por iniciativa minha. Estas alterações foram feitas por necessidade técnica ou de exatidão e precisam do teu OK:

| # | Vídeo | Alteração | Porquê |
|---|---|---|---|
| 1 | **R2-05 Off Menu** | **Chip "ED GAMBLE × OFF MENU"** em vez de "JAMES ACASTER × OFF MENU" | Os fotogramas mostram o **Ed Gamble** (sweat azul) em grande plano a falar durante quase toda a história (4:26–4:50). O James Acaster aparece a ouvir (4:47). A minha indicação anterior de que quem contava era o Acaster estava **errada** [V, fotogramas; voz não confirmada por áudio]. **Fica pendente: não marco este vídeo como concluído até decidires.** |
| 2 | R2-05 Off Menu | Convidada | O gráfico da própria fonte diz "OFF MENU / SARA COX" [V]. **Não usei** o nome no chip, no hook nem nas legendas. |
| 3 | **C01 Lucas Connolly** | Início **5:48.0** (e não 5:40.4) | Os 3 modelos de transcrição confirmam que "I was a big nerd" começa aos 5:48.2. O valor 5:40.4 era o fim da frase anterior: entre os dois há ~8 s de riso da piada anterior. O ponto narrativo é o mesmo. |
| 4 | C01 | Hook "what his moms found after his dumpster dive" | O hook proposto ("…in his backpack") prometia algo que o vídeo não diz: as mães encontram a coleção em casa, não na mochila. |
| 5 | **C02 McIntyre** | **Letterbox** (imagem 16:9 inteira) em vez de recorte vertical | A fonte tem elementos que o recorte cortava a meio ou sobrepunha às legendas: a caixa de texto "HOW ENGLISH WOULD SOUND IF SILENT LETTERS WEREN'T SILENT" (0:00–0:07), o gráfico do especial e o "Watch on iPlayer" (canto superior direito) e o logótipo BBC. O Playbook manda usar letterbox para televisão. |
| 6 | C02 P2 | Fim **4:31.55** (e não 4:35.0) | A partir de 4:31.6 a fonte passa para o cartão final da BBC e do iPlayer ("Subscribe"). O riso e a vénia a seguir a "half past the hour" ficam no vídeo. |
| 7 | C03 Jimmy Carr | Início **2:09.9** (e não 2:09.3) | Às 2:09.3 ainda está o riso da piada anterior. Às 2:09.9 o 1.º fotograma mostra o Carr e a fala começa 1,2 s depois. |
| 8 | R2-04 Lorre P1 | Início **0:26.8** (e não 0:27.2) | Começar aos 0:27.2 cortava "You know" a meio. Às 0:26.8 há silêncio [V, energia do áudio]. |
| 9 | R2-04 Lorre | Hook "Chuck Lorre on trying to reach his hero Randy Newman" | O hook proposto dizia "cold-called", mas no vídeo o Lorre diz "I didn't cold-call Randy". |
| 10 | R2-01 Gretzky | Início **0:21.98** e fim **1:56.46** | O início fica exatamente em "I got a great Hulk Hogan story", como pediste. O fim fica logo depois de "They got his kids" e antes de "Are you the most famous Wayne" [V]. |
| 11 | **R2-03 Fielder P2** | **Corte B5 reposto** (4:39.2–4:51.1) | Pela tua regra, verifiquei cada junção. A B5 juntava dois momentos do **mesmo grande plano** do Nathan: era um salto visual evidente (folha de junções). Repus o segmento, que inclui as ironias do Kimmel sobre a velocidade. Não acrescentei cortes novos. |
| 12 | Partes 1 | Ecrã "FOLLOW FOR PART 2" **depois** do conteúdo | O ecrã não é colocado por cima dos últimos 2,2 s: são acrescentados 2,2 s com o último fotograma congelado. Assim a revelação final da Parte 1 ("it's Randy Newman", "a powdery substance in it") não fica tapada. O design do ecrã é o mesmo. |

---

## 1. Ficheiros entregues

Pasta: `scratchpad/prod/final/` (enviados no chat). Os vídeos não estão no repositório git porque são ficheiros grandes.

| Ronda | Ficheiro |
|---|---|
| 1 | `R1_C01_LucasConnolly_MagicCards.mp4` |
| 1 | `R1_C02_McIntyre_SilentLetterDay_P1.mp4` |
| 1 | `R1_C02_McIntyre_SilentLetterDay_P2.mp4` |
| 1 | `R1_C03_JimmyCarr_SpareAThought.mp4` |
| 1 | `R1_C06_GarySimons_TipToTip.mp4` |
| 2 | `R2_05_OffMenu_BornInABubble.mp4` |
| 2 | `R2_04_ChuckLorre_RandyNewman_P1.mp4` |
| 2 | `R2_01_Gretzky_HulkHogan.mp4` |
| 2 | `R2_04_ChuckLorre_RandyNewman_P2.mp4` |
| 2 | `R2_03_NathanFielder_P1.mp4` |
| 2 | `R2_03_NathanFielder_P2.mp4` |

**Comum a todos os vídeos [V, ffprobe]:**
- **Vídeo:** 1080×1920, 30 fps, H.264 High, yuv420p, CRF 17 (preset slow).
- **Áudio:** AAC, 48 kHz, estéreo, ~192 kbps.
- **Capa:** estilo A nos primeiros 0,1 s.
- **Marca:** chip amarelo, barra de progresso, legendas palavra a palavra (máximo 3 palavras por bloco, também limitadas pela largura) e hook no topo.
- **Qualidade de origem:** o áudio das fontes é AAC a 128 kbps; os 192 kbps de saída não acrescentam qualidade.
- **Sem ampliação:** nenhuma fonte foi ampliada artificialmente.
  - Letterbox: 1920 ou 1280 → 1080 de largura (redução).
  - Recorte vertical: 1100 px de largura → 1080 (redução ligeira).

---

## 2. Ficha por vídeo

### RONDA 1

#### C01 — Lucas Connolly, "Magic cards, a dumpster and my moms"
- **Ficheiro:** 77,2 s · 1080×1920 · 30 fps · ~3,5 Mbps.
- **Tempos usados:** **5:48.0 → 7:05.08**. Acaba no riso depois de "…my moms can't read.", antes de "Years later". Sem cortes internos.
- **Enquadramento:** recorte vertical, reenquadrado plano a plano pela posição da cara.
- **Legendas:**
  - Revistas e fiéis ao áudio; **"porn" sem máscara** (opção a).
  - "in" acrescentado ("put it in my backpack"), confirmado pelo modelo large-v3.
  - "I uh" do início escondido [NC].
  - Retirei um "YEARS" que aparecia no último fotograma: a palavra começa depois do corte.
- **Áudio:** −18,1 LUFS, pico real −3,1 dBTP.
  - Transcrição do ficheiro final: abre em "I was a big nerd growing up" e fecha em "my moms can't read."
- **Pendente:** nada técnico.
  - Risco editorial e de distribuição (tema sexual falado e a palavra "porn" no ecrã): identificado, **não quantificado**, sem garantia de recomendação.
- **Direitos:** por verificar (Don't Tell Comedy).

#### C02 P1 — Michael McIntyre, "Silent Letter Day"
- **Ficheiro:** 94,7 s (92,4 s de conteúdo + 2,2 s de ecrã final) · ~1,4 Mbps · letterbox.
- **Tempos usados:** **0:00.0 → 1:32.42**. Acaba em "Knuckles, knuckles."
- **Legendas:** as letras pronunciadas de propósito estão escritas com a grafia normal ("A HOUR", "KNIFE"). Escondidas [NC]:
  - "How?" (0:16);
  - "You'd" (1:27).
- **Áudio:** −18,1 LUFS, −3,3 dBTP.
- **Elementos da fonte preservados:** caixa de texto inicial, logótipo BBC, gráfico do especial e "Watch on iPlayer".
- **Direitos:** por verificar. Risco elevado [HIPÓTESE]: produção BBC.

#### C02 P2 — Michael McIntyre, "Silent Letter Day"
- **Ficheiro:** 179,3 s · ~1,7 Mbps · letterbox.
- **Tempos usados:** **1:32.42 → 4:31.55**. Começa exatamente onde acaba a P1.
- **Legendas:**
  - "So" acrescentado no início (confirmado por 2 transcrições).
  - Usei a palavra certa onde a transcrição escreveu a pronúncia: knife, cutlery, cupboard, scissors, listen, lasagna e autumn ("Ottoman").
  - **Escondidas [NC]:**
    - "I haven't heard this all day";
    - "we'll go for wireless";
    - "your heart" ×3 (provavelmente "yoghurt");
    - "And Father";
    - a frase "Is there use scissors to grab the wrapping paper?";
    - "signed out" ×2;
    - "You should have gnome";
    - "have you";
    - "This is Lazagda".
  - O áudio está completo; só o texto no ecrã é omitido nesses pontos.
- **Áudio:** −18,0 LUFS, −3,1 dBTP.
- **Duração:** não foi encurtada por ser longa.
- **Direitos:** por verificar (BBC).

#### C03 — Jimmy Carr, "spare a thought for his children"
- **Ficheiro:** 27,4 s · ~4,9 Mbps.
- **Tempos usados:** **2:09.9 → 2:37.2**. Acaba no riso depois de "for fuck's sake", antes de "Have a guess".
- **Bip:** "fuck's" bipado no áudio e escrito "F*CK'S" na legenda [V: a transcrição do final ouve "****"].
- **Enquadramento:** o plano lateral (Carr à esquerda, público à direita) foi ajustado à mão para o Carr ficar em imagem.
- **Áudio:** −18,0 LUFS, −5,1 dBTP.
- **Direitos:** por verificar.

#### C06 — Gary Simons, "tip to tip"
- **Ficheiro:** 123,1 s · ~3,2 Mbps.
- **Tempos usados:** **0:00.0 → 2:03.0**. Acaba no riso depois do callback "Tip to tip?".
- **Cortes:** **nenhum**. O segmento 1:16–2:01 está intacto. O hook não fala das marchas.
- **Enquadramento:**
  - Recorte vertical reenquadrado por plano.
  - Nos primeiros 7 s a fonte tem uma legenda de nome ("DON'T TELL COMEDY | GARY SIMONS · presented by Squatch"). O recorte deixa-a **totalmente** de fora, em vez de a cortar a meio. A autoria fica no chip.
- **Legendas escondidas [NC]:**
  - "I don't know what I'm trying to do" (0:52);
  - "I'd ever" (1:21);
  - "They're mixing in the back of the bus" (1:41; provavelmente "They make us sit…");
  - "Someone in" antes de "Montgomery?" (provavelmente "Selma to"). Não escrevi "Selma": seria inventar.
- **Áudio:** −18,1 LUFS, −2,0 dBTP.
- **Direitos:** por verificar.

### RONDA 2

#### R2-05 — Off Menu, "born in a bubble" — **NÃO CONCLUÍDO (chip pendente)**
- **Ficheiro:** 47,5 s · ~1,4 Mbps · letterbox, com o plano de 3 pessoas inteiro.
- **Tempos usados:** **4:19.75 → 5:07.1**. Acaba em "That's perfect." Não estendi até 5:09.3: a seguir vem outra fala, não riso. Sem cortes internos.
- **Chip:** "ED GAMBLE × OFF MENU" (ver secção 0, ponto 1). Se confirmares o James Acaster, ou preferires um chip neutro só com "OFF MENU", refaço o vídeo em ~5 min.
- **Legendas escondidas [NC]:**
  - "Okay, nice." (só 1 modelo ouviu);
  - "That's" e "It's" em "…genius".
  - Não atribuo falas a ninguém.
- **Áudio:** −18,0 LUFS, −2,0 dBTP.
- **Direitos:** por verificar.

#### R2-04 P1 — Chuck Lorre e Randy Newman
- **Ficheiro:** 127,3 s (125,0 s de conteúdo + 2,2 s de ecrã final) · ~2,6 Mbps · letterbox.
- **Tempos usados:** **0:26.8 → 2:31.8**. Acaba em "He goes, it's Randy Newman." — "Oh my God." [V].
- **Nomes corrigidos:** Sail Away, 12 Songs, Warner Bros. Records, Chuck Levine, L.A.
- **Escondidas [NC]:**
  - "Oh, my God. And I" (0:38: um modelo ouve "gosh. He");
  - "relay";
  - "you're wow".
- **Logótipo Allstate:** preservado. O letterbox foi escolhido para preservar os planos de grupo, não para mostrar ou esconder o logótipo.
- **Áudio:** −17,9 LUFS, −3,5 dBTP.
- **Direitos:** por verificar.

#### R2-01 — Wayne Gretzky e Hulk Hogan
- **Ficheiro:** 94,6 s · ~2,0 Mbps · letterbox.
- **Tempos usados:** **0:21.98 → 1:56.46**. Sem cortes internos.
- **Preservados:** a foto do Hulk Hogan inserida e o ecrã dividido. Nada da marca fica por cima: hook, legendas e chip estão fora da imagem.
- **Legendas:**
  - Bollea, presents, Terry e "came out", e acrescentado "you got my car, my presents. So I" (os modelos large-v3 e small concordam).
  - Escondidas [NC]:
    - "let me eat" (halfway);
    - "and" antes de Christmas;
    - "it's all cold".
- **Hook:** "Wayne Gretzky says he swapped cars with Hulk Hogan" (atribuído).
- **Áudio:** −18,0 LUFS, −6,0 dBTP.
- **Direitos:** por verificar.

#### R2-04 P2 — Chuck Lorre e Randy Newman
- **Ficheiro:** 105,1 s · ~2,5 Mbps · letterbox.
- **Tempos usados:** **2:32.4 → 4:17.38**. Começa em "And I went, are you shitting me? Who is this?" e acaba em "Jim Croce." — "Yeah, yeah, yeah, yeah." [V].
- **Continuidade:** a P2 começa 0,6 s depois do fim da P1. Esse intervalo é silêncio [V].
- **"shitting" e "bullshit":** sem bip e sem máscara, como decidiste.
- **Áudio:** −18,0 LUFS, −3,1 dBTP.
- **Direitos:** por verificar.

#### R2-03 P1 — Nathan Fielder (Versão B)
- **Ficheiro:** 176,9 s (174,5 s de conteúdo + 2,2 s de ecrã final) · ~1,7 Mbps · letterbox · fonte 720p (aceite).
- **Tempos e cortes:** **0:48.86 → 4:21.30**. Cortes B1–B4 nos pontos de silêncio:

  | Corte | Removido |
  |---|---|
  | B1 | 0:54.16–0:59.08 |
  | B2 | 1:16.02–1:28.36 |
  | B3 | 2:09.02–2:21.62 |
  | B4 | 3:03.785–3:11.85 |

- **Junções:** as 4 coincidem com mudanças de plano (grande plano ↔ plano a dois). Não há saltos.
- **Preservados:** a foto do fato e o logótipo abc.
- **Acaba em** "…a powdery substance in it." e no "Mm-hmm" do Kimmel.
- **Legendas:** escondido [NC] "I singer for your produces the photo" (provavelmente "I sent your producer the photo").
- **Áudio:** −18,0 LUFS, −2,0 dBTP.
- **Direitos:** por verificar. Risco elevado [HIPÓTESE]: ABC.

#### R2-03 P2 — Nathan Fielder (Versão B, com B5 reposto)
- **Ficheiro:** 201,2 s · ~1,7 Mbps · letterbox · fonte 720p (aceite).
- **Tempos e cortes:** **4:21.86 → 8:03.30**.

  | Corte | Estado |
  |---|---|
  | B5 | **reposto** (ver secção 0, ponto 11) |
  | B6 | aplicado: 5:22.46–5:29.44, com transição de 0,25 s no riso |
  | B7 | aplicado: 6:28.34–6:41.80 |
  | B8 | aplicado: o vídeo acaba no payoff |

- **Junções:** B6 e B7 coincidem com mudanças de plano.
- **Preservados:** o silêncio do polícia e a tensão antes da revelação.
- **Acaba em** "…I've never been so relieved to find out I was holding a human remains" e no riso.
- **Legendas:**
  - "ashes" reposto: a palavra-chave faltava num dos modelos.
  - Escondidos [NC]: "saying" (5:15) e "Firstly".
  - "info" usado em vez de "like in like".
- **Hook:** "Part 2: what was in the baggie" (atribuído ao Fielder pelo chip; não é apresentado como facto).
- **Áudio:** −18,1 LUFS, −1,8 dBTP. A transcrição do final abre em "And I'm like, all right…" e fecha no payoff.
- **Direitos:** por verificar. Risco elevado [HIPÓTESE]: ABC.

---

## 3. Como verifiquei (e o que não consegui verificar)

- **Transcrição:** 3 modelos (Whisper small, large-v3-turbo e large-v3).
  - Onde discordam, a legenda fica escondida [NC] ou usa o texto em que pelo menos 2 modelos concordam.
  - Os nomes foram revistos à mão.
- **Cortes:** cada ponto de corte foi colocado num mínimo de energia do áudio (sem cortar palavras).
  - Depois **transcrevi cada ficheiro final** e comparei com as legendas.
  - As primeiras e últimas palavras ouvidas coincidem com as previstas em todos os vídeos.
- **Junções:** folhas com os fotogramas antes e depois de cada junção (Fielder P1 e P2).
- **Enquadramento e marca:** folhas de fotogramas de cada vídeo final e uma folha com as 11 capas.
- **Música:** classificador AudioSet (AST) em janelas de 5 s em todos os excertos.
  - **Nenhuma música detetada**: probabilidade máxima 0,15, no McIntyre; o limiar de alerta era 0,3.
- **Limitação: não consigo ouvir os ficheiros.** A verificação de áudio é automática (transcrição, loudness EBU R128, pico real, classificador). Antes de publicar, convém ouvires cada vídeo com auscultadores, sobretudo nas junções do Fielder (transições de 30 ms; 250 ms em B6).
- **Volume:** todos os vídeos estão a −18 LUFS (±0,1) e com pico real ≤ −1,8 dBTP.

## 4. Pendentes que dependem de ti

1. **R2-05:** confirmar o chip: ED GAMBLE (recomendado pelas provas), JAMES ACASTER ou só OFF MENU.
2. Aprovar as alterações da secção 0, em particular:
   - o letterbox do McIntyre;
   - o início do C01;
   - o B5 reposto.
3. Capas das partes:
   - as P1 do Lorre e do Fielder não têm "PART 1" (as da McIntyre têm);
   - a capa da Fielder P2 diz "WHAT WAS IN THE BAGGIE" (a proposta era "THE WRONG SUITCASE · PART 2").

   Se quiseres uniformizar, refaço só as capas.
4. **Direitos:** continuam todos por verificar.

---

## 5. Atualização pós-revisão (28/11/2026)

### 5.1 Ficheiros efetivamente alterados (4 de 11)

| Ficheiro | Alteração | Verificação contra a versão anterior |
|---|---|---|
| `R2_05_OffMenu_BornInABubble.mp4` | Chip passa a **"OFF MENU"**. Sem nomes de apresentadores nem da convidada. | Áudio **idêntico ao bit** (PCM descodificado igual). Duração igual (47,5 s). A imagem só muda na faixa do chip. Resto: diferença média ≤ 0,7/255 (ruído de re-encode, invisível). |
| `R2_04_ChuckLorre_RandyNewman_P1.mp4` | Capa: "HE CALLED / RANDY NEWMAN · PART 1" | Áudio idêntico ao bit. Duração igual (127,3 s). Só a capa (0,1 s) muda. |
| `R2_03_NathanFielder_P1.mp4` | Capa: "THE WRONG / SUITCASE · PART 1" | Áudio idêntico ao bit. Duração igual (176,9 s). Só a capa muda. |
| `R2_03_NathanFielder_P2.mp4` | Capa: "THE WRONG / SUITCASE · PART 2" | Áudio idêntico ao bit. Duração igual (201,2 s). Só a capa muda. |

**Não alterados** (são os mesmos ficheiros da entrega anterior):
- C01;
- C02 P1 e P2;
- C03;
- C06;
- R2-01;
- R2-04 P2.

**Confirmação:** nenhum outro corte, tempo, áudio, legenda ou elemento visual foi modificado. As capas mantêm o estilo A e o template não mudou.

**Nota sobre a capa do Lorre P1:** para caber "RANDY NEWMAN · PART 1" na largura, a 2.ª linha fica com letra mais pequena do que nas outras capas (regra automática de ajuste do estilo A). Se preferires, posso pôr "PART 1" numa 3.ª linha.

### 5.2 Passagens [NC]: verificação auditiva

**Não consigo ouvir áudio.** Nenhuma passagem pôde ser confirmada de ouvido.
- Como pediste, a concordância entre modelos de transcrição não conta como confirmação.
- Por isso **nenhuma legenda [NC] foi alterada**: continuam todas sem legenda.
- Para a revisão humana ser rápida, preparei `nc_review.zip`: um MP3 por passagem, do áudio **original**, com ~2 s de contexto antes e depois.

**Lista das 29 passagens sem legenda que exigem revisão auditiva humana**:

| # | Vídeo | Tempo (original) | Texto da transcrição (não confirmado) | Hipótese (não usada) |
|---|---|---|---|---|
| 1 | C01 | 5:48.1 | "I uh" (antes de "I was a big nerd") | Pode ser só "I was" |
| 2 | C02 P1 | 0:16.5 | "How?" | — |
| 3 | C02 P1 | 1:27.1 | "You'd" ("why would a K ___ be silent") | Pode não existir |
| 4 | C02 P2 | 1:59.4 | "I haven't heard this all day." | Outro modelo: "I haven't put in yet" |
| 5 | C02 P2 | 2:10.5 | "we'll go for wireless." | Outro modelo: "a ride, yes" (talvez "walks" com o L pronunciado) |
| 6 | C02 P2 | 2:39.6–2:45.3 | "and your heart. Your heart. Your heart." | Provavelmente "yoghurt" com o H pronunciado |
| 7 | C02 P2 | 2:58.5 | "And Father" (antes de "Christmas") | Outro modelo: "At" |
| 8 | C02 P2 | 3:21.0 | "Is there use scissors to grab the wrapping paper?" | Outro modelo: "I used scissors to cut the wrapping paper" |
| 9 | C02 P2 | 3:28.0 | "signed out" ("Is it really ___ necessary?") | Outro modelo: "silent" |
| 10 | C02 P2 | 3:29.8 | "signed out" (repetição) | Idem |
| 11 | C02 P2 | 3:34.1 | "You should have gnome." | Provavelmente "known" com o K pronunciado |
| 12 | C02 P2 | 4:01.1 | "have you" ("we'll ___ some champagne") | Outro modelo: "offer" |
| 13 | C02 P2 | 4:21.3 | "This is Lazagda." | Só um modelo ouviu |
| 14 | C06 | 0:52.6 | "I don't know what I'm trying to do." | Outro modelo: "I don't understand" |
| 15 | C06 | 1:21.5 | "I'd ever" ("I don't know if ___ survive") | Outros: "I would" / "I'd have" |
| 16 | C06 | 1:41.8 | "They're mixing in the back of the bus." | Outro: "They make sense in…" (provavelmente "They make us sit in the back of the bus") |
| 17 | C06 | 1:56.9 | **"Someone in"** (antes de "Montgomery?") | Outro modelo: "Someone to". **Provavelmente "Selma to Montgomery"**, mas nenhum modelo transcreveu "Selma". Não escrevi "Selma". |
| 18 | R2-05 | 4:39.9 | "Okay, nice." | Só um modelo ouviu |
| 19 | R2-05 | 4:57.8 | "That's" (antes de "genius") | Outro: "Well, he's a" |
| 20 | R2-05 | 5:00.0 | "It's" (antes de "absolute genius") | Só um modelo |
| 21 | R2-04 P1 | 0:38.2 | "Oh, my God. And I" | Outro: "Oh, my gosh. He" |
| 22 | R2-04 P1 | 1:45.9 | "relay" ("can I ___ a message?") | Outro: "take" |
| 23 | R2-04 P1 | 1:53.6 | "you're wow." | Outros: "you really mean it" / "you're really mean" |
| 24 | R2-01 | 1:18.1 | "let me eat" (halfway) | Provavelmente "let's meet" / "I'll meet you" |
| 25 | R2-01 | 1:35.1 | "and" (antes de "Christmas morning") | Outros: "in" / "on" |
| 26 | R2-01 | 1:54.6 | "it's all cold" | — |
| 27 | R2-03 P1 | 3:39.5 | "I singer for your produces the photo" | Provavelmente "I sent your producer the photo" |
| 28 | R2-03 P2 | 5:15.8 | "saying" ("I'm just ___ off the top of my head") | Outro: "thinking" |
| 29 | R2-03 P2 | 7:56.1 | "Firstly," | Outro: "seriously" |

**Atenção especial:**
- **McIntyre P2:** são 10 passagens (#4–13). Quase todas são letras mudas pronunciadas de propósito, que os modelos não reconhecem. Quando ouvires, podes ditar-me o texto certo e eu atualizo as legendas.
- **Gary Simons, "Selma / Montgomery" (#17):** a legenda mostra só "MONTGOMERY?". Se confirmares "Selma to" de ouvido, acrescento.
- **Fielder P2, frase final:** a legenda mostra **"I'VE NEVER BEEN SO RELIEVED TO FIND OUT I WAS HOLDING A HUMAN REMAINS"**, **com "a"**.
  - Os 3 modelos e a transcrição do ficheiro final ouvem "a human remains".
  - **Não há confirmação auditiva.** Excerto: `nc_review/r203p2_FINAL_PHRASE_8m00s.mp3`.
  - Nos documentos anteriores escrevi a frase sem "a". Esses documentos devem ser lidos com esta ressalva.
  - Se ouvires sem "a", tiro a palavra da legenda (só esse render).

### 5.3 Estado
- 11 vídeos entregues. Nada publicado ou agendado, e nenhuma automação ativa.
- **Direitos:** todos por verificar.
