# MIC DROP: otimização da descoberta, Pilar 4 e novas fontes (relatório)

**Data:** 29–30/11/2026 (UTC).

**Não foi feito:**
- produção ou exportação;
- integração no pipeline principal;
- publicação ou agendamento;
- automatismos;
- compras;
- emails;
- alterações a ficheiros originais.

**Chave:** usei **só o secret dos Network secrets** (injetado pelo proxy). A chave nunca aparece em código, registos, ficheiros ou neste relatório (verificado com grep: 0 ocorrências).

**Legenda:**
- ✅ teste executado com dados reais
- 👁️ resultado observado
- ❓ hipótese não confirmada
- 📝 preparado mas não implementado

**Direitos:** todos os candidatos estão em **DIREITOS POR VERIFICAR**. São quatro estados separados:
- descoberta;
- acesso ao vídeo (só metadados);
- ficheiro (**nenhum obtido**);
- direitos.

---

## 1. Quotas e consumo

| | search.list | Outras unidades (10 000/dia) |
|---|---|---|
| Antes desta fase (dia PT 29/11) | 69 | 88 |
| Comentários e capítulos (24 episódios longos) | 0 | 36 (1 videos + 35 commentThreads) |
| Pilar 4 (Moth por uploads, mais 4 pesquisas) | **4** | ~20 (channels, playlistItems ×8, videos) |
| Hot Ones e Graham Norton (uploads, detalhes, comentários de 12 vídeos) | 0 | ~22 |
| **Total desta fase** | **4** | **78** |
| **Total do dia** | **73 / 85** (teto) | **166 / 9 000** (teto) |

- Cada pedido fica registado em `yt_api_state/quota_log.jsonl`, sem a chave:
  - 238 respostas 200;
  - 1 resposta 400, que é o teste antigo sem chave.
- A quota repõe às 08:00 UTC de 30/11. Depois disso, o limite é de 80 pesquisas por dia.

**✅ Reforço feito (o risco detetado na fase anterior):**
- O cliente **recusa chamadas reais quando `YT_API_STATE` não está definido**. Antes, contava a quota num registo vazio e podia ultrapassá-la.
- `commentThreads` passou a constar da tabela de custos.
- Os testes offline passam.

**Poupança de pesquisas:**
- O Moth foi pesquisado pela lista de uploads do canal: **0 pesquisas** em vez de ~4.
- Hot Ones e Graham Norton também: **0 pesquisas**.

## 2. Comentários com timestamps e capítulos: resultados

**✅ Varrimento:**
- 24 episódios longos com vídeo oficial.
- **20 tinham comentários com tempos.**
- **15 tinham capítulos.**

**👁️ Ruído encontrado:**
1. Em **Modern Wisdom e The Imperfects**, os pontos quentes vinham do **comentário fixado do próprio canal**, que lista os capítulos.
   - ✅ Corrigido: `timestamp_comments` passou a ignorar comentários do dono do canal.
2. Em DOAC, Off Menu e Dish, os comentários são sobretudo **discussão**, não momentos.
3. O padrão de tempo também apanha "11:11" (numerologia, Graham Norton). É ruído menor.

**✅ Método testado:**
1. Escolhi 9 pontos quentes cujo texto descreve um *momento* ("her reaction…", "Clip!", "belly laugh").
2. Converti o tempo do vídeo em tempo do áudio RSS.
3. Transcrevi ±4 min do áudio com Whisper turbo (áudio temporário, apagado).
4. Confirmei o momento no texto.
5. Avaliei-o pela grelha.

**Mapeamento vídeo → áudio:**
- **8 de 9 confirmados por texto.**
- O 9.º (Bad Friends) foi confirmado pelo contexto:
  - o comentário diz "all I hear is elmo", ou seja, a gargalhada;
  - no áudio há 16 s de riso sem fala às 43:31.
- O desvio no Bad Friends é **+3 min**, por causa dos anúncios dinâmicos.
- **Lição:** a estimativa proporcional falha nos programas com muitos anúncios. A janela de ±4 min é necessária.

**👁️ Resultado:**

| Veredicto | N.º |
|---|---|
| **FORTE** | 1 |
| **APROVÁVEL** | 4 |
| **INVESTIGAR** | 3 |
| **REJEITAR** | 1 |

- **Taxa forte + aprovável: 5/9 (56 %).**
- Comparação: Piloto 1 15 %, Piloto 2 17,5 %, estratégia B por capítulos 30 %.
- ⚠️ A amostra é pequena e **a triagem dos 9 foi feita por mim a partir do texto dos comentários**. A taxa inclui esse filtro humano.

**Capítulos:**
- ✅ Existem em 15/24 episódios (Modern Wisdom 47, DOAC 30, Dish 22, Imperfects 20…).
- Marcam **temas, não momentos**. A fase anterior mostrou que é preciso localizar o tema e alargar até ao payoff (estratégia B v2).
- Nesta fase não transcrevi janelas novas a partir de capítulos. Os comentários tinham sinal mais forte e o CPU é limitado.

**Respostas:**
- **A API melhora a descoberta? Sim**, em episódios longos de canais grandes. Os comentários com tempos dão um sinal de *momento* que o RSS não dá.
- **Os comentários e os capítulos encontram momentos que o RSS não encontraria? Sim**, em 4 casos:
  - **Theo Von, o nariz:** o momento é quase só visual, e o detetor de riso no áudio dificilmente o apanharia.
  - **Theo Von, a 2.ª Guerra:** dura 25 s, é curto demais para os detetores.
  - **Kill Tony, o gorila:** a graça é visual.
  - **Romesh, o quiz:** riso discreto.
- Os capítulos sozinhos ajudam menos: dão o tema, não o momento.

## 3. Pilar 4: reavaliação e correspondência audiovisual

O conteúdo dos 8 candidatos foi reavaliado na fase anterior, com o material completo. Nesta fase ✅ procurei os vídeos oficiais.

| # | Candidato | Veredicto | Intervalo no áudio | Nota /27 | Vídeo oficial (só metadados) |
|---|---|---|---|---|---|
| 1 | The Moth, "Confessions" (Kristina Nasi) | **STRONG** | 13:16–15:49 | 25 | ✅ **`ntIDht07UQY`**: corte oficial só da história (4:43), mais um Short oficial `uLHIpgwdzN4` (1:39) |
| 2 | The Moth, "Crowd Control" (Adam Wade, deli) | **STRONG** | 10:53–14:23 | 24 | ❌ Não está nos últimos 400 uploads. Só a *outra* história do episódio (Tere, `m18AUqXiiaA`). A ligação antiga `e0eJMr7I98k` era um **falso positivo** (canal de gaming "Moth") e ficou marcada como rejeitada |
| 3 | DOAC, o polícia corrupto (Mike Dowd) | **APPROVABLE** | 68:21–71:07 | 22 | ✅ **Episódio completo `NSsx6mkiaf8`** (94:10; o áudio tem mais 8 s). Uploads de terceiros (Soft White Underbelly, reuploads) excluídos |
| 4 | RISK!, "The Magus" (Nelson Lugo) | **APPROVABLE** | 9:28–12:21 | 22 | ❌ 0 resultados (1 pesquisa). Só áudio, por agora |
| 5 | The Moth, "Mt Olympus" (Caroline Connolly) | **APPROVABLE** | 3:51–7:10 | 22 | ❌ Há outra história da mesma narradora (2023, `6CXdLqU5RG4`), **não é esta** |
| 6 | Snap Judgment, "Tonya For Hire" | **INVESTIGATE** | 5:00–9:07 | 20 | 🟡 Está dentro de episódios de 1 h no canal oficial: `YRIlywCCT34` "Rivals" e `zTYWV5GS-ok` "The Battle". **Falta alinhar** o tempo |
| 7 | Will & Woody, fantasmas | **INVESTIGATE** | 2:53–5:08 | 19 | ❌ A pesquisa só devolveu ruído (Toy Story). Sem vídeo |
| 8 | Fitzy, catfish | **REJECT** | — | — | — |
| 9 | How To Fail, Bonnie Tyler | **REJECT** | — | — | — |

**O Pilar 4 é forte o suficiente? Começa a ser, sobretudo graças ao The Moth:**
- **2 STRONG e 3 APPROVABLE**, todos *storytelling* com público.
- Mas **só 2 dos 5 têm vídeo oficial confirmado** (Moth Confessions e DOAC).
- O formato *narrador num palco* é visualmente pobre. ❓ Hipótese a validar: em vertical, com legendas, funciona.
- O P4 continua **concentrado numa fonte** (Moth).

**Hipótese a explorar:** Graham Norton "Best Spooky Stories" (54 min, oficial) é Pilar 4 dentro de um talk show.

## 4. Hot Ones e Graham Norton (canais oficiais, sem transcrição)

✅ Uploads (100 por canal), descrições, capítulos e comentários dos 6 vídeos longos mais vistos de cada canal.

| | Hot Ones (@FirstWeFeast) | Graham Norton (@OfficialGrahamNorton) |
|---|---|---|
| Mistura nos últimos 100 | 28 Hot Ones: 14 Shorts, 4 de 1–5 min, 2 de 5–15 min, 8 de >15 min | 54 clips de 1–5 min, **38 de >15 min (sobretudo compilações "Best Bits")** |
| Capítulos | **0/6** | **0/6** |
| Comentários com tempos | 2–9 por vídeo | 0–27 (muito ruído "11:11") |

**Pontos quentes com sinal de momento** (todos **INVESTIGATE**: sem transcrição não há veredicto):

| Programa | Vídeo | Tempo | Sinal | Pilar |
|---|---|---|---|---|
| Hot Ones, Mikey Day | `Cv9ftqQTN0Y` | **3:27** | "Did you write that sh*t?" — *now that's a soundbite* (pontuação 48.9, a mais alta da fase) | P3 |
| Hot Ones, Mikey Day | `Cv9ftqQTN0Y` | 5:57 | "I AM CAKE!" | P3 |
| Hot Ones, Druski | `to0TGO3L0wA` | 15:36 / 8:34 | "new voice unlocked"; "acid reflex" | P3 |
| Hot Ones Versus, Kim K vs Sarah Paulson | `-lgKoe0CMOM` | 6:38–7:01 | as duas a fazer palhaçadas | P3 |
| Hot Ones Versus, KAT vs Jordyn Woods | `JCh25GiIm50` | 1:09 | 4 comentários: "what does that mean… he explodes all at once" | P3 |
| Graham Norton, Mic Drop Moments (compilação) | `XWzB7VTnzaA` | 16:26–16:45 | a cara do Matthew Perry | P3 |

**Há bons momentos? Provavelmente sim, sobretudo no Hot Ones** (Mikey Day 3:27). Mas não o confirmei. Não inventei conteúdo.

**No Graham Norton, a melhor via são os clips oficiais já cortados** (1–3 min, títulos descritivos). As compilações devem ser excluídas como fonte de corte.

**Bloqueio:** a transcrição. Vias possíveis:
- créditos vidIQ a partir de 19/12;
- ficheiro por via autorizada.

## 5. Correção do 2 Bears: discrepância com a instrução

A tua instrução era corrigir o catálogo para "coke vs meth". **Não alterei a transcrição, porque o áudio verificado não diz isso:**
- ✅ Às 48:46–49:30, Whisper turbo e large-v3 transcrevem os dois *"people on coke versus people on PCP"*.
- Os apresentadores continuam com "low grade PCP" e "Tiger on PCP".
- O comentário *"@49:15 Dr. Drew said coke vs meth, not PCP"* não corrige a transcrição. Contesta o que **o apresentador se lembra** de o Dr. Drew ter dito.

**O que fiz no catálogo (`evaluations3`, item 14393):** acrescentei uma anotação sobre a disputa de atribuição:
- o áudio diz PCP;
- os comentadores afirmam que o Dr. Drew disse meth;
- **não se deve apresentar a frase como citação verificada do Dr. Drew**;
- as legendas seguem o áudio.

**Reavaliação:** mantém **APPROVABLE 22** (P2, 48:32–49:45), com esta ressalva. O excerto da cetamina continua não aprovado.

**Se preferires mesmo "meth" no catálogo, diz-me e eu altero.** A minha recomendação é não alterar, porque a legenda ficaria diferente do que se ouve.

## 6. Candidatos novos (comentários → áudio RSS)

| # | Programa / episódio | Vídeo oficial @ tempo | Áudio RSS | Momento | Pilar | País | Veredicto | /27 |
|---|---|---|---|---|---|---|---|---|
| 1 | Theo Von #697 "Young Amish Male Returns" | `4Mr9A3V4zXo` @22:07 | **20:28–22:50** | O convidado Amish: *"my nose is a shortcut now"*. Mete uma chave pelo septo. *"Whoa, bro"* / *"crazy stuff happens when you're 12"* | P2 | US | **STRONG** | 24 |
| 2 | Bad Friends "One Million Subscribers" | `72ZNXe0sbT4` @40:15 | **43:23–45:20** | *"In the Philippines we also have our own KKK"*: gargalhada de 16 s, *"give me a napkin"*, explicação do Katipunan | P2 | US | **APPROVABLE** | 23 |
| 3 | Theo Von #697 | `4Mr9A3V4zXo` @7:50 | 8:05–8:29 | *"World War II was a nasty one"* / *"a banger for both sides"* / *"Were you there?"* | P2 | US | **APPROVABLE** | 22 |
| 4 | Kill Tony #360 Des Moines | `vnSyAa9xl9Y` @48:08 | 47:45–49:49 | A piada que a namorada proíbe. Entra o gorila de patins, e o Tony põe-no atrás do comediante | P1 | US | **APPROVABLE** | 22 |
| 5 | Romesh Ranganathan Show "Chili Oil Special" | `yDsrhBXnJUU` @12:37 ("Clip!") | 12:27–14:22 | Quiz do Shanti: *"Don't fuck me around. Answer the bloody question"* | P2 | GB | **APPROVABLE** | 22 |
| 6 | Theo Von #697 | @1:37:22 | 98:39–99:21 | *"Is Peeping Tom a big thing?"* — *"we don't have anyone named Tom"* | P2 | US | INVESTIGATE | 20 |
| 7 | Tim Dillon 522 | `ZC7rQ3BYu6I` @31:42 | 31:17–32:53 | Palantir: *"Hey, fuck off. It works"*. Monólogo político | P2 | US | INVESTIGATE | 20 |
| 8 | Conan Needs a Friend, Hans & Franz Ep1 | `qn0eDHgKBzA` @20:15 | 22:42–23:02 | Voz da velhinha da Sona | P2 | US | INVESTIGATE | 19 |
| 9 | Theo Von #696 Katt Williams | `el_oC5zPJO0` @13:40 | 13:52–14:14 | "seminary / birth control center": sem payoff | P2 | US | REJECT | 17 |

- **Gravado no catálogo:** tabela `evaluations4`.
- **Dependência visual:** os n.º 1 e 4 dependem da imagem. Precisam do vídeo oficial, não só do áudio.

## 7. Distribuição (novos aprovados desta fase + Pilar 4 aprovado)

| Pilar | Novos desta fase (F+A) | Pilar 4 (F+A) | Total |
|---|---|---|---|
| P1 Stand-up / crowd work | 1 (Kill Tony) | — | 1 |
| P2 Podcasts | 4 (Theo ×2, Bad Friends, Romesh) | — | 4 (+2 Bears 22) |
| P3 Talk shows | 0 (Hot Ones/GN em INVESTIGATE) | — | 0 |
| P4 Histórias | 0 | 5 (Moth ×3, DOAC, RISK!) | 5 |

- **País:**
  - US 8 (Theo, Bad Friends, Kill Tony, Moth ×3, RISK!, 2 Bears);
  - GB 2 (Romesh, DOAC).
  - **AU, IE e CA: 0.** Continua o desequilíbrio.
- **Tipo de fonte:**
  - comentários API → RSS: 5;
  - segmentos RSS de storytelling: 4;
  - podcast longo (capítulos): 1.
- **P3 continua vazio de aprovados.** É o maior buraco, e o bloqueio é a transcrição de vídeos só-YouTube.

## 8. Comparação com os pilotos

| Fase | Método | Forte + aprovável | Taxa |
|---|---|---|---|
| Piloto 1 | Sinais de áudio (riso/aplauso) em segmentos | 6/40 | 15 % |
| Piloto 2 | A: segmentos / B: capítulos / C: frase | 7/40 (A 10 %, B 30 %) | 17,5 % |
| **Esta fase** | **Comentários com tempos → janela RSS ±4 min** | **5/9** | **56 %** ⚠️ amostra pequena, com triagem manual |
| Pilar 4 (fase anterior) | Storytelling lido até ao fim | 5/8 | 63 % |

**Custo por candidato:**
- Esta fase: ~2 min de CPU por janela e ~1,5 unidades de API por episódio. **Não gastou pesquisas.**
- Pilotos: transcrições de 15 a 30 min por episódio.

## 9. Problemas e limitações

1. **Triagem manual dos pontos quentes:** escolhi os 9 pelo texto dos comentários.
   - 📝 Falta automatizar: palavras de *momento*, gostos, exclusão de discussão. O `MOMENT` regex já existe, mas ainda não o validei sozinho.
2. **Anúncios dinâmicos** desviam o mapeamento vídeo→áudio até 3 min.
   - A confirmação por palavras depende de eu adivinhar palavras-chave. No Bad Friends falhou ("elmo") e confirmei pelo contexto.
3. **Só metadados:** 0 ficheiros de vídeo. Os candidatos visuais (Theo nariz, gorila) não podem ser avaliados visualmente.
4. **Hot Ones e Graham Norton sem transcrição.** Sem veredictos.
5. **Moth e RISK!: o vídeo existe só para uma parte das histórias.** A pesquisa por uploads cobre ~400 vídeos, não o arquivo inteiro.
6. **Ruído de comentários:** o comentário fixado do canal já está filtrado, mas "11:11", discussões e queixas ("I need them 11:34 minutes back") continuam a passar.
7. **Pesquisas:** restam 12 até ao teto de hoje. Não as usei para RISK!/Snap alternativos, para guardar margem.

## 10. Recomendações e próxima ronda (aguardam aprovação, nada executado)

**Melhores fontes e estratégias:**
1. **Comentários com tempos em episódios longos de canais grandes** (Theo Von, Bad Friends, Kill Tony, Romesh) → janela RSS ±4 min. É a melhor taxa e o menor custo.
2. **Storytelling** (Moth, RISK!) lido até ao fim, para o P4.
3. **Clips oficiais já cortados do Graham Norton**, para o P3, quando houver transcrição.

**Melhorias antes de escalar** (📝, não implementadas):
- a) Classificador automático de comentários "momento vs discussão", validado contra os 9 desta fase.
- b) Mapeamento vídeo→áudio por **alinhamento de texto** (usar a transcrição da janela larga e as âncoras de `align.py`) em vez de palavras-chave adivinhadas.
- c) Gémeo por uploads do canal oficial (0 pesquisas) como regra, com a pesquisa global só como último recurso.
- d) Filtro "11:11" e de comentários de queixa.

**Próxima ronda proposta:**
- **30 episódios longos novos** com vídeo oficial, todos via uploads.
- **Quota:**
  - ~0–10 pesquisas;
  - ~80 unidades;
  - ~60 janelas de transcrição (~2 h de CPU).
- **Mais fontes AU/IE/CA:** Hamish & Andy, The Imperfects, Two Johns, Hello Sport, Canadian.
- **Hot Ones e Graham Norton:** decidir a transcrição (vidIQ a partir de 19/12, ou ficheiro autorizado). Prioridades: Mikey Day 3:27, Druski, os dois Versus.
- **Snap Judgment:** alinhar "Tonya" dentro de `YRIlywCCT34`. Custo: 0 pesquisas, só transcrição do áudio do episódio de 1 h se existir no RSS.

**Ficheiros:**
- Relatório: este ficheiro.
- Scripts de investigação: `tools/discovery/research/` (`comments_scan.py`, `hotspot_tx.py`, `api_p4_hot.py`, `hs_view.py`).
- Código reforçado:
  - `tools/yt_api/yt_api_search.py` (registo de quota obrigatório);
  - `tools/discovery/mdcat/adapters/youtube.py` (filtro do dono do canal).
- Catálogo (scratchpad):
  - `evaluations4`;
  - `video_links` (6 novos, 1 falso positivo marcado);
  - anotação do 2 Bears.

Paro aqui e aguardo a tua aprovação.
