# MIC DROP — Ronda 8: descoberta real (P2/P4) + Mic Drop Originals

Data: 30-11-2026 · Ramo: `claude/awesome-cerf-puz0s5`

**Legenda de estado:**
- **[IMPLEMENTADO]** código feito e a correr;
- **[TESTADO]** corrido com dados reais nesta ronda;
- **[PROPOSTA]** ainda só sugestão.

**Intactos:** os 6 clips da Ronda 6 e os 3 aprovados da Ronda 7 (Irwin, Martin Short, Colyar). Verifiquei as datas dos ficheiros: nenhum foi alterado.

---

## 1. O que impedia a descoberta de P2 e P4

O percurso real dos dados, etapa a etapa (`mdcat → RSS → momentos → candidatos → vídeo → ficheiro → avaliação → produção`):

| Etapa | O que estava a acontecer |
|---|---|
| mdcat / RSS | 104 724 episódios, 45 034 classificados P2/P4. **Nunca eram lidos pela descoberta ativa.** |
| Momentos | 5 790 momentos já detetados em 621 episódios, todos "POR AVALIAR". **0** chegaram a candidato. |
| Candidatos | `operate.py discover` só chamava `discover.py`, que só lê uploads de canais YouTube. **0 dos 61 candidatos da Ronda 7 tinham `item_id`.** |
| Fontes YouTube | `sources.json` tinha **0 canais P4** e 3 P2. Os 2 canais P4 encontrados automaticamente foram descartados. |
| Filtros | Duração máxima de 8 min. Os clips oficiais de podcasts têm quase sempre 8–15 min, por isso caíam fora. |
| Ordenação | Ranking único por "outlier": os clips de talk show/stand-up (milhões de views) empurravam os podcasts para fora do top 40. |
| Correspondência | `find_twin_v2` já existia no mdcat, mas só tinha sido usado em pilotos manuais, nunca no fluxo. |

**Conclusão:** antes desta ronda, **0 episódios do catálogo** eram efetivamente considerados pelo processo de descoberta. Não era falta de conteúdo; a ligação nunca tinha sido feita.

Também encontrei ruído no catálogo. Cerca de 37 mil episódios estão em programas "2?"/"4?" que vieram de pesquisas por palavras-chave: histórias infantis, podcasts sobre a Bíblia, temas não ingleses. A descoberta agora ignora esses programas e trabalha sobre os programas reais que têm canal oficial.

## 2. O que foi corrigido [IMPLEMENTADO + TESTADO]

Não reconstruí nada: base de dados, produção, legendas e QC ficaram iguais. As alterações foram estas:

1. **`catalog_bridge.py` (novo)** liga o catálogo ao fluxo:
   - **Triagem rápida** só por metadados (título, descrição, convidado, transcrição do editor, momentos já detetados) sobre todos os episódios dos programas ligados. Não analisa áudio.
   - **Correspondência:** procura primeiro a **página oficial de clips** do programa (momento já isolado, curto, sai em 1080p na importação grátis) e só depois o episódio completo no canal oficial (longo, sai em 360p, fica como reserva).
     - Regras: nome do convidado no título; data entre 0 e 180 dias depois do episódio; nada de Shorts verticais; nada de trailers.
   - **Promoção:** um candidato por par episódio + vídeo, com o `item_id` mantido.
   - Episódios sem vídeo ficam registados como `rss_episode` e não bloqueiam os restantes.
2. **`sources_p24.json` (novo):** 37 canais oficiais e páginas de clips, todos verificados na API e ligados ao programa RSS correspondente.
3. **`discover.py`:**
   - limite de duração por fonte (até 15 min para clips de podcast);
   - fontes "evergreen" (sem limite de idade, até 150 uploads por canal);
   - **reserva de lugar por pilar (30/30/20/20)**: é só orientação, os lugares que sobram são preenchidos pela nota.
4. **`operate.py discover`** corre agora YouTube **e** catálogo na mesma execução. Exclui vídeos que já estão no catálogo de candidatos e corta a etiqueta (chip) em palavras inteiras.
5. **Testes:** `test_bridge.py` (novo) passa, e também passam `test_engine.py`, `yt_api/test_offline.py` e `mdcat.test_offline`.

## 3. Fontes e páginas oficiais de clips pesquisadas [TESTADO]

**P2 — páginas de clips / canais oficiais:**
- Theo Von Clips (+ canal principal);
- Bad Friends Clips;
- YMH Clips + YMH Studios (Your Mom's House, 2 Bears 1 Cave);
- TigerBelly Clips;
- FLAGRANT CLIPS;
- Stavvy's World;
- Rick Glassman;
- SmartLess;
- Team Coco (Conan Needs a Friend);
- Off Menu (GB);
- Parenting Hell Highlights (GB);
- No Such Thing As A Fish (GB);
- Jack Whitehall (GB);
- The 2 Johnnies (IE);
- Hamish & Andy (AU);
- Fitzy & Wippa (AU);
- Kill Tony (P1).

**P4:**
- JRE Clips;
- The Diary Of A CEO;
- Modern Wisdom (Chris Williamson);
- High Performance;
- The Rest Is History;
- The Moth;
- Snap Judgment;
- StoryCorps;
- Soft White Underbelly;
- Danny Jones Clips;
- Shawn Ryan Show;
- Louis Theroux Podcast;
- The Imperfects (AU);
- Club Shay Shay;
- Impaulsive.

**P3 extra:** Call Her Daddy, Armchair Expert, Amelia Dimoldenberg (Chicken Shop Date).

**Não encontrados ou sem canal útil:**
- página oficial de clips da DOAC: a que existe tem 53 subscritores, não é oficial;
- Hot Ones: está no First We Feast, que já estava nas fontes;
- 2 Bears 1 Cave: está dentro do YMH Studios;
- canal próprio da Chicken Shop Date;
- Snap Judgment: só tem 89 vídeos.

Mantêm-se as 66 fontes P1/P3 anteriores.

## 4. Quantos episódios e vídeos foram realmente considerados [TESTADO]

| Origem | Considerados | Resultado |
|---|---|---|
| Catálogo RSS (26 programas ligados a canais oficiais) | **22 908 episódios triados** por metadados | 6 455 com sinal; shortlist de **307** (P2 168, P4 108, P3 24, P1 7) |
| YouTube (96 canais) | **6 576 vídeos** vistos, 3 753 elegíveis | 48 escolhidos com reserva por pilar |
| Quota YouTube no dia | pesquisa 46/80, geral ~2 400/9 000 | 0 € |

## 5. Momentos interessantes encontrados por pilar [TESTADO]

**Candidatos novos nesta ronda: 132.**

| Pilar | Novos | Com vídeo oficial | Ronda 7 (comparação) |
|---|---|---|---|
| P1 Stand-up & Crowd Work | 19 | 19 | 33 |
| **P2 Comedy Podcasts** | **47** | 31 | 7 |
| P3 Talk Shows | 14 | 13 | 21 |
| **P4 Stories & Conversations** | **52** | 35 | **0** |

- **Por país:** US 59, GB 54, AU 17, CA 2. A Irlanda está nas fontes (2 Johnnies), mas não entrou no top desta corrida.
- **Origem dos 132:**
  - 48 clips YouTube;
  - 23 pares RSS → clip oficial;
  - 27 pares RSS → episódio completo;
  - 34 episódios RSS sem vídeo (registados, não bloqueiam).

**Analisados a fundo** (transcrição palavra a palavra + curva de riso): 10, escolhidos por mim a partir dos títulos.

| Clip | Pilar | Pré-nota | Decisão |
|---|---|---|---|
| Theo Von × Johnny Hamcheck — hitchhiker em fuga da polícia | P2 | 24 | **APROVADO** |
| Danny Trejo × Modern Wisdom — Manson "hipnotizava" a cela | P4 | 16 → 23 | **APROVADO** (a pré-nota automática subestimou uma história sem riso; o operador corrigiu) |
| Vinnie Jones × Louis Theroux — algemado à cama do hospital | P4 | 16 → 23 | **APROVADO** (idem) |
| Sanjeev Bhaskar × Off Menu — o donut | P2 | 23 → 22 | **APROVADO** |
| Laura Benanti × The Moth — cruzeiro gay no Alasca | P4 | 25 | Usado no **Original 01** (13 min: demasiado longo para clip) |
| Hamish & Andy — DMs de "ciência" (AU) | P2 | 24 → 20 | Reserva (payoff fraco) |
| Carol Vorderman × Parenting Hell | P2 | 22 → 20 | Reserva |
| YMH × Ari Matti | P2 | 22 → 19 | Reserva (jogo visual) |
| Katie Price × Louis Theroux | P4 | 22 → 19 | Reserva (alegações tabloide sobre pessoas identificáveis) |
| Olivia Wilde × Louis Theroux | P4 | 13 → 12 | Rejeitado (política) |

## 6. Correspondência com vídeo e ficheiros obtidos [TESTADO]

- **Correspondência (catálogo):** 50 de 307 episódios ligados a um vídeo oficial.
  - 23 a um **clip oficial** (P4 13, P2 9, P3 1);
  - 27 ao episódio completo.
  - A precisão foi verificada à mão: a primeira versão tinha 3 falsos positivos (nomes extraídos mal); depois da correção, 0 nos 40 verificados.
- **Ficheiros obtidos:** **10 de 10** importações vidIQ grátis (0 créditos), com a qualidade real medida no ficheiro:
  - **7 em 1080p.**
  - **3 em 720p** (clips de 8–15 min: Off Menu, Parenting Hell, The Moth). São aceitáveis; o de Parenting Hell tem bitrate baixo (186 kbps) e fica em reserva.
- **Nota de calibração:** o detetor de nitidez marca como "desfocados" os planos de estúdio com fundo desfocado (Louis Theroux, Modern Wisdom). Visualmente estão bons, por isso ficam "APROVADO COM RESERVAS" e não são rejeitados.

## 7. Clips produzidos [TESTADO]

Todos passaram no QC: 1080×1920, cerca de −18 LUFS, legendas sem buracos, sem frames pretos. Fiz verificação visual das folhas de frames e das capas. Duas capas foram refeitas porque mostravam cadeiras vazias e o apresentador em vez do convidado.

| Ficheiro | Pilar | Duração | Fonte | Série |
|---|---|---|---|---|
| `clip01_P2_hamcheck_theovon.mp4` | P2 · US | 59 s | 1080p | NO WAY THAT HAPPENED |
| `clip02_P4_trejo_modernwisdom.mp4` | P4 · US/GB | 150 s | 1080p | PODCAST STORIES THAT SOUND FAKE |
| `clip03_P4_vinniejones_louistheroux.mp4` | P4 · GB | 60 s | 1080p | CELEBRITY STORIES |
| `clip04_P2_sanjeevbhaskar_offmenu.mp4` | P2 · GB | 123 s | 720p | BRITISH COMEDY |

**Captions (EN, para colar):**
1. A hitchhiker got into a stranger's car… turns out the driver was running from the police 😳 #NoWayThatHappened #TheoVon #podcast #storytime
2. Danny Trejo says he met Charles Manson in county jail… and that Manson could hypnotise people. #PodcastStories #DannyTrejo #ModernWisdom #storytime
3. Vinnie Jones woke up in a hospital in South Dakota… handcuffed to the bed 🚔 #CelebrityStories #VinnieJones #LouisTheroux
4. Sanjeev Bhaskar panic-ate a whole doughnut and it just would not go down 🍩😂 #BritishComedy #OffMenu #SanjeevBhaskar

**Prontos a produzir sem nova importação:** a Moth em 2 partes (pai e as direções, 404–465 s; a festa de cabedal, 495–640 s). Também há 25 clips oficiais P2/P4 identificados e ainda não importados.

## 8. Mic Drop Originals

### 8.1 Séries organizadas [IMPLEMENTADO: `series.json`]

As 17 séries do Master Brief foram mantidas, sem conceito novo.

| Linha | Séries |
|---|---|
| **Clips** (momento de terceiros, edição simples, sem voz IA) | MIC DROP MOMENTS (defeito), BRITISH COMEDY, CELEBRITY STORIES, CROWD WORK CHAOS, PODCAST STORIES THAT SOUND FAKE, THE AWKWARD MOMENT, ONE STORY ONE PUNCHLINE, THE BEST OF BRITISH TV |
| **Originals** (guião nosso + voz IA) | TOP 5, RANKED, YOU WON'T BELIEVE THIS STORY, MIC DROP REACTS, WHO WINS?, THE MIC DROP LIST, MIC DROP ORIGINALS (guarda-chuva) |
| **As duas** | NO WAY THAT HAPPENED (clip, ou recapitulação narrada de 2–3 histórias), WILD PODCAST TAKES (clip, ou veredito nosso no estilo REACTS) |

### 8.2 Fluxo de produção de um Original [IMPLEMENTADO + TESTADO: `originals.py`]

Cada Original é descrito num ficheiro de especificação (JSON) com:
- conceito e ângulo editorial;
- guião original em inglês;
- os momentos de suporte e respetivos tempos;
- capa, caption e fontes.

O que o `originals.py` faz com esse ficheiro:
- Gera a voz IA localmente com **Kokoro TTS**: grátis, modelo Apache-2.0, sem conta nem créditos. Nunca imita pessoas reais.
- Monta as partes narradas com legendas palavra a palavra sobre um fundo desfocado do momento seguinte.
- Monta os momentos reais com o mesmo `render_letterbox` dos clips.
- Aplica a marca (chip "MIC DROP ORIGINALS" + barra amarela) e a capa estilo A, com os scripts aprovados.

### 8.3 Primeiro Original de teste [TESTADO]

**`ORIGINAL01_youwontbelieve_benanti.mp4`** — série YOU WON'T BELIEVE THIS STORY · P4 · 111 s · −17,3 LUFS · 720p na fonte.

- **Estrutura:**
  1. Hook narrado: "Broadway star Laura Benanti was going through her second divorce when her agent called with the strangest job offer of her life."
  2. Ela própria: a chamada da agente.
  3. Narração: a família inteira vai no cruzeiro.
  4. Ela: o pai a dar direções no navio.
  5. Narração: a última noite.
  6. Ela: a plateia vestida para a festa de cabedal.
  7. Final narrado + pergunta ("Would you have kept the note?").
- **Guião:** 100 % nosso. As citações são as palavras dela, em vídeo, como prova. Não há citações inventadas.
- **Voz:** bm_george (britânica, provisória até escolheres; ver 9).
- **A melhorar:** 111 s é longo para um Original; o alvo é 60–90 s, cortando o 2.º momento para cerca de 25 s. As partes narradas também podiam mostrar uma imagem nítida pequena em vez de só o fundo desfocado.
- **Caption:** She went through a divorce… then took her whole family on a gay cruise to Alaska 🛳️ Story told by Laura Benanti at The Moth. #YouWontBelieveThisStory #MicDropOriginals #TheMoth #storytime
- **TikTok:** marcar como conteúdo com voz gerada por IA.

### 8.4 Formatos a testar primeiro [PROPOSTA]

1. **YOU WON'T BELIEVE THIS STORY:** já testado. O P4 agora tem muito material (Moth, StoryCorps, Louis Theroux, JRE Clips).
2. **THE MIC DROP LIST (3 itens):** por exemplo "3 podcast stories that sound made up", usando momentos que **não** foram publicados como clips.
3. **WHO WINS?:** 2 momentos frente a frente (por exemplo "worst hitchhiker story" ou "best celebrity arrest story"), com votação nos comentários. É o mais barato de produzir.

O TOP 5 fica para quando houver 8–10 candidatos fortes do mesmo tema. Ritmo proposto: **1 Original por semana** (cerca de 10–20 %).

## 9. O que depende de ti

1. **Aprovar ou rejeitar** os 4 clips e o Original 01 (incluindo o hook e a duração do Original).
2. **Escolher a voz** dos Originals: `vozes_britanicas_amostra.mp3` tem 6 vozes britânicas grátis, ditas "Voice 1" a "Voice 6" (George, Fable, Daniel, Lewis, Emma, Isabella). Fica fixa depois disso.
3. **Publicar** (sempre manual).
4. **Estar na sessão** para as importações vidIQ: são ferramentas MCP e não funcionam sem sessão.
5. **Decisões opcionais:**
   - a tarefa diária agendada (continua só preparada, não criada);
   - gastar créditos para episódios longos (R5);
   - enviar para o Drive ficheiros HD de episódios completos, o que evita os 360p.

## 10. Rotina diária simples [PROPOSTA, com tudo já executável]

1. **(Código, ~5 min)** `operate.py discover`: canais YouTube + catálogo RSS na mesma execução, com reserva de lugar por pilar.
2. **(Sessão, ~10 min)** Leio a lista P1–P4 e escolho cerca de 10 títulos; tu podes vetar. Importação vidIQ grátis e depois `operate.py ingest` (qualidade real).
3. **(Código, ~20 min)** `operate.py analyse`: transcrição + curva de riso + melhor janela.
4. **(Sessão, ~15 min)** Leio as transcrições e dou os vereditos: segmento, hook, payoff e série. As histórias sem riso são avaliadas pelo conteúdo.
5. **(Código)** `operate.py plan --n 6` e depois `operate.py produce`.
6. **(Sessão)** Verificação visual: folhas de frames e capas (a capa tem de mostrar a pessoa nomeada).
7. **(Tu)** Aprovar e publicar.
8. **(Semanal)** 1 Original (`originals.py SPEC.json`), mais métricas Metricool e CSV do TikTok Studio.

---

**Custo da ronda:** 0 €; 0 créditos vidIQ; quota YouTube dentro dos limites.

**Ficheiros novos ou alterados:**
- `tools/discovery/autopilot/catalog_bridge.py`
- `sources_p24.json`
- `discover.py`
- `operate.py`
- `series.json`
- `originals.py`
- `originals_specs/orig01_benanti_cruise.json`
- `test_bridge.py`
