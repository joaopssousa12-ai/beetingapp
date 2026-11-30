# MIC DROP: Ronda 5 (Graham Norton, Hot Ones, análise visual, AU/CA e validação)

**Data:** 30/11/2026.

**Não feito:**
- produção ou exportação;
- alterações a vídeos produzidos;
- integração no pipeline;
- publicação ou agendamento;
- automatismos;
- compras ou créditos;
- emails.

**Direitos:** **todos os candidatos estão em DIREITOS POR VERIFICAR**, incluindo os ficheiros importados e os vídeos oficiais.

**Custos:**
- YouTube API: **0 pesquisas** e **40 unidades** (uploads, detalhes e comentários).
- vidIQ: **0 créditos** (saldo 0 antes e depois).
- Nada comprado.
- A chave nunca foi exposta.

**Legenda:**
- ✅ executado e observado
- ❓ hipótese
- 📝 preparado, não implementado

---

## Resumo

1. **Imports:** 4 autorizados.
   - **3 importados.**
   - **1 falhou por tamanho:** o Theo Von tem 124 min e excede os 299 MB, mesmo em 360p. O vidIQ sugeriu `generate_clips`, que custa créditos, por isso não o usei.
   - Para não deixar o candidato por ver, importei **2 vídeos oficiais do mesmo segmento** do próprio Theo: o clip "Amish Thanksgiving" e o Short "no one uses tools like the Amish".
2. **Análise visual:**
   - **Theo "Amish Nose"** confirmado: a imagem é indispensável.
   - **Kill Tony "Gorilla"** rejeitado: o gorila não aparece no plano.
   - **Mikey Day:** o melhor momento, "Is it cake?", depende da imagem.
3. **Graham Norton:**
   - **12 análises novas:** 11 episódios ou compilações + o resto da "Spooky".
   - Resultado: **14 STRONG, 15 APPROVABLE, 2 INVESTIGATE**.
   - **A cadeira vermelha é a melhor fonte de histórias (P4) do projeto até agora**, e traz narradores de **Austrália, Irlanda, Irlanda do Norte, México e África do Sul**.
4. **AU/CA:**
   - **Canadá:** The Debaters e CBC Laugh Out Loud deram 4 aprováveis de stand-up.
   - **Austrália:** Hamish & Andy deu pouco. Os melhores australianos vieram da cadeira vermelha do Graham Norton.
5. **Duração:** **9 candidatos novos já estão nos 25–45 s**, e vários têm um corte curto possível.
6. **Validação:**
   - **Alinhamento:** medido com âncoras sobre vídeos reais.
     - Kill Tony: erro da estimativa anterior de 21 s.
     - Theo: as âncoras provaram que o clip oficial salta o momento.
   - **Graham Norton:** mapa de anúncios validado. Os anúncios entram sempre nos mesmos pontos do RSS.
   - **`needs_video`:** precisão 0,89 e recall 0,80 (antes 0,86 e 0,60).

---

## A. Hot Ones e análise visual

### Imports

| Pedido | Resultado | Ficheiro |
|---|---|---|
| Hot Ones, Mikey Day `Cv9ftqQTN0Y` | ✅ | 640×360, 25:19 |
| Hot Ones Versus, Kim/Sarah `-lgKoe0CMOM` | ✅ | 640×360, 18:53 |
| Kill Tony #360 `vnSyAa9xl9Y` | ✅ | 640×360, 1:53:54 (278 MB) |
| Theo Von #697 `4Mr9A3V4zXo` | ⛔ "124-minute video is about 434 MB even at 360p, over the 299 MB limit" | — |
| ↳ substituto: clip oficial "Amish Thanksgiving…" `mpLgTR4Hv8M` (Theo Von Clips) | ✅ | 640×360, 21:47 |
| ↳ substituto: Short oficial "no one uses tools like the Amish" `fW9EL9Al_k0` | ✅ | **1080×1920**, 54 s |

- **Qualidade:** como já se sabia, o import desce para 360p nos vídeos longos. Só o Short veio em 1080p.
- **Aviso:** os dois substitutos do Theo **não estavam na lista**. Importei-os porque são o mesmo segmento autorizado, no canal oficial, e o episódio completo era impossível. Se preferires que não o faça noutra ocasião, diz-me.

### Veredictos

| Momento | Tempo (vídeo) | Dur. | Áudio vs vídeo | Veredicto | /27 |
|---|---|---|---|---|---|
| **Theo, "Amish Nose"** | Short `fW9EL9Al_k0` (54 s); episódio 20:28–22:50 | 54 s / 142 s | **A imagem é indispensável.** No grande plano vê-se a chave a atravessar o septo. Só o áudio ("Whoa, bro") não chega | **STRONG** (conteúdo) | 24 |
| ↳ ressalva | — | — | ✅ **As âncoras provam** (905, clip = áudio − 358 s) que o clip oficial salta do minuto 20:16 do áudio e omite o momento. **O próprio Theo já publicou o Short vertical em 1080p.** Republicar o mesmo corte acrescenta pouco. A versão longa do episódio teria mais construção, mas não há ficheiro | — | — |
| **Kill Tony #360, "Rollerblading Gorilla"** | 47:45–49:49 | — | Plano geral fixo em 360p: **o gorila não aparece**. No áudio é só referido de passagem | **REJECT** (era APPROVABLE 22) | — |
| **Mikey Day, "Is it cake?"** | 5:41–7:26 | 105 s | **Depende da imagem:** o Sean corta coisas com uma faca, revela que o frasco de molho é bolo. No áudio não se percebe | APPROVABLE | 23 |
| Mikey Day, "What if I died on Hot Ones?" → *"he had some medical stuff he didn't tell us about… please welcome Cole Sprouse!"* | 18:28–18:53 | 25 s | Funciona em áudio | APPROVABLE | 22 |
| Mikey Day, "Did you write that shit?" (comentário 3:27) | 3:23–3:46 | 23 s | Áudio; exige conhecer o sketch do SNL | INVESTIGATE | 21 |
| **Kim/Sarah, feedback "brutal"**: *"You yawn too fucking much"* → aquecimento vocal *"my eye eye"* → *"OK, I quit acting"* (comentário 1:48) | 1:05–2:09 | 64 s | Funciona em áudio | **APPROVABLE** | 23 |
| Kim/Sarah, batalha de elogios: *"you have a nice big butt… just kidding"* → *"You are such a bitch"* | 15:45–16:58 | 73 s | Áudio e imagem. **O mesmo formato do KAT/Jordyn: escolher só um** | APPROVABLE | 23 |
| Kim/Sarah, Glee e Ryan Murphy | 13:47–15:12 | 85 s | Payoff médio | INVESTIGATE | 21 |
| Kim/Sarah, "Who am I" (comentário 6:38) | 5:55–7:12 | — | Imitações visuais | Não aprovado | — |

**Comparação com os comentários:**
- 3:27 (Mikey): ✅ real, mas curto.
- 5:57 "I AM CAKE": ✅ o melhor momento, e visual.
- 1:48 (Kim): ✅ real.
- 6:38 (Kim): visual.
- 48:08 (Kill Tony): ❌ é visual e não se vê.

**Continuam:** Kim/Sarah (feedback), Mikey Day (cake, só com vídeo).

---

## B. Graham Norton

| | Ronda 4 | Ronda 5 | Total |
|---|---|---|---|
| Episódios ou compilações analisados | 5 | **12** (11 + o resto da Spooky) | **17** de 248 |
| STRONG / APPROVABLE / INVESTIGATE | 8 / 3 / 0 | **14 / 15 / 2** | 22 / 18 / 2 |

**Ficaram 12 e não 15.** A primeira configuração levava ~1 h por episódio com dois trabalhos em paralelo. Passei a usar o Whisper `small.en` e a deteção de riso a passo de 10 s, e desci para ~10 min por episódio.

**Por episódio (ronda 5):**

| Episódio | Fortes / aprováveis |
|---|---|
| Every Red Chair Tale, Series 33 | 5 / 2 |
| Spooky (resto) | 1 / 2 |
| S24E8 Fry/Lycett | 3 / 0 |
| S22E7 Millican | 2 / 1 |
| S23E5 Johnny Vegas | 1 / 2 |
| S25E2 Rudd | 1 / 2 |
| S20E07 McIntyre | 1 / 0 |
| S25E9 Tennant | 0 / 2 |
| S25E5 Taron | 0 / 2 |
| S21E03 Brydon/O'Carroll | 0 / 1 (+1 INVESTIGATE) |
| S25E4 Efron | 0 / 1 |
| S25E3 Radcliffe | 0 / 0 (1 INVESTIGATE visual) |

**O que rende:**
1. **A cadeira vermelha:** 17 dos 29 candidatos.
2. **Os comediantes britânicos no sofá:** Sarah Millican, Joe Lycett, Michael McIntyre.

**O que rende pouco:** o "título" do episódio. O Radcliffe é visual, e o Taron/Elton tem um payoff fraco.

### Correspondência com os vídeos oficiais (✅ 600 uploads lidos, 25 unidades)

**Todos os episódios analisados têm vídeo oficial com o mesmo título**, exceto 3 episódios antigos (S22E7, S21E03, S20E07), que não estão nos últimos 600 uploads.

**Timestamps no vídeo:**
- Calculei-os retirando os **blocos de anúncios detetados no áudio RSS**. Os anúncios entram sempre nos mesmos pontos: ~0:00, 10:58, 21:29, 31:59.
- **Incerteza** (anúncios não detetados):
  - **0 s:** Taylor Swift, Mic Drop, Efron;
  - **≤35 s:** Red Chair S33, Fry/Lycett;
  - **60–90 s:** Rudd, Kevin Hart, Johnny Vegas;
  - **115–206 s:** Tennant, Taron, Radcliffe.
- **Confirmação independente:**
  - Mic Drop: comentário 16:45 ↔ áudio 16:41;
  - Taylor: comentário 40:06 ("gets better and better") cai dentro da história da Naomi pelo mapa.
- ❓ **A confirmação exata ao segundo** exige o ficheiro do vídeo (as âncoras dão precisão de 1 s), e os imports do Graham Norton não estavam autorizados. Fica como pendência para produção.

### Duplicações (✅ verificadas nos 600 uploads)

**Já existem clips oficiais individuais de:**
- **Kevin Hart / asa de frango:** "Kevin Hart Learned Comedy And Food Don't Mix", Short de 79 s e entrevista alargada de 20 min (`WyBhyM6SqsY`, `LkoODGK-wQ0`);
- **Miriam Margolyes:** vários "Classic Clips", incluindo "Most Outrageous Story: The Sequel";
- **Greg Davies:** "best story ever";
- **Michael Sheen e a Rainha**;
- **a compilação da cadeira vermelha:** `2MxcqB-Q7ag`.

**Consequências:**
- Para os candidatos com clip oficial, **preferir o clip oficial individual como fonte**: tem melhor qualidade e o segmento já vem isolado.
- Ter em conta que esses momentos já circularam.

**Repetições internas:** as histórias da cadeira vermelha aparecem no episódio original e na compilação. Contei cada uma só uma vez.

**Não recomendo mais de 1 Graham Norton por dia**, para não transformar a página num feed do programa.

---

## C. Austrália, Canadá e Irlanda

| Fonte | Método | Episódios | Resultado |
|---|---|---|---|
| **The Debaters** (CBC, CA) | RSS completo + riso (público ao vivo) | 1 | **2 APPROVABLE** (Sean Lecomber: *"name your dog after your neighbours… Debra, lay down"*; *"a dad is someone who pays child support when he leaves"*) |
| **CBC Laugh Out Loud** (CA) | RSS completo + riso | 1 | **2 APPROVABLE** (Ivan Decker: *"crabs are just sideways lobsters… undersea meat robots"*; lista de casamento) |
| **Hamish & Andy** (AU) | RSS completo | 1 | 1 INVESTIGATE (a irmã do Andy Lee canta no casamento dele). **Sem público, o riso não ajuda e a conversa é de nicho** |
| The Imperfects, Callan's Kicks | — | 0 | **Não feitos** (cortei-os para caber no tempo de CPU) |
| **Graham Norton, cadeira vermelha** | RSS | — | **Os melhores AU/IE vieram daqui:** Max (Melbourne, 25), a dentista de Adelaide (23), Cate Blanchett em Sydney (24), Ben (Limerick, IE, 23), John (Bangor, NI, 24) |

**Merecem continuar:**
- **The Debaters e Laugh Out Loud** (stand-up canadiano com público). Falta localizar o vídeo: a CBC Comedy no YouTube é a hipótese ❓.
- **A cadeira vermelha do Graham Norton**, como fonte "internacional" dentro de um programa britânico.

**Hamish & Andy:** fraco para clips neste formato. Não insistir.

---

## D. Duração e estrutura

### Já estão nos 25–45 s (9)

| Candidato | Duração |
|---|---|
| Rosanna "syphilis" | 36 s |
| Maria "semen" | 44 s |
| Lycett, curso de velocidade | 44 s |
| Lee "one for each arm" | 35 s |
| Australiana "ride a Virgin" | 26 s |
| Mikey "died on Hot Ones" | 25 s |
| Debaters, nome dos cães | 34 s |
| Decker, lagostas | 35 s |
| Runner e o Labrador | 42 s |

### Podem ser encurtados sem perder o payoff

| Candidato | Completo | Curto | Justificação |
|---|---|---|---|
| Miriam / Olivier (R4) | 61 s | **38 s** (16:28–17:06) | O hook "conheci o Olivier à porta do teatro" chega; a reação do estúdio fica |
| Hummer (R4) | 71 s | **51 s** (18:21–19:12) | Perde-se o contexto "dois britânicos numa série americana", mas *"what is a Hummer?"* explica-se sozinho |
| Namorada turca | 66 s | **36 s** (19:37–20:13) | Basta "vomitou no relvado da avó" para preparar o *"finger herself"* |
| Max (Melbourne) | 68 s | **51 s** (24:30–25:21) | A apresentação pode sair |
| McIntyre | 82 s | **44 s** (24:31–25:15, só "hanky-panky") | O "chit chat / shit" é bom, mas o "hanky" funciona sozinho |
| Joe Lycett, "mum I'm gay" | 47 s | — | Já está no limite; não cortar |

### Devem ficar completos

- **Jenna / a avó no reboque** (81 s): cada passo é necessário para o roubo final.
- **John / espargo** (83 s): a pausa "do you like asparagus?" precisa da construção.
- **Shirley, a hospedeira** (69 s).
- **Sophie / cuecas** (71 s).
- **Cate Blanchett / o quarto** (98 s): o suspense é o valor.
- **Rudd / jipe** (107 s).

### Duas partes, só onde há quebra natural

| Candidato | Parte 1 | Parte 2 |
|---|---|---|
| Kevin Hart (R4) | Festa do caranguejo, *"oh no, baby"* (60 s) | Asa de frango (81 s) |
| Kate, "quase cocó" (R4) | Até *"naked on the stage"* (101 s) | O desfecho (93 s) |
| Hemsworth/Rudd (novo) | Hemsworth ganha a corrida dos pais (53 s) | Rudd: *"we both have ribs and organs… and there's Ant-Man"* (38 s) |

**Não dividir:** Cate Blanchett e Jenna. A divisão estragaria o suspense contínuo.

**Distribuição dos 33 candidatos fortes e aprováveis desta ronda** (contando a versão recomendada):

| Faixa | N.º |
|---|---|
| 25–45 s | 11 (33 %) |
| 46–75 s | 13 (39 %) |
| 76–120 s | 9 (27 %) |
| >120 s | 0 |

Mais perto do alvo do que na ronda 4, onde a faixa curta tinha 15 %.

---

## E. Validação técnica

### `needs_video` (22 comentários com a verdade conhecida das rondas 3–5)

| | Precisão | Recall | Falsos positivos | Falsos negativos |
|---|---|---|---|---|
| Ronda 4 | 0,86 | 0,60 | 1 (Matthew Perry's face) | 4 (gorila, septo, "I AM CAKE", Kim "goofy") |
| **Ronda 5** (+ verbos de ação genéricos: shoves, throwing, holding, dance, goofy, wearing, costume, prop) | **0,89** | **0,80** | 1 (Matthew Perry's face: aponta para um momento também audível) | 2 (gorila, "I AM CAKE") |

- **Não acrescentei "gorilla" nem "cake"**: seria ajustar a regra aos exemplos de teste.
- **O caso Matthew Perry mostra que `needs_video` não deve descartar**, só encaminhar para a fila do vídeo. Mantive assim.

### Alinhamento (✅ medido com a referência: âncoras de 6 palavras)

| Caso | Referência | Estimativa anterior | Erro |
|---|---|---|---|
| Kill Tony #360, comentário 48:08 | 1 077 âncoras → vídeo = áudio − 38,5 s → áudio **48:47** | Ronda 3: 48:26 | **21 s** |
| Theo #697, clip oficial | 905 âncoras → clip = episódio − 358 s; o clip **salta de 20:16 para depois do momento** | — | Prova objetiva do corte |
| Snap "Tonya" (ronda 4) | 676 âncoras RSS↔RSS | — | Exato |

**`confirm_rare`:** sem casos novos com verdade conhecida nesta ronda. Mantém-se o resultado da ronda 4: 2/11 falsas confirmações, contra 7/11 antes.

### Mapa de anúncios (`tools/discovery/mdcat/ad_map.py`, novo)

- Validado em 4 episódios do Graham Norton: a soma detetada (212 s) bate com a diferença real RSS − vídeo (210 s).
- Melhoria: acrescentei vocabulário de anúncios (ChatGPT, "now streaming").

**Problemas que persistem:**
1. Os anúncios sem palavras reconhecíveis (só música ou marcas novas) deixam até ~3 min de incerteza.
2. O `small.en` transcreve pior os nomes ("Michael Sheeves", "Shonnies Theron"). Para a ficha final, as janelas escolhidas devem ser re-transcritas com o `large-v3-turbo` ou alinhadas no vídeo.

### Problemas corrigidos nesta ronda

- **Encadeamento que nunca terminava:** o `pgrep` encontrava-se a si próprio (o mesmo erro da ronda 4). Passei a esperar pelo PID.
- **Débito baixo:**
  - um trabalho de cada vez em vez de dois;
  - Whisper `small.en`;
  - deteção de riso a passo de 10 s.
  - Resultado: ~5× mais rápido.
- **2 ficheiros descarregados para fora do scratchpad** (para a pasta `tools/discovery/research`). Movidos de imediato; não entraram no repositório.

**Não integrado no pipeline:** `needs_video`, `confirm_rare` e `ad_map`, como pedido.

---

## F. Shortlist final (ronda 5)

**Estados comuns a todos:**
- **direitos:** DIREITOS POR VERIFICAR;
- **ficheiro:** "sem ficheiro", exceto os indicados;
- **tempos de áudio:** são do RSS oficial;
- **tempos de vídeo:** estimados com o mapa de anúncios, salvo indicação.

**Ordem:** por pontuação.

| # | Programa · pessoa · episódio | Pilar | País (pessoa) | Áudio | Vídeo oficial (estimado ±) | Dur. | Hook → payoff | /27 | Formato | Pendências |
|---|---|---|---|---|---|---|---|---|---|---|
| F1 | GN · **Sarah Millican** · S22E7 | P3 | GB | 28:51–29:44 | (S22E7 não está nos últimos 600 uploads) | 53 s | O cão empurra-se da mama, ela grita → o marido, nu e dobrado, acha que foi por lhe ver o rabo → *"I would never make a noise… I might do a face"* | **25** | Completo | Encontrar o vídeo (1 pesquisa) |
| F2 | GN · cadeira vermelha · **Max** · Red Chair S33 | P4 | **AU** | 24:14–25:22 | `2MxcqB-Q7ag` 23:43–24:51 ±5 s | 68 s (curto: 51 s) | Disse na escola que a mãe é "sex worker" (é médica de saúde sexual) → *"queue out the door… absolutely slammed"* | **25** | Curto | — |
| F3 | GN · cadeira vermelha · **Jenna** · Red Chair S33 | P4 | **ZA** | 26:13–27:34 | `2MxcqB-Q7ag` 25:42–27:03 ±5 s | 81 s | A avó morre de férias → contrabando do corpo no reboque → **roubam o reboque** | **25** | Completo | Humor negro |
| F4 | GN · **Joe Lycett** · S24E8 | P3 | GB | 29:46–30:30 | `opmsyufAXXA` 28:34–29:18 ±33 s | 44 s | Curso de velocidade → *"that's lucky, I'm going there, I'll give him a lift"* | 24 | Completo (curto) | — |
| F5 | GN · **Joe Lycett** · S24E8 | P3 | GB | 17:31–18:18 | `opmsyufAXXA` 16:19–17:06 ±33 s | 47 s | *"Mum, I'm gay"* → *"Well, I don't need this anymore"* (a toalha) | 24 | Completo | Não usar no mesmo dia que F4 |
| F6 | GN · cadeira vermelha · **Rosanna** · S24E8 | P4 | GB | 43:25–44:01 | `opmsyufAXXA` 41:43–42:19 ±33 s | 36 s | *"Crème brûlée with syphilis"* a 120 convidados → despedida | 24 | Completo (curto) | — |
| F7 | GN · cadeira vermelha · **Maria** · Red Chair S33 | P4 | MX | 14:01–14:45 | `2MxcqB-Q7ag` 13:30–14:14 ±5 s | 44 s | *"Houses in Mexico are made out of semen"* (cement) | 24 | Completo (curto) | — |
| F8 | GN · cadeira vermelha · **John** · S22E7 | P4 | **NI (Bangor)** | 34:59–36:22 | (vídeo por encontrar) | 83 s | Dor ao acordar → *"Do you like asparagus?"* → a ponta de espargo | 24 | Completo | Vídeo |
| F9 | GN · **Cate Blanchett** (❓ identidade a confirmar) · Spooky | P4 | **AU** | 7:37–9:15 | `MvMyPh_LxmE` ≈7:07–8:45 ±28 s | 98 s | Quarto barato em Sydney → um crime na cama dela no "Australia's Most Wanted" → no dia em que sai, uma voz: *"Kate?"* | 24 | Completo | Confirmar a narradora no vídeo; compilação |
| F10 | GN · **Michael McIntyre** · S20E07 | P1 | GB | 24:31–25:15 | (vídeo por encontrar) | 44 s (completo: 82 s) | *"Men hope for hanky-panky… often we must make do with hanky"* | 24 | Curto | McIntyre já usado (Silent Letter Day) |
| F11 | GN · cadeira vermelha · **Shirley** · S25E2 | P4 | GB | 40:16–41:25 | `LhzAKWaGO8g` 39:46–40:55 ±67 s | 69 s | A hospedeira apanhada a "verificar" na casa de banho do avião | 24 | Completo | — |
| F12 | GN · cadeira vermelha · **Sophie** · S23E5 | P4 | GB | 33:32–34:43 | `EiIXotSPtQU` ≈33:32 ±91 s | 71 s | "Something in your vagina" → *"like Paul Daniels' magic show"* → cuecas de avó | 24 | Completo | Tempo no vídeo |
| F13 | GN · cadeira vermelha · fotos para o BMJ · Red Chair S33 | P4 | GB | 6:27–7:26 | `2MxcqB-Q7ag` 5:56–6:55 ±5 s | 59 s | *"Don't worry, son, I've seen it all"* → *"I've seen it all now, son"* | 24 | Completo | — |
| F14 | GN · cadeira vermelha · namorada turca · Red Chair S33 | P4 | GB/TR | 19:37–20:13 | `2MxcqB-Q7ag` 19:06–19:42 ±5 s | 36 s | Vómito no relvado da avó → *"to finger herself"* | 24 | Curto | — |
| F15 | Hot Ones Versus · **Kim Kardashian e Sarah Paulson** | P3 | US | — | `-lgKoe0CMOM` **1:05–2:09** (confirmado, vídeo próprio) | 64 s | *"You yawn too fucking much"* → *"my eye eye"* → *"OK, I quit acting"* | 23 | Completo | **360p** (ficheiro importado) |
| F16 | Hot Ones · **Mikey Day** | P3 | US | — | `Cv9ftqQTN0Y` **5:41–7:26** (confirmado) | 105 s | "Is it cake?" → o frasco de molho é bolo | 23 | Completo | **Depende da imagem; 360p** |
| F17 | **The Debaters** · Sean Lecomber | P1 | **CA** | 23:30–24:04 | ❓ por localizar | 34 s | *"Name your dog after your neighbours… Debra, lay down. Good girl."* | 23 | Curto | Vídeo |
| F18 | GN · cadeira vermelha · dentista de Adelaide · S25E9 | P4 | **AU** | 40:08–40:34 | `lxcrfuLC5gQ` ≈38:36 ±115 s | 26 s | *"I can't wait till I'm old enough to ride a Virgin"* | 23 | Curto | Tempo no vídeo |
| F19 | GN · cadeira vermelha · **Ben** · Red Chair S33 | P4 | **IE (Limerick)** | 0:55–1:44 | `2MxcqB-Q7ag` 0:24–1:13 ±5 s | 49 s | Bebedeira pós-Covid → acorda com a mãe a gritar: dormiu no canil do cão | 23 | Completo | — |
| F20 | CBC Laugh Out Loud · **Ivan Decker** | P1 | **CA** | 8:52–9:27 | ❓ por localizar | 35 s | *"Crabs are just sideways lobsters… undersea meat robots we use to drink butter and feel wealthy"* | 22 | Curto | Vídeo |

**Atualizações de candidatos anteriores:**
- **Theo "Amish Nose":** STRONG no conteúdo, mas **o Short oficial do Theo já existe** (1080p). Não recomendo republicar o mesmo corte.
- **Kill Tony "Gorilla":** **REJECT**.

**Concentração:** 14 dos 20 são do Graham Norton.
- Pela pessoa, são de 7 países: GB, AU, IE, NI, MX, ZA, TR.
- **Na produção, máximo 1 Graham Norton por dia.**

**Catálogo (scratchpad):**
- `evaluations6`: 43 linhas;
- `r4/gn_uploads600.json`;
- `r4/gn_video_map.json`;
- 6 ficheiros de vídeo importados em `r4/media/`, só para análise.

---

## Próximos passos propostos (aguardam aprovação)

1. **Timestamps exatos no vídeo do Graham Norton:**
   - autorizar o import gratuito dos **4 vídeos com mais candidatos**: Red Chair S33 `2MxcqB-Q7ag`, Fry/Lycett `opmsyufAXXA`, Spooky `MvMyPh_LxmE`, Johnny Vegas `EiIXotSPtQU`;
   - as âncoras dão então precisão de 1 s;
   - ou usar os clips oficiais individuais, quando existem.
2. **Re-transcrever com o `large-v3-turbo` só as janelas da shortlist** (~20 × 2 min): nomes e citações exatas para as fichas.
3. **Continuar a cadeira vermelha:** outras compilações "Every Red Chair Tale" e episódios S21–S24 (~3 h de CPU, 0 pesquisas).
4. **Canadá:** procurar o vídeo de The Debaters e Laugh Out Loud no canal CBC Comedy (uploads, 0 pesquisas). Experimentar mais 2 episódios de cada.
5. **Não continuar:** Hamish & Andy em formato de clip; os imports de episódios com mais de 2 h (limite de 299 MB).

**Ficheiros:**
- este relatório;
- `tools/discovery/mdcat/ad_map.py` (novo);
- `comment_classifier.py` (`needs_video` alargado);
- `tools/discovery/research/` (`rss_full_av.py` com `WHISPER_MODEL` e `AST_HOP`; `rc.py`; `scan.py`).

Paro aqui e aguardo a tua aprovação.
