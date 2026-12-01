# MIC DROP — Ronda 9: produção normal + Originals sem voz IA

Data: 01-12-2026 · Ramo: `claude/awesome-cerf-puz0s5`

**Como ler os estados:**
- **[IMPLEMENTADO]** — código feito.
- **[TESTADO]** — corrido com dados reais nesta ronda.
- **[PROPOSTA]** — sugestão que precisa da tua decisão.

**O que não foi tocado:**
- Os clips aprovados das Rondas 6, 7 e 8.
- O Original 01 rejeitado (não foi apagado; ficou marcado como "REJEITADO — não repetir").

---

## 1. Descoberta realizada por pilar e fontes [TESTADO]

**Regra aplicada:** procuramos momentos de entretenimento em qualquer género. Não nos limitamos a podcasts de comédia.

**Fontes novas, todas verificadas na API:**
- StarTalk (ciência)
- Stuff You Should Know (cultura)
- Lex Fridman (ciência/tecnologia)
- Colin and Samir (negócios/criadores)
- The Overlap e The Rest Is Football (desporto, GB)
- New Heights (desporto/celebridades)
- Spittin' Chiclets (desporto, CA)

No total há agora 45 canais oficiais e páginas de clips P2/P4, mais as 66 fontes P1/P3.

**Execução integrada** (YouTube + catálogo RSS, como ficou na Ronda 8):
- Catálogo: **27 929 episódios** triados em 32 programas.
- Shortlist: 379 episódios, dos quais 66 com vídeo oficial.

**Candidatos novos hoje: 75**

| Pilar | Candidatos novos |
|---|---|
| P1 | 14 |
| P2 | 13 |
| P3 | 21 |
| P4 | 27 |

A pesquisa temática para os Originals (6 pesquisas) encontrou duas séries de material forte:
- celebridades que conheceram a Rainha;
- a "Passenger Princess" da Amelia Dimoldenberg, com pilotos de F1.

**Importações grátis (0 créditos):**
- 23 ficheiros: 19 em 1080p e 2 em 720p.
- 1 rejeitado por desfocagem forte (Miriam Margolyes).

**Análise:**
- 23 transcritos e analisados.
- Todos os vereditos foram dados por mim depois de ler a transcrição. A nota automática serviu só de orientação.

## 2. Melhores novos candidatos

| Momento | Pilar | Decisão |
|---|---|---|
| O esquiador que desapareceu e reapareceu em Sacramento (Flagrant) | P4 | **Clip produzido** |
| Richard Hammond: o coma e o "can I shout at him?" (High Performance) | P4 | **Clip produzido** |
| Sofia Vergara: "What have I said?" (Letterman) | P3 | **Clip produzido** |
| Namoro "casual" com um amigo (The Moth) | P4 | **Clip produzido** |
| Jackie Chan, Michael Sheen, Simon Pegg, Daniel Craig, Kunal Nayyar e Alan Cumming a conhecer a Rainha | P3 | Guardados para o **Original A** |
| Sainz, Piastri e Russell na "Passenger Princess" | P3 | Guardados para o **Original B** |
| Tacarra Williams: crowd work "would you tell your partner?" | P1 | Produzido, mas **não entregue**: a fonte traz legendas do canal embutidas (duplicam as nossas) e a capa sai sem rosto. Fica em reserva. |
| Kanisha Buss: stand-up sobre maternidade | P1 | Reserva. Humor negro forte (piadas sobre abanar bebés, mães que matam filhos) com risco nas regras do TikTok. **Não foi rejeitado; a decisão é tua.** |
| Bad Friends, TigerBelly (Mark Normand), YMH (namorado na prisão), Off Menu, Chicken Shop Date (Zara Larsson), Andrew Callaghan, Hamish & Andy | P1–P4 | Reserva: sem momento isolável forte |

**Falta P2 hoje.** Os clips de podcasts de comédia importados não tinham nenhum momento forte. Preferi não forçar.

## 3. Clips produzidos [TESTADO]

Todos passaram no QC técnico (1080×1920, cerca de −18 LUFS, legendas sem buracos, sem pretos, fonte em 1080p). Também verifiquei à mão as folhas de frames e as capas.

| Ficheiro | Pilar | Duração | Série |
|---|---|---|---|
| `clip01_P4_esquiador_desaparecido_flagrant.mp4` | P4 · US | 131 s | NO WAY THAT HAPPENED |
| `clip02_P4_richardhammond_highperformance.mp4` | P4 · GB | 74 s | CELEBRITY STORIES |
| `clip03_P3_sofiavergara_letterman.mp4` | P3 · US | 33 s | THE AWKWARD MOMENT |
| `clip04_P4_casualdating_themoth.mp4` | P4 · US | 142 s | MIC DROP MOMENTS |

**Captions (EN):**
1. A firefighter vanished on a ski trip in New York… 7 days later his wife got a phone call from Sacramento 😳 #NoWayThatHappened #Flagrant #storytime #MicDrop
2. Richard Hammond was one step from death in a coma… then his wife asked the doctor one question 💛 #CelebrityStories #RichardHammond #TopGear #HighPerformance #MicDrop
3. Letterman asked Sofia Vergara if Colombia is safe now… 😬 #TheAwkwardMoment #SofiaVergara #Letterman #MicDrop
4. Her friend asked if they could date "casually"… she took it very literally 💔 #MicDropMoments #TheMoth #storytime #dating #MicDrop

**Ordem sugerida de publicação:** 3 (curto, P3), 1, 2, 4. Assim não saem dois P4 seguidos logo no início.

## 4. Mic Drop Originals — nova direção [IMPLEMENTADO + TESTADO em imagens de estilo]

**Decisão registada:** não usar voz IA nem narração nos Originals.
- Ficou escrita em `series.json` e no próprio `originals.py`.
- O Original 01 ficou marcado como rejeitado, para não ser repetido.

**`originals.py` foi reescrito (v2).** Os elementos disponíveis são:
- cartões de título e pergunta (fonte Anton, preto/branco/#FFD60A, etiqueta amarela);
- emblema de ranking (#5…#1, ou A/B) com o nome da pessoa por cima do excerto;
- texto de contexto curto acima da imagem;
- ecrã dividido **VS** para o WHO WINS?;
- efeitos sonoros simples, sintetizados localmente (whoosh, hit, ding), sem licenças de terceiros;
- os excertos usam o mesmo `render_letterbox` dos clips, com as legendas palavra a palavra;
- marca e capa estilo A iguais às dos clips.

**Testado:** o modo `--frame` gera imagens de estilo. Na revisão encontrei e corrigi duas coisas: o emblema sobrepunha-se ao texto de contexto, e o emoji não aparecia.

## 5. Os 3 conceitos para o primeiro Original [PROPOSTA — escolhe um]

As imagens estão em `entrega_ronda9/conceitos_original/`. São frames reais do aspeto final, não o vídeo.

### A. TOP 5 — "Celebs who met the Queen (ranked by how badly it went)" ⭐ recomendado

- **Excertos, já obtidos em 1080p:**
  - #5 Daniel Craig: a Rainha diz "he's the one that doesn't smile" (Colbert)
  - #4 Kunal Nayyar: ataque de pânico no palácio, e a Rainha confunde-o (Ellen)
  - #3 Simon Pegg: 30 segundos de silêncio real e o príncipe Philip a perguntar-lhe pela "voz de rato" (Graham Norton)
  - #2 Michael Sheen: recebe a OBE e depois a Rainha empurra-o (Graham Norton)
  - #1 Jackie Chan: "my head is empty… please don't talk to me anymore" (Graham Norton)
  - Reserva: Alan Cumming, cuja patrulha de escuteiros perdida não teve boleia da Rainha (Seth Meyers)
- **Estrutura:** cartão de título (2 s), depois de #5 a #1 cada um com emblema, nome, contexto de uma linha e o excerto cortado até à punchline (12–18 s). Fecha com "WHO HAD IT WORST? comment your #1" (2 s).
- **Duração estimada:** 80–90 s.
- **Porque pode funcionar:**
  - a premissa percebe-se em 2 segundos;
  - o público UK/US conhece toda a gente;
  - 4 programas diferentes;
  - cada história tem payoff próprio;
  - o ranking convida à discussão ("Jackie Chan should be #1").
- **Cuidado:** 3 dos 5 vêm do Graham Norton, por isso não convém publicá-lo no mesmo dia de um clip do GN.

### B. WHO WINS? — "Worst driving lesson: Carlos Sainz vs Oscar Piastri"

- **Excertos:** dois episódios da Passenger Princess (Amelia Dimoldenberg), ambos em 1080p. George Russell fica como alternativa.
- **Estrutura:**
  1. Ecrã VS com a pergunta (2 s).
  2. A — Sainz (20–25 s): ela sem carta de condução, ele a passar pelos cones.
  3. B — Piastri (20–25 s).
  4. VS final: "WHO WINS? A OR B" (2,5 s).
- **Duração estimada:** 50–60 s.
- **Porque pode funcionar:**
  - é o formato WHO WINS? na sua forma mais pura;
  - muito visual;
  - fãs de F1 comentam muito;
  - é o mais rápido de produzir.
- **Limite:** os dois momentos vêm de um único criador, por isso a nossa contribuição é a comparação e o enquadramento.

### C. THE MIC DROP LIST — "3 people who woke up… where?!"

- **Excertos:**
  1. Vinnie Jones, algemado à cama do hospital.
  2. O esquiador encontrado no aeroporto de Sacramento.
  3. Richard Hammond, a sair do coma.
- **Estrutura:** cartão de título, depois 3 capítulos (≈20 s cada) com o mesmo estilo de cabeçalho, e o fecho "WHICH ONE IS WORST? 1, 2 or 3".
- **Duração estimada:** 70 s.
- **Porque pode funcionar:** o tema é forte e é um P4 com tensão real.
- **Limite:** os 3 momentos já foram, ou vão ser, publicados como clips. Só faz sentido semanas depois, ou com material novo.

## 6. Recomendação e o que falta até domingo, 6 de dezembro

**Recomendo o A (TOP 5 da Rainha):**
- tem a premissa mais universal;
- tem material forte de 5 programas diferentes;
- mostra um formato reconhecivelmente nosso (ranking, emblemas, pergunta final).

O B é um bom segundo teste para a semana seguinte, porque introduz o WHO WINS?.

**O que falta:**
1. **Tu** escolhes o conceito (A, B ou C), em qualquer dia até quinta.
2. **Eu** fecho os cortes ao segundo, com punchlines de 12–18 s, e produzo (cerca de 30 min de render).
3. Verificação visual (folha de frames + capa), depois envio-te o vídeo e a caption.
4. **Tu** revês e publicas.

Todo o material do A e do B já está importado e transcrito. Não é preciso gastar créditos.

## 7. Rotina diária

1. **(Código)** `operate.py discover` — YouTube + catálogo RSS, todos os géneros.
2. **(Sessão)** Escolho ~10 títulos de P1–P4, faço a importação grátis no vidIQ e corro `operate.py ingest`.
3. **(Código)** `operate.py analyse`.
4. **(Sessão)** Leio as transcrições, dou os vereditos e corro `plan` e `produce`.
5. **(Sessão)** Verificação visual: legendas duplicadas da fonte, capa com rosto.
6. **(Tu)** Aprovas e publicas.
7. **(Semanal)** Proponho 2–3 conceitos de Original com imagens de estilo → tu escolhes → produzo.

---

**Custo da ronda:** 0 € · 0 créditos · quota YouTube dentro do limite.

**Ficheiros novos ou alterados:**
- `tools/discovery/autopilot/originals.py` (v2, sem voz)
- `tools/discovery/autopilot/series.json`
- `tools/discovery/autopilot/sources_p24.json` (+8 fontes)
- `tools/discovery/autopilot/originals_specs/concA/B/C*.json`
- `tools/discovery/autopilot/originals_specs/orig01` (marcado rejeitado)
