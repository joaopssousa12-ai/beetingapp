# MIC DROP: Fase 1, catálogo central multi-fonte (relatório)

**Data:** 29/11/2026. Todos os números são de **execuções reais neste ambiente**, salvo indicação.

**Estado:** implementado e testado. **Não está integrado no pipeline de produção**, que não foi alterado.

**Não houve nesta fase:**
- compras ou contas novas;
- chaves ou credenciais;
- créditos gastos (vidIQ ou Higgsfield);
- emails;
- produção, publicação ou agendamento.

---

## A. O que foi implementado

### Ficheiros (todos novos; nada existente foi substituído)

| Ficheiro | Função |
|---|---|
| `tools/discovery/mdcat/db.py` | Esquema SQLite, deduplicação em 2 camadas (aliases por fonte + chave canónica entre fontes), pesquisa de texto (FTS5) em títulos/descrições e em transcrições |
| `tools/discovery/mdcat/net.py` | HTTP com novas tentativas em 429/5xx; **pára em 401/403** (não contorna controlos de acesso) |
| `tools/discovery/mdcat/adapters/apple_charts.py` | Tops da Apple (US/GB/IE/AU/CA), filtro comédia |
| `tools/discovery/mdcat/adapters/itunes.py` | iTunes Search/Lookup → podcasts + `feedUrl`; códigos de país normalizados |
| `tools/discovery/mdcat/adapters/rss.py` | Episódios, enclosure de áudio, etiqueta `podcast:transcript`, duração e data |
| `tools/discovery/mdcat/adapters/commons.py` | Vídeos com licença livre (licença lida ficheiro a ficheiro) |
| `tools/discovery/mdcat/adapters/dailymotion.py` | Vídeos (só metadados) |
| `tools/discovery/mdcat/adapters/youtube.py` | **API** (quando `YT_API_ENABLED=1` e houver chave) ou **reserva** (sistema atual); capítulos, comentários com tempos (só pela API) e **gémeo em vídeo** |
| `tools/discovery/mdcat/transcripts.py` | Transcrição do editor (SRT/VTT/JSON/texto) → Whisper local; áudio temporário, apagado depois |
| `tools/discovery/mdcat/moments.py` | Gargalhada / aplauso (AST, janelas de 10 s) + emocional / história (texto) |
| `tools/discovery/mdcat/seeds.json` | 98 fontes-semente (68 podcasts + 30 canais de YouTube) |
| `tools/discovery/mdcat/cli.py` | Comandos: seeds, charts, itunes, rss, guests, infer-pillars, publisher-tx, whisper, moments, twin, search, stats |
| `tools/discovery/mdcat/test_offline.py` | Testes sem rede nem chave |
| `tools/discovery/mdcat/README.md` | Uso + **guia da chave da YouTube Data API** |

### Estrutura do catálogo

| Tabela | O que guarda |
|---|---|
| `items` | Podcasts, episódios e vídeos: fonte, título, criador, país, pilar (definido ou provável "2?"), data, duração, URL da página, **URL do ficheiro + tipo**, URL da transcrição, idioma, métricas, licença, **estado editorial**, **estado de direitos**, `used_in`, `first_seen`, `last_checked` |
| `aliases` | Cada (fonte, id) visto → um único item (dedup) |
| `feeds` | Feeds RSS: estado, erro, última leitura |
| `transcripts` | Origem (editor ou Whisper), formato, texto, segmentos [início, fim, orador, texto], com ou sem tempos e oradores |
| `moments` | Gargalhada, aplauso, emocional, história; evidência, excerto, método; `POR AVALIAR (Claude)` |
| `video_links` | Vídeo correspondente: canal, oficial?, duração, **diferença para o áudio**, pontuação, disponibilidade, **método de acesso ao ficheiro**, `file_status` |
| `runs` | Histórico de cada pesquisa ou leitura: encontrados, novos, repetidos, tempo, erros |
| `seeds` | Fontes-semente e estado de resolução |

**As 4 capacidades ficam sempre separadas:**
1. **URL e metadados** (`items`).
2. **Transcrição** (`transcripts`).
3. **Ficheiro de áudio** (`media_url` com `audio/*`).
4. **Ficheiro de vídeo** (`video_links.file_status`, por defeito "sem ficheiro").

**Um URL de vídeo nunca conta como ficheiro acessível.**

### Fontes-semente (`seeds.json`)

**68 podcasts.** Por país:

| País | Podcasts-semente |
|---|---|
| 🇬🇧 GB | 24 |
| 🇺🇸 US | 26 |
| 🇮🇪 IE | 6 |
| 🇦🇺 AU | 7 |
| 🇨🇦 CA | 5 |

Por pilar:

| Pilar | Podcasts-semente |
|---|---|
| 1 | 8 |
| 2 | 32 |
| 3 | 10 |
| 4 | 18 |

**30 canais de YouTube** cobrem os 5 países e os 4 pilares, incluindo sketch:
- 🇮🇪 Foil Arms and Hog;
- 🇦🇺 Aunty Donna;
- 🇨🇦 Baroness von Sketch Show e This Hour Has 22 Minutes;
- 🇺🇸 Key & Peele e SNL;
- 🇬🇧 Graham Norton e Taskmaster.

Os canais ficam como `pendente_api`: os handles só se confirmam com a chave.

**Resolução automática pelo iTunes** (nunca invento URLs de feed): **62 resolvidos, 4 não resolvidos**.
- Não resolvidos: Netflix Is A Joke Radio, Flagrant, Wilosophy, Have A Word.
- Foi detetado um falso positivo ("Have A Word" → um podcast americano com o mesmo nome). Corrigi-o com o campo `artist` para nomes ambíguos.

**Expansão automática por convidados:** extrai os nomes dos convidados dos títulos dos episódios e procura podcasts **apresentados** por essas pessoas, só em géneros de comédia. Fontes novas encontradas:
- Ed Gamble (*The Rock Show*);
- Lee Mack (*I Can't Believe It's Not Buddha*);
- Katherine Ryan (*Write Me Dirty*);
- Rachel Parris e Marcus Brigstocke;
- Guz Khan;
- Pierre Novellie (*BudPod*, *Button Boys*);
- Andy Richter;
- Dusty Slay;
- Gianmarco Soresi (*The Downside*);
- Damien Power (AU).

Ficam marcadas **"FONTE POR VALIDAR"**.

---

## B. Resultados dos testes (quantitativos)

| Métrica | Valor |
|---|---|
| **Podcasts no catálogo** | **235**: US 117 · GB 55 · IE 31 · AU 22 · CA 10 |
| **Episódios** | **90 071**: US 35 358 · AU 20 952 · GB 19 914 · IE 11 345 · CA 2 502; desde 1990 |
| Episódios por pilar | 1: 1 630 · 2: 21 409 (+38 264 "2?") · 3: 11 877 (+417 "3?") · 4: 15 162 (+349 "4?") · sem pilar: 963 |
| **Com URL de áudio** | **90 060** (99,99%); 9 com **vídeo MP4 no próprio feed** |
| **Com transcrição do editor (URL)** | **20 386** episódios (22,6%) |
| Transcrições obtidas (editor) | **650 de 650 (100%)**, ~0,4–0,65 s cada; 341 do Diary of a CEO, as restantes distribuídas por 37 podcasts |
| Transcrições Whisper | **4 episódios** (19 + 3×15 min) |
| **Vídeos** | **195**: Commons 60 (todos com licença: 34 CC BY 3.0, 16 CC BY-SA 4.0, 6 domínio público, 3 CC BY 4.0, 1 CC0) · Dailymotion 90 · YouTube (reserva) 45 |
| **Momentos** | **5 422** em 562 episódios: gargalhada 15 · aplauso 10 · emocional 1 827 · história 3 570 |
| **Gémeos em vídeo** | **15 de 24 (62%)**, todos públicos (oEmbed 200) |
| **Deduplicação** | 2.ª execução RSS: **56 915 encontrados → 0 novos**. Em todas as execuções: 147 075 encontrados → 90 071 únicos (57 004 repetidos absorvidos). Tops: 96 encontrados → 9 novos (87 já existiam via sementes e pesquisa). 0 títulos repetidos no mesmo podcast e na mesma data. Aliases 90 590 → itens 90 501 |
| Taxa de sucesso dos pedidos | **719 de 726 (99,0%)**. Erros: 1 timeout dos tops da Apple (IE, 504; repetido com sucesso), 1 limite da Commons (429), 4 feeds mortos (DNS) |
| Feeds | 227 OK, 4 com erro |

### Tempos e recursos

| Operação | Tempo | CPU |
|---|---|---|
| Resolver 68 sementes | 13–24 s | ~0,7 s |
| Tops (5 países) | 131–200 s (lento por causa dos timeouts da Apple) | < 1 s |
| **Ingestão RSS de 72 feeds (56 915 episódios)** | **54 s** | 12 s |
| RSS incremental (159 feeds novos, 33 245 episódios) | 86 s | — |
| Pesquisas iTunes (4 termos × 5 países) | ~1,5 s por país | — |
| Commons / Dailymotion / YouTube (reserva) | 15 s / 3 s / 5 s | — |
| Transcrições do editor (650) | 350 s | ~7 s |
| Whisper turbo, 19 min de áudio | 199 s (**~5,7× mais rápido que o tempo real**) | 4 núcleos a 100% |
| **Gargalhadas/aplausos (AST), 19 min** | **194 s** (o protótipo levava **1 068 s**: **5,5× mais rápido**) | 4 núcleos |
| Episódio completo (15 min: descarga + Whisper + AST) | 342–368 s | 4 núcleos |
| Momentos por texto (562 episódios) | 50 s | 1 núcleo |
| Gémeos em vídeo (24) | 23 s | ~1 s |
| Pesquisa de texto em títulos | **1–7 ms** | — |
| Pesquisa dentro das transcrições | **18–77 ms** | — |
| **Espaço** | Base: **379 MB** (FTS + descrições + 654 transcrições). Áudio: **0 MB** guardados (temporário, apagado). Pico por episódio: ~30 MB | — |

**Testes offline:** `test_offline.py` passou. Cobre deduplicação, SRT/VTT/JSON, capítulos, adaptador da API com respostas simuladas, comentários com tempos e correspondência de títulos.

---

## C. Qualidade editorial (exemplos reais do catálogo)

> **São candidatos, não aprovações.** A avaliação final é do Claude, segundo o Master Brief e o Playbook, e os direitos ficam todos em **DIREITOS POR VERIFICAR**.

### Pilar 1: Stand-up & Crowd Work

**Jimmy Carr: Crowd Work**, "The Six Pack Won't Get You What You Want" (Tamworth, Austrália). Momentos de **gargalhada** detetados:
- **9:35–11:35:** *"What's going on? Cranes! … Does he work in BDSM? … it sounds ever so manly"*. Crowd work com punchline clara.
- **0:55–2:35:** *"Have you considered becoming a stripper? Feels like the bar is pretty low in this town."*

**Vídeo correspondente encontrado:** canal oficial Jimmy Carr, `TU47yHtTNZs`, **19 s de diferença** em relação ao áudio, pontuação 1,0.

Pela pesquisa ("heckler OR heckle", 96 resultados): *"Jimmy's Left Baffled by Heckler's Dream of James Bond"* e *"Stephanie in Logistics Gets Roasted…"*.

### Pilar 2: Comedy Podcasts

**Parenting Hell** (S13 EP38, 8:00), **história**: *"Guess what happened to me? … No way … a stream of lorries with like rides on it … Josh has made this happen"*.

Gémeos encontrados:

| Podcast | Episódio | Diferença de duração |
|---|---|---|
| **Off Menu** | Jon Richardson | 24 s |
| **Off Menu** | Leo Reich | 31 s |
| **This Past Weekend** | Katt Williams | −114 s |
| **This Past Weekend** | Young Amish Male | −129 s |
| **Nikki Glaser** | #517 | −41 s |

### Pilar 3: Talk Shows, Celebrities & Entertainment

Pesquisa "Graham Norton", 31 resultados, por exemplo:
- *The Blindboy Podcast*: Graham Norton;
- *Kyle & Jackie O*: "Graham Norton talks A-list guests & backstage drama!";
- *How To Fail*: Graham Norton.

Outros:
- **Armchair Expert**, "Worst Job Interview" (pesquisa "worst job"). O gémeo de "Medical Mix Up" foi encontrado.
- **Conan O'Brien Needs A Friend**, Eric Idle: gémeo encontrado (6 s de diferença).

### Pilar 4: Stories & Interesting Conversations (sem gargalhadas)

- **Snap Judgment**, "Genghis Khan" (13:00), **história** sem nenhuma reação sonora: *"a neighbor twice their age had beat them up … I held his collar, and I started punching … the blood is dripping … I'm actually bleeding"*.
- **The Diary of a CEO**, "She Cheated On Me" (3:00–4:00): *"we got home … I said, what's happened? And she said, I've been having an affair with a man from work. And I remember just tears began to stream"*.
- **The Diary of a CEO**, Steve-O (66:20): *"he would call the police … the angrier I would get at the lawyer who was calling the police"*.
- **Jimmy Carr** (14:00): momento **emocional + aplauso**, não gargalhada. Uma espectadora a passar um mau momento: *"You cannot have an easy life and a great character."* O detetor já não o confunde com uma piada.
- **Modern Wisdom** (2 episódios) e **Tim Dillon** (2): gémeos encontrados, com diferenças de 0 a 14 s.

---

## D. Limitações

1. **Fontes ainda não acessíveis:**
   - YouTube API (falta a chave);
   - 30 canais de YouTube por validar;
   - Instagram, TikTok e X (só pelo vidIQ, com créditos);
   - Spotify (exclusivos e sem API de áudio);
   - 4 feeds mortos: The Moth, Ricky Gervais e mais dois. **O iTunes ainda indica URLs antigos** (ex.: feedburner).
2. **Episódios sem versão em vídeo:**
   - **9 de 24** não tiveram gémeo, sobretudo Diary of a CEO, Parenting Hell e Louis Theroux. Os títulos no YouTube são diferentes dos do podcast (cortes, títulos "clickbait").
   - 1 gémeo duvidoso: Hamish & Andy, com o vídeo **10 min mais curto**, provavelmente uma versão editada. Fica marcado, mas pode ser uma correspondência parcial.
   - **Ficheiros de vídeo acessíveis: 0.** Encontrar o vídeo dá só **URL e metadados**; o ficheiro continua a depender das vias já identificadas (import, Drive, campanha).
3. **Transcrição:**
   - só 22,6% dos episódios têm transcrição do editor;
   - o Whisper em CPU leva ~6 min por 15 min de áudio (inclui análise de som);
   - não há separação de oradores no Whisper (só nas transcrições do editor que a trazem).
4. **Deteção de momentos:**
   - "emocional" tem **muitos falsos positivos** (1 827 marcações, por exemplo "sorry" ou "hospital" em contextos banais);
   - "história" apanha também conversa logística ("we landed in Vancouver…");
   - gargalhadas dos apresentadores em podcasts **sem público** (Parenting Hell) não foram detetadas;
   - nada disto decide qualidade: a triagem final tem de ser editorial.
5. **Pesquisa:**
   - é por palavras (FTS), não semântica;
   - a Dailymotion e a reserva do YouTube trazem ruído fora do alvo (ex.: crowd work em hindi, que o Brief não exclui mas que não é prioridade).
6. **Pilar provável:** 38 264 episódios "2?" foram inferidos do género iTunes. A classificação final é editorial.
7. **Espaço:** 379 MB para 90 mil episódios. Cresce sobretudo com as transcrições.

**Melhorias técnicas necessárias:**
- Gémeo pela API, com procura dentro do canal oficial e pelo nome do convidado.
- Separar o "emocional" com contexto (lista mais estrita + vizinhança de aplauso).
- Pesquisa semântica local nas transcrições.
- Fila de Whisper por prioridade.
- Reconfirmar feeds mortos através do Podcast Index (chave grátis, se aprovares).

---

## E. Proposta para as Fases 2 e 3 (não iniciadas)

### Fase 2: enriquecimento e triagem contínua

1. **Fila de prioridade de transcrição.** Primeiro os episódios recentes dos podcasts-semente de cada pilar e país; depois os mais antigos com títulos promissores ("story", "worst", "crowd", nomes de convidados). Transcrição do editor primeiro, Whisper depois. Meta: ~30–40 episódios/dia em CPU (~4 h de processamento).
2. **Afinar a deteção.**
   - Emocional estrito.
   - Gargalhada dos apresentadores (limiar adaptativo por episódio).
   - "Interessante" por pergunta–reação ("no way", "what happened").
3. **Triagem pelo Claude.** Os momentos de maior pontuação de cada pilar passam pela ficha do Playbook. O resultado fica em `editorial_status`, com o motivo.
4. **Descoberta diária agendada** (precisa da tua aprovação): tops + RSS incremental + convidados. Relatório curto de novidades.

### Fase 3: ligação ao vídeo e encaminhamento para produção

1. **YouTube API ativa** (com a tua chave). Inclui:
   - gémeo procurado dentro do canal oficial (playlistItems);
   - capítulos;
   - **comentários com tempos**: confirmar o momento pelo público.
2. **Mapear o tempo do áudio para o vídeo** (diferença + verificação por transcrição).
3. **Router de aquisição ligado ao registo de direitos.** Para cada finalista: via possível (Commons/CC, Drive, campanha, import técnico) e estado de direitos, **sempre separados**.
4. **Pacote para produção:** fonte, tempos de corte, transcrição, pilar e notas. Entra no pipeline atual **sem o alterar**.

**O que falta para um fluxo contínuo:**
- a chave da API;
- aprovar o agendamento diário;
- critérios finais da fila de transcrição;
- decidir como o vídeo dos finalistas é obtido (o ponto que continua dependente das vias autorizadas).

---

## Critérios de sucesso: verificação

| Critério | Resultado |
|---|---|
| 1. Descobre e guarda conteúdo de várias fontes | ✅ 6 adaptadores ativos (Apple, iTunes, RSS, transcrições do editor, Commons, Dailymotion) + YouTube (reserva); 90 501 itens |
| 2. Cresce sem duplicações significativas | ✅ 0 novos na repetição; 57 004 repetidos absorvidos; 0 duplicados por título e data |
| 3. Pesquisa episódios e transcrições por temas | ✅ títulos em 1–7 ms; dentro das transcrições em 18–77 ms (654 transcrições) |
| 4. Encontra momentos sem depender de gargalhadas | ✅ histórias e momentos emocionais por texto (Snap Judgment, Diary of a CEO); 🟡 precisão do "emocional" a melhorar |
| 5. Liga episódios de áudio a vídeo | ✅ 15/24 (62%), com diferença de duração e disponibilidade; 🟡 ficheiro de vídeo continua não acessível automaticamente |
| 6. Acrescentar fontes sem reconstruir | ✅ 1 módulo + 1 linha no REGISTRY; a API do YouTube entra por variável, sem mudar o resto |

**A base de dados de teste fica no scratchpad** (379 MB; não vai para o git): `/tmp/claude-0/-home-user-beetingapp/70e893ff-3144-5897-a3c6-07e8b23226b1/scratchpad/mdcat/catalog.sqlite`

Aguardo a tua aprovação antes de avançar para as Fases 2 e 3.
