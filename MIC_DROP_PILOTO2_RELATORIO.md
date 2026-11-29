# MIC DROP: YouTube Data API + Piloto 2 de descoberta editorial (relatório)

**Data:** 29/11/2026. Todos os números vêm de execuções reais neste ambiente, salvo quando digo "simulado".

**O que não foi feito:**
- integração no pipeline;
- produção ou exportação;
- publicação ou agendamento;
- processos recorrentes;
- compras ou créditos;
- emails;
- alterações destrutivas.

A avaliação editorial é minha (Claude), com a grelha do Playbook v1.0 (10 critérios, limiar inicial ≥ 22/27).
**Direitos: todos em DIREITOS POR VERIFICAR**, separados do veredicto editorial.

---

## 1. Estado real da configuração da API

| Item | Estado |
|---|---|
| Instruções para criar o projeto e a chave | ✅ Dadas (consola Google Cloud → ativar a YouTube Data API v3 → API key restrita só a essa API) |
| Formulário seguro do ambiente | ⛔ **Recusado** (o pedido de credencial para `www.googleapis.com`, cabeçalho `X-Goog-Api-Key`, não foi aceite). Não voltei a pedir. |
| Alternativa | Adicionas a chave tu mesmo: menu do ambiente → **Edit → Network secrets**, host `www.googleapis.com`, cabeçalho `X-Goog-Api-Key`. Pode ser preciso uma sessão nova. |
| `YT_API_ENABLED=1` | **Não ativado** (não há chave confirmada) |
| Chave em ficheiros, logs ou chat | Nunca |

**Consequência:** **nenhum teste real da API foi feito.**
- `search.list`, `channels.list`, `playlistItems.list`, `videos.list`, `commentThreads.list` e capítulos via API: **só testados com respostas simuladas** (`test_offline.py`).
- O sinal "**comentários com timestamps**" ficou **por testar**.
- Usei a **reserva atual** (pesquisa pública do YouTube) para as correspondências de vídeo, e os **capítulos das descrições RSS** como substituto dos capítulos do YouTube.

## 2. Testes realizados

| Teste | Tipo | Resultado |
|---|---|---|
| API: search, channels + playlistItems, videos, commentThreads, capítulos | **Simulado** | ✅ `test_offline.py` |
| Alinhamento áudio→vídeo por âncoras | Real (transcrição do Jimmy Carr) + desvio simulado | ✅ erro 0 s, anúncio de −60 s detetado (`test_align.py`) |
| Capítulos nas descrições RSS (sinal prévio, sem API) | **Real** | ✅ 10 episódios selecionados; 3 fortes ou aprováveis (ver §5) |
| Pesquisa de expressões nas transcrições (683 transcrições, FTS) | **Real** | ✅ 5–160 ms por pesquisa; 1 candidato FORTE (Gianmarco Soresi) |
| Gémeo em vídeo (reserva) nos 40 itens | **Real** | 20/40 com vídeo, **1 erro** (Fin vs History → canal "Simple History") |
| Comentários com timestamps | — | ⛔ **Não testado** (precisa da API) |

## 3. Utilização da quota

**0 unidades.** Não houve chamadas reais à API.

O registo (`tools/yt_api/state/quota_log.jsonl`) e os limites (90 pesquisas e 9 000 unidades por dia) estão prontos, mas só testados em simulação.

---

## 4. Estratégia A: 29 segmentos curtos publicados pelos produtores

| | |
|---|---|
| Fontes | JFL ×3, Jimmy Carr Crowd Work ×2, Standup MC, The Downside, Champagne Comedy, Will & Woody ×2, Fitzy ×2, Three Bean Salad, Help I Sexted My Boss, My Therapist Ghosted Me, Kyle & Jackie O ×2, Office Ladies, Q (CBC), Wait Wait, Kermode & Mayo, Ray D'Arcy (RTÉ), The Moth ×2, RISK!, Snap Judgment, Diary of a CEO "Moments" ×2, How To Fail |
| Transcrição | 6 do editor + 23 Whisper (segmentos completos) |
| Veredictos | **FORTE 1 · APROVÁVEL 2 · INVESTIGAR 10 · REJEITAR 16** |
| Fortes ou aprováveis | **3/29 = 10%** (Maria Bamford, Jimmy Carr ×2) |

**Lição:**
- Os segmentos curtos são **rápidos de avaliar** (~4 min de processamento cada, leitura completa possível).
- **Nem todos são "momentos":** muitos são trailers e promos (3 erros de seleção: "Returning February 2026", "New Music", trailer de 87 s), jogos de rádio, conversa ligeira ou autoajuda.
- Os segmentos de **stand-up** (JFL, Carr) continuam a ser os que rendem.
- Os de rádio e os "Moments" do Diary of a CEO renderam pouco.

## 5. Estratégia B: 10 episódios completos com sinais prévios (capítulos)

| Episódio | Capítulo (sinal) | Resultado |
|---|---|---|
| **Dish**, Bill Bailey | "The owl story" | ✅ **FORTE** (depois de alargar a janela) |
| **The Imperfects**, Andy Lee | "When Andy met Hamish" | ✅ **APROVÁVEL** |
| **2 Bears, 1 Cave** | "Wild Drug Stories" | ✅ **APROVÁVEL** |
| Diary of a CEO, polícia corrupto | "How Did It Feel When You Got Arrested?" | 🔵 Investigar (janela alargada) |
| Wolf & Owl | "Is Tom pranking Rom?" | 🔵 Investigar |
| Romesh Ranganathan Show | "The truth about Shanthi's story" | 🔵 Investigar |
| Bad Friends | "This Prank Couldn't Have Gone Worse" | 🔴 Encontrado (com ~3 min de desvio no áudio), mas é uma reação a um vídeo de alguém baleado: rejeitado |
| JVN / How To Fail | "The Floater Story" | 🔴 Sem payoff (avô no Trivial Pursuit) |
| Fin vs History | "The worst people…" | 🔴 História política pesada |
| Hello Sport | "Truth Seekers" | 🔴 Conversa sem payoff |

**Fortes ou aprováveis: 3/10 = 30%**, contra 10% nos segmentos e 15% no Piloto 1.

**Problemas encontrados nesta estratégia:**
1. **Os tempos dos capítulos nem sempre batem com o áudio RSS.** No Bad Friends, o capítulo estava ~3 min antes no áudio, por causa dos anúncios dinâmicos. É preciso procurar o tema por texto à volta do capítulo.
2. **Os capítulos são curtos**, e janelas de 2–3 min cortaram histórias a meio. A **extensão de ±5 min** mudou 1 veredicto (Dish: de investigar para **FORTE**) e confirmou 2 rejeições.

### Estratégia C (extra): pesquisa de expressões nas transcrições existentes
- ~4 pistas lidas → **1 FORTE** (Gianmarco Soresi, via "true story").
- Barato (milissegundos), mas com muito ruído: "I almost died" é quase sempre figurado.

---

## 6. Comparação com o Piloto 1

| Métrica | Piloto 1 | Piloto 2 |
|---|---|---|
| Itens | 40 | 40 (29 A + 10 B + 1 C) |
| **Fortes + aprováveis** | 6 (15%) | **7 (17,5%)**: A 10% · **B 30%** · C 1/1 |
| Investigar | 8 | 13 |
| Fortes ou aprováveis por pilar | P1 5 · P2 0 · P3 0 · P4 1 | **P1 4 · P2 1 · P3 2 · P4 0** |
| Fontes não-comédia nos fortes ou aprováveis | 1 (The Imperfects) | **2** (Dish, culinária · The Imperfects, saúde mental) |
| Momentos detetados | 283 | 174 (riso 49, riso baixo 41, história 50, aplauso 20, revelação 8, reação 3, emocional 3) |
| Vídeo oficial nos fortes ou aprováveis | 4/6 | **7/7** |
| Ficheiros acessíveis | 0 | 0 |
| Processamento | ~117 min (16 Whisper) | **~141 min** (33 Whisper + 4 extensões; 6 do editor quase instantâneas) |

**Leitura:**
- A **meta de 30% foi atingida só na estratégia B**, por capítulos.
- Os **Pilares 2 e 3 melhoraram** (de 0 para 1 e 2 fortes ou aprováveis).
- **O Pilar 4 continua sem fortes**: 8 "investigar", quase todos histórias boas sem payoff confirmado na janela (The Moth ×2, Snap Judgment, RISK!, Diary of a CEO), ou com problemas de prudência.
- **Não baixei critérios** para chegar aos 30%.

---

## 7. Candidatos fortes e aprováveis

> Os tempos referem-se ao **áudio RSS** e podem ter um desvio em relação ao vídeo (anúncios). **Os direitos estão todos por verificar.** Nenhum tem ficheiro acessível.

### P2-F1 · 🟢 FORTE: Bill Bailey, "the owl" (podcast Dish)
- 🇬🇧 · podcast de **culinária** (não é comédia) · **Pilar 3** · 10:47 → 12:50 (~125 s)
- **Hook:** num restaurante na China havia um mocho numa gaiola, "seemingly on the menu".
- **Desenvolvimento:** compram o mocho e metem-no num táxi. *"Can you take me to a rural area where I can release an owl? It's not in the phrase book."* O mocho olha para ele *"with evil intent… you're just in with them lot"*.
- **Payoff:** *"We always worried it might have been a homing owl and went straight back to the restaurant… they just keep selling it to dopey tourists."*
- **Retenção:** alta (absurdo crescente com um final que fecha a história).
- **Grelha:** A2 Cu3 H3 Cl3 N3 P3 S3 Co2 F3 = **25/27**
- **Vídeo:** canal oficial Dish ("Bill Bailey Brings the Music to Dish Live", Δ +72 s). **Por confirmar** que o vídeo inclui a história.
- **Limitações:** gravação ao vivo (som de sala).

### P2-F2 · 🟢 FORTE: Maria Bamford (JFL)
- 🇺🇸 · stand-up · **Pilar 1** · 8:35 → 13:00
- **Momentos:**
  - o atum da bomba de gasolina: *"there's no tuna in it… a scrumptious fishy nougat"*;
  - o casaco de 10 dólares: *"How do they do it?" — "Slavery."*;
  - *"Amy had her baby" — "not the greatest news for the 600,000 kids in foster care"*.
- **Grelha:** A3 Cu2 H3 Cl3 N2 P3 S3 Co3 F2 = **24/27**
- **Vídeo:** JFL oficial (Δ 1 s)
- **Limitações:** são vários bits seguidos, por isso escolher um corte de ~90 s.

### P2-F3 · 🟢 FORTE: Gianmarco Soresi (JFL), encontrado pela pesquisa de expressões
- 🇺🇸 · stand-up · **Pilar 1** · 0:08 → 1:58
- **Hook:** *"I think that lanky Jew is listening to our conversation."*
- **Desenvolvimento:** o barman alemão: *"I'm so sorry for the Holocaust"* → *"could I get a free beer?"* → *"I get it, you're just following orders."*
- **Payoff:** *"My friend was so anti-vaccine, I just stopped speaking to him… because he died."*
- **Grelha:** A3 Cu2 H3 Cl3 N2 P3 S3 Co3 F2 = **24/27**
- **Vídeo:** JFL oficial (Δ 1 s)
- **Limitações:** humor negro (intenção cómica clara: permitido pela política de 28/11). Comentários polarizados.
- **Contacto:** o management do Soresi já está na lista de contactos.

### P2-A1 · 🟡 APROVÁVEL: Andy Lee em The Imperfects (podcast de saúde mental)
- 🇦🇺 · conversa · **Pilar 3** · 6:00 → 8:30
- **Hook:** um canalizador fala por frases estranhas: *"needle in a B-stack"*, *"waiting longer than a baker with the oven turned off"*.
- **Payoff:** ele estava a citar um sketch de 2004 do próprio Andy ("Institute of Sayings"), e o Andy não se lembrava. *"We ran out of a wig budget, so we just wore them backwards."*
- **Grelha:** **22/27**
- **Vídeo:** oficial (Δ 0 s)
- **Sinal que o encontrou:** o capítulo "When Andy met Hamish".

### P2-A2 · 🟡 APROVÁVEL: 2 Bears, 1 Cave, "Wild Drug Stories"
- 🇺🇸 · podcast de comédia · **Pilar 2** · 48:17 → 50:00
- **Conteúdo:** o Dr. Drew: *"people on coke run from men in uniform… people on PCP: I'm gonna take your gun."*
- **Alternativa mais forte, mas arriscada** (56:00): a fotógrafa que "caiu", *"I went in for a ketamine treatment and jumped off a 10-story building." — "That's not a fall."* **Tema de suicídio**, por isso não o recomendo sem decisão tua.
- **Grelha:** **22/27** (excerto do Dr. Drew)
- **Vídeo:** oficial YMH (Δ −14 s)

### P2-A3 · 🟡 APROVÁVEL: Jimmy Carr, "only two types of people have horses" (Reading)
- 🇬🇧 · crowd work · **Pilar 1** · 8:30 → 9:50
- *"Only two types of people have horses: the very rich and the very poor. You never meet a middle-class person with a nice horse."*
- **Grelha:** **22/27**
- **Vídeo:** oficial (Δ −14 s)
- **Limitação:** o Jimmy Carr volta a aparecer (já está na R1 e no Piloto 1), por isso convém espaçar.

### P2-A4 · 🟡 APROVÁVEL: Jimmy Carr, Hannah, especialista em depilação (Lincoln)
- 🇬🇧 · crowd work · **Pilar 1** · 3:10 → 5:20
- *"You wax willies and vaginas… You could do me." — "No, you've got big hands."*
- **Grelha:** **22/27**
- **Vídeo:** oficial (Δ −15 s)
- **Limitações:** linguagem; anúncio dinâmico no áudio a 5:30.

### 🔵 INVESTIGAR (13), com a razão

| Candidato | Pilar | País | Falta |
|---|---|---|---|
| Diary of a CEO, polícia corrupto, a detenção | 4 | US | payoff |
| Snap Judgment, "Tonya For Hire" | 4 | US | payoff |
| The Moth, "Crowd Control" | 4 | US | payoff |
| The Moth, "Confessions" | 4 | US | payoff fora do segmento |
| RISK!, "The Magus" | 4 | US | abate de animal (risco) |
| Fitzy, catfish de Lincoln Lewis | 4 | AU | pessoas identificáveis + áudio do 60 Minutes |
| Will & Woody MINI, fantasmas | 4 | AU | — |
| How To Fail, luto (Bonnie Tyler) | 4 | GB | pouco entretenimento |
| Wolf & Owl | 2 | GB | — |
| Romesh | 2 | GB | — |
| My Therapist Ghosted Me | 2 | IE | — |
| Matteo Lane (JFL) | 1 | US | — |
| JFL "Ontario Sober" | 1 | CA | — |

---

## 8. Distribuição

| | Amostra (40) | Fortes + aprováveis (7) |
|---|---|---|
| País | GB 15 · US 12 · AU 9 · IE 2 · CA 1 (+1 US na C) | US 3 · GB 3 · AU 1 |
| Pilar (pelo momento) | equilibrado por desenho (A: P1 8 · P2 8 · P3 7 · P4 7) | P1 4 · P2 1 · P3 2 · P4 0 |
| Tipo de fonte | 29 programas: comédia, rádio, entrevista, culinária, saúde mental, histórias, cinema, desporto | stand-up 4 · comédia 1 · **culinária 1 · saúde mental 1** |

**Pontos fracos da distribuição:**
- **Irlanda e Canadá** sem fortes nesta ronda.
- **Pilar 4** sem fortes.

## 9. Momentos fora dos podcasts de comédia

- **Dish (culinária):** a história do mocho do Bill Bailey. FORTE.
- **The Imperfects (saúde mental):** o canalizador que cita um sketch antigo do Andy Lee. APROVÁVEL. No Piloto 1, a professora com *proctalgia fugax*: FORTE.
- **Diary of a CEO (negócios):** o polícia corrupto. Investigar.
- **The Moth, Snap Judgment, RISK! (histórias):** boas premissas, payoff por confirmar.
- **Não encontrados:** os "Moments" do Diary of a CEO (autoajuda), Kermode & Mayo (cinema), Q da CBC (promo).

**Momentos que não estavam publicados como clip:**
- o mocho do Bill Bailey (dentro de um episódio ao vivo de ~50 min);
- o Andy Lee (minuto 6 de um episódio de 70 min);
- as histórias de drogas do 2 Bears (minuto 48 de um episódio de 76 min);
- e, do Piloto 1, o Kill Tony e a professora do Imperfects.

## 10. Falsos positivos e problemas

| Problema | Exemplo | Estado |
|---|---|---|
| Seleção apanhou trailers e promos | "Returning February 2026", "New Music: sundayclub", trailer de 87 s | 🟡 Alargar a lista de exclusões (BAD) |
| Capítulos desalinhados com o áudio RSS | Bad Friends (~3 min) | 🟡 Procurar o tema por texto à volta do capítulo |
| Janelas de capítulo curtas | Dish, JVN, Diary of a CEO | ✅ Extensão de ±5 min quando o capítulo promete |
| Anúncios dinâmicos dentro dos segmentos | Jimmy Carr (Disney+), JFL (Starbucks) | 🟡 Marcar e evitar nos cortes |
| Detetor de "história" em conteúdo informativo | Diary of a CEO "Moments", Kermode | Mantém-se: a triagem final é editorial |
| Gémeo errado | Fin vs History → "Simple History" | 🟡 Exigir que o canal bata com o programa por mais do que uma palavra |
| Erro do MP3 num download | Diary of a CEO (aviso "Header missing") | Inofensivo (o ffmpeg recuperou) |
| Prudência | Fitzy/Lincoln Lewis (pessoas identificáveis), 2 Bears (suicídio), RISK! (animal) | Assinalados, não aprovados |

## 11. Correspondências de vídeo e precisão dos tempos

- **Reserva** (sem API): **20 de 40** itens com vídeo, **1 erro** (95% de precisão nos encontrados).
- **Fortes e aprováveis: 7 de 7 com vídeo em canais oficiais.** Diferenças de duração entre −15 s e +72 s (episódio completo).
- **Precisão dos tempos áudio→vídeo:**
  - Com transcrições dos dois lados, o método dá **0 s de erro** em teste.
  - Sem a transcrição do vídeo, a estimativa é só "diferença de duração", e **os anúncios dinâmicos podem deslocar o momento em minutos** (caso do Bad Friends).
  - Para cortar com precisão é preciso a transcrição do vídeo: com o ficheiro obtido por via autorizada, ou com transcrições do YouTube (vidIQ, 5 créditos; a API não dá legendas de vídeos de terceiros).

## 12. Acesso aos ficheiros

| Estado | N.º de finalistas (20 não rejeitados) |
|---|---|
| Conteúdo descoberto | 20 |
| Vídeo correspondente identificado | 13 (12 oficiais) |
| **Ficheiro acessível** | **0** |
| Direitos verificados | 0 |

**Próximas vias de aquisição (registadas na fila):**
- Pedido ao **JFL Distribution** (cobre 3 dos 7 fortes ou aprováveis: Bamford, Soresi e o Ken Jeong do Piloto 1).
- **Off The Kerb** não se aplica a estes.
- **Management do Soresi** (já na lista).
- **Dish/Global**, **YMH**, **The Imperfects/Hamish & Andy**: contactos por identificar.

---

## 13. O que está implementado, testado e por fazer

| Estado | Itens |
|---|---|
| **Implementado e testado com dados reais** | `pilot2.py` (estratégias A e B, capítulos RSS, janelas por capítulo, curvas de várias janelas); extensão de janelas; pesquisa de expressões (FTS); gémeo v2 pela reserva; fila de aquisição |
| **Testado só com dados simulados** | YouTube Data API (todas as chamadas); comentários com timestamps; canal oficial via API |
| **Parcialmente funcional** | Capítulos (desalinhamento por anúncios); gargalhadas baixas (muitos falsos positivos); mapeamento exato de tempos (falta a transcrição do vídeo) |
| **Ainda não implementado** | Procura do tema por texto à volta do capítulo; exclusão automática de trailers e promos; triagem de leitura pelo Claude em lote; Hot Ones e Graham Norton (só YouTube, dependem da API e de transcrições do vídeo) |

### Próximos passos recomendados (aguardam aprovação)

1. **Adicionar a chave** (Network secrets) e repetir só os testes da API: ~10 pesquisas, 5 canais e comentários de 10 vídeos (~25 unidades + 10 pesquisas). Isto mede o sinal que falta: comentários com tempos.
2. **Dar prioridade à estratégia B** (capítulos e sinais), que teve 3× o rendimento dos segmentos curtos. Com as correções:
   - procura por texto à volta do capítulo;
   - extensão automática;
   - exclusão de trailers.
3. **Pilar 4:** ouvir o fim das 8 histórias em "investigar" antes de pesquisar mais fontes. Várias podem passar a fortes.
4. **Decidir a via do ficheiro** para os fortes: JFL Distribution e o management do Soresi primeiro.

Paro aqui e aguardo a tua aprovação.

---

## Adenda (29/11, depois da chave): testes REAIS da YouTube Data API

**Configuração:**
- A chave foi fornecida por ti no chat e usada **só nesta sessão**, por variável de ambiente em cada comando.
- **Não foi gravada** em ficheiros, no repositório nem nos registos de quota.
- ⚠️ **Recomendação:** como ficou visível no chat, **regenera ou apaga esta chave** no Google Cloud. Depois guarda a nova em *Network secrets* (`www.googleapis.com`, `X-Goog-Api-Key`).

**Quota usada (dia em hora do Pacífico):**
- **68 de 100** chamadas `search.list`;
- **86 de 10 000** unidades nos restantes métodos.
- Registo local em `scratchpad/yt_api_state/quota_log.jsonl`, sem a chave.

| Teste (real) | Resultado |
|---|---|
| Validação (`videos.list`) | ✅ 1 unidade; título, canal, duração e views reais |
| `search.list` por **título** ("Bill Bailey owl Dish podcast") | ✅ O 1.º resultado é o episódio oficial do Dish (3077 s) |
| `search.list` por **programa e episódio** ("Kill Tony 360 Des Moines") | ✅ O 1.º resultado é o episódio exato |
| `search.list` por **convidado** ("Katt Williams This Past Weekend") | ✅ Os 2 episódios com o Katt Williams + clips de terceiros |
| Pesquisa **dentro do canal oficial** (`channels.list` forHandle → `search` channelId) | ✅ JFL: 5 vídeos da Maria Bamford, incluindo o do nosso candidato |
| `channels.list` + `playlistItems.list` (uploads do Jimmy Carr) | ✅ 50 vídeos (mistura de Shorts e longos) |
| `videos.list` + **capítulos** | 🟡 Funciona, mas o vídeo testado (Jimmy Carr) não tem capítulos |
| `commentThreads.list`: **comentários com tempos** (14 vídeos dos candidatos) | ✅ **É um sinal útil em episódios longos de canais grandes; quase nulo em clips curtos** (ver abaixo) |
| **Gémeo com a API**, 16 casos em que a reserva falhou | 2 certos novos (Diary of a CEO "The Hacker"; Conan **Episode 1**, o episódio certo), 1 erro (canal de jogos "Moth"), 13 sem vídeo (programas só em áudio ou rubricas extra) |
| **Gémeo: API vs reserva**, 12 casos já certos | **11/12 iguais**; 1 diferente (Chuck Lorre: a API escolheu uma compilação) |

**Comentários com tempos (o sinal que faltava):**
- **2 Bears:** *"@49:15 Dr. Drew said coke vs meth, not PCP"* (36 gostos). Confirma o nosso momento. **[CORRIGIDO na fase seguinte]** Não corrige a transcrição: o áudio diz mesmo "PCP" (confirmado com o large-v3). O comentário corrige a *memória do apresentador* sobre o que o Dr. Drew disse.
- **Romesh:** *"12:37 Clip!"* assinala um momento **fora** da janela analisada.
- **Kill Tony #360:** *"HUGE HIGHLIGHT… Rollerblading Pilot Gorilla @48:08"* e *"Aloe Mean at 1:19:35"* apontam destaques que não analisámos.
- **Clips curtos** (JFL, Jimmy Carr Crowd Work, Snap Judgment, SYSK, Diary of a CEO): **0** comentários com tempos.

**Conclusões:**
1. A API **melhora a pesquisa** (por episódio, convidado, canal oficial e uploads), com metadados exatos e sem depender da página pública.
2. A API **melhora pouco o gémeo**: a reserva já acertava em 95% dos casos que encontrava. Ganha nos casos difíceis (o número do episódio certo).
3. Os **comentários com tempos** são o melhor sinal novo para a **estratégia B** (episódios longos) e quase inúteis para clips curtos.
4. **Correção aplicada:** um clip só conta como gémeo se o convidado bater certo. Isto elimina o caso "Moth".
5. **O que continua por resolver:** ficheiros de vídeo (0 acessíveis) e transcrições de vídeos de terceiros (a API não as dá).
