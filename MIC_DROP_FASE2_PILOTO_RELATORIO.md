# MIC DROP: Fase 2 (piloto) e preparação da Fase 3 (relatório)

**Data:** 29/11/2026. Todos os números vêm de **execuções reais** neste ambiente.

**O que não foi feito:**
- integrar no pipeline;
- produzir ou exportar clips;
- publicar ou agendar;
- ativar processos recorrentes;
- usar credenciais ou chaves;
- gastar créditos;
- enviar emails.

A avaliação editorial é minha (Claude), segundo o Playbook v1.0 (grelha de 10 critérios, editorial /27, limiar inicial ≥ 22). **Os direitos estão todos em DIREITOS POR VERIFICAR**, separados da avaliação.

---

## 0. Respostas curtas às 8 perguntas

| # | Pergunta | Resposta |
|---|---|---|
| 1 | Encontra bons momentos fora dos podcasts de comédia? | **Sim, mas pouco.** O candidato FORTE mais original veio de um podcast de **saúde mental** (*The Imperfects*). 3 dos 14 candidatos vêm de géneros que não são comédia. A maior parte dos episódios não-comédia do piloto (negócios, política, longevidade, futebol) não deu nada utilizável **nas janelas analisadas**. |
| 2 | Encontra clips em programas como o Hot Ones? | **Ainda não testável.** O Hot Ones **não tem feed de podcast** (é só YouTube). Sem transcrições do vídeo (API ou créditos) não há análise. Talk shows com feed (Conan, Desert Island Discs) deram só "investigar" ou "rejeitar". |
| 3 | Encontra histórias sem depender de gargalhadas? | **Sim.** *Snap Judgment* (miúda de 12 anos contra o vizinho), *Stuff You Should Know* (a confissão de Chester Weger) e *The Imperfects* foram detetados pelo texto (história, reação, revelação), sem reação sonora. |
| 4 | A triagem produz candidatos fortes? | **Alguns.** 6 fortes ou aprováveis em 40 episódios (15%). Os 6 têm arco e payoff claros. **A precisão dos detetores é baixa:** dos ~110 momentos que li, ~14 deram candidato (~13%). Os detetores servem para filtrar, não para decidir. |
| 5 | A diversidade melhora? | **Sim, nas fontes; não no equilíbrio por pilar.** 33 programas, 5 países e 9+ géneros no piloto. Os candidatos fortes concentram-se no **Pilar 1** (stand-up e crowd work, com público). Os Pilares 2, 3 e 4 deram sobretudo "investigar". |
| 6 | A correspondência áudio/vídeo é fiável? | **Razoável, a favor da precisão.** v2: **17/24 (71%) sem erros** na revisão manual (v1: 15/24, com 1–2 duvidosos), mais 4 clips oficiais do mesmo episódio. Nos candidatos do piloto: **7/14** com vídeo encontrado (6 em canais oficiais). O mapeamento exato de tempos foi testado (erro 0 s), mas **só com a transcrição do vídeo**, que ainda não temos. |
| 7 | Reduz o trabalho manual? | **Sim, na descoberta e na localização.** De 104 467 episódios passou-se a 40, depois a 283 momentos, depois a ~110 lidos e a 14 candidatos, com tempos. Continua a ser preciso ler (o Claude) e ouvir antes de produzir. |
| 8 | O que impede obter os ficheiros de vídeo? | **Nenhuma via automática dá o ficheiro de vídeo do YouTube.** A API dá metadados. As vias continuam a ser o ficheiro do titular (Drive), uma campanha com licença ou o import técnico (vidIQ, direitos por verificar). Fora disso, só a Commons (CC) e enclosures de vídeo em RSS (9 em 104 mil). |

---

## 1. O que foi implementado

### Implementado e testado ✅

| Componente | Ficheiro | O que faz |
|---|---|---|
| Fontes além da comédia | `seeds.json` (+35 sementes) | Entrevistas, desporto (New Heights, Rest Is Football, Spittin' Chiclets, Off The Ball), negócios, cultura, culinária (Table Manners), histórias (The Imperfects, Conversations). **O género do programa não define o pilar:** o pilar é atribuído ao **momento**. |
| Resolução de sementes com pausas | `cli.py` (`ITUNES_PACE`) | O iTunes devolve **403 em rajada**. A resolução passou a ser incremental e com pausas de 3–12 s: 81 de 102 resolvidas. |
| Seleção do piloto | `pilot.py` | 40 episódios de 33 programas: potencial do título + convidados, **de todas as datas** (sem preferência por recentes), e fontes usadas recentemente pelo Mic Drop despromovidas |
| Fila de transcrição | `pilot.py` + `transcripts.py` | **Primeiro a do editor, depois Whisper**, numa janela (3–23 min) para limitar o processamento |
| Detetores v2 | `moments.py` | Gargalhada do público / **gargalhada baixa** (limiar adaptativo: anfitriões sem público) / aplauso / **emocional estrito** / história **com payoff** / **reação** / **revelação** / `[laughter]` no texto / **filtro de alucinações do Whisper** / curva guardada (reanálise sem novo download) |
| Avaliação editorial | tabela `evaluations` | Veredicto, pilar, início e fim, hook, payoff, retenção, duração, problemas, grelha do Playbook |
| Gémeo em vídeo v2 | `youtube.py: find_twin_v2` | Título, **convidado**, canal, **data**, duração (episódio completo, versão editada ou clip), prefixo de série, **número do episódio** |
| Alinhamento de tempos | `align.py` | Âncoras de 6 palavras → desvio local → deteção de anúncios e cortes |
| Fila de aquisição | `acquisition.py` | 4 estados separados + próxima ação; **um bom candidato sem ficheiro não é descartado** |
| Correção de rede | `net.py` | Os URLs `http://` (BBC e outros) falhavam por DNS: neste ambiente só o HTTPS passa pelo proxy. Agora tenta HTTPS primeiro e também nos redirecionamentos. **Recuperou o áudio da BBC e 3 dos 5 "feeds mortos" da Fase 1** (incluindo The Moth, 195 episódios). **Correção ao relatório da Fase 1:** esses feeds não estavam mortos. |

### Preparado, testado offline e à espera da chave 🟡

- **YouTube Data API:**
  - `search` (título, canal, convidado);
  - `channel_uploads` (canal oficial via `channels.list` + `playlistItems.list`);
  - `timestamp_comments` (`commentThreads.list`);
  - `chapters` (descrição);
  - dentro de `find_twin_v2`, o canal oficial entra como fonte de candidatos.
- Testado **só com respostas simuladas** (`test_offline.py` ✅). **Não está funcional sem a chave.** A pesquisa atual continua a ser a reserva por defeito (`YT_API_ENABLED` desligado).

### Parcialmente funcional 🟠

- **Gargalhadas dos anfitriões:** aparecem como `laughter_quiet` (31 no piloto), mas com muitos falsos positivos. Não as validei individualmente.
- **Mapeamento áudio → vídeo:** funciona com as duas transcrições (teste com dados reais + anúncio simulado: **erro 0 s**, salto de −60 s detetado). Falta a **transcrição do vídeo** para o usar em casos reais.
- **Twin para clips:** encontra clips oficiais do mesmo episódio (Louis Theroux, Armchair). Ainda não confirma que o clip **contém** o momento escolhido.

### Ainda não implementado ⛔

- Triagem semântica (por exemplo, o Claude a ler episódios inteiros em lote).
- Separação de oradores no Whisper.
- Obtenção automática de ficheiros de vídeo (não existe uma via legítima automática para o YouTube).
- Hot Ones e outros programas só de YouTube (precisam da API e de transcrições do vídeo).

---

## 2. Resultados quantitativos

| Métrica | Valor |
|---|---|
| Catálogo | **260 podcasts · 104 467 episódios · 195 vídeos** (era 235 / 90 071) |
| Sementes | 102 podcasts (68 + 34 novas fora da comédia) + 30 canais YT; **81 resolvidas** (21 bloqueadas por 403 do iTunes e por correspondências ambíguas) |
| **Piloto** | **40 episódios, 33 programas** · US 17 · GB 13 · AU 7 · CA 2 · IE 1 |
| Transcrições | **40/40**: **24 do editor** (17 novas em 10 s, 100%) + **16 Whisper** (12 novas, 2 só depois da correção de rede) |
| **Momentos detetados** | **283**: história 123 · gargalhada 75 · gargalhada baixa 31 · aplauso 26 · reação 14 · emocional 9 (era 1 827 antes do filtro estrito, em 562 episódios) · revelação 5 |
| **Momentos lidos pelo Claude** | ~110 (os 3 primeiros de cada episódio, mais o contexto alargado dos promissores) |
| **Avaliação** | **FORTE 5 · APROVÁVEL 1 · INVESTIGAR 8 · REJEITAR 26** |
| Candidatos por pilar | **P1: 6** (4 fortes, 1 aprovável, 1 investigar) · **P2: 3** (investigar) · **P3: 1** (investigar) · **P4: 4** (1 forte, 3 investigar) |
| Candidatos de géneros não-comédia | **3 de 14** (Mental Health, Performing Arts, Society & Culture), 1 deles FORTE |
| Falsos positivos | ~87% dos momentos lidos sem uso. Causas: conteúdo informativo com marcadores narrativos, conversa de bastidores, **semente errada** (The Overlap resolvido para outro podcast), **alucinação do Whisper** (Kill Tony), **bug de tempos corrigido** (ver §5) |
| Gémeo em vídeo (teste fixo de 24) | v1 15/24 → **v2 17/24 sem erros** (com 4 clips oficiais) |
| Gémeo nos 14 candidatos | **7 com vídeo** (6 em canais oficiais: JFL ×2, NOVA FM, Kill Tony, Jimmy Carr, SYSK; mais Snap Judgment) · 7 sem vídeo (fila com o motivo) |
| **Ficheiros de vídeo obtidos** | **0** (como esperado) |

### Tempos e recursos

| Operação | Medido |
|---|---|
| Transcrições do editor (17) | **10 s** no total |
| Whisper + análise de som, janela de 20 min | **média 499 s (8,3 min) por episódio**: download 8–40 s · Whisper 210–310 s · AST 200–270 s; 4 núcleos a ~100% |
| Total Whisper (12 + 2) | ~117 min |
| Download temporário por episódio | 28–275 MB (episódios de 3 h ocupam muito), **apagado logo a seguir** |
| Momentos por texto | < 0,2 s por episódio |
| Gémeo v2 | ~2,7 s por episódio (até 3 pesquisas + oEmbed) |
| Base de dados | **423 MB** (era 379 MB) |

---

## 3. Os melhores candidatos (exemplos reais)

> São candidatos, não clips aprovados para produção. Direitos: **DIREITOS POR VERIFICAR** em todos.
> Tempos aproximados ao segundo, segundo a transcrição.

### 🟢 FORTE: Ken Jeong, "The Hangover changed everything" (Just For Laughs)
- **País:** EUA, com marca JFL (Canadá) · stand-up · **Pilar 1**
- **Tempos:** 0:00–3:25 (~205 s)
- **Hook:** médico na Kaiser quando fez *Knocked Up*.
- **Payoff:** o pai: *"you bring great shame to Jung family"* → depois de *The Hangover*: *"we are so proud… of your tiny ding dong. The smaller the penis, the bigger the box office."*
- **Potencial:** arco completo e escalada; nome conhecido.
- **Grelha:** A3 Cu2 H3 Cl3 N3 P3 S3 Co2 F3 = **25/27**
- **Vídeo:** canal oficial JFL (Δ 1 s)
- **Limitações:** humor sexual leve; o clip já existe publicado pelo JFL.

### 🟢 FORTE: Efthimios Nasiopoulos, "peanut people" (CBC Laugh Out Loud)
- **País:** 🇨🇦 Canadá · stand-up · **Pilar 1**
- **Tempos:** 4:55–7:00 (~125 s), com continuação até 10:30
- **Hook:** *"Can I also grab a bag of peanuts?"*, e o comissário de bordo perde a cabeça.
- **Payoff:** *"The only thing you can say worse than bomb on a plane is peanut… well, just the peanut people"*, com callback do "peanut kid" que tinha de mudar de escola.
- **Grelha:** A3 Cu2 H3 Cl3 N3 P3 S3 Co3 F2 = **25/27**
- **Vídeo:** não encontrado (fila: procurar no canal da CBC com a API)
- **Limitações:** humor sobre alergias, que pode gerar comentários negativos.

### 🟢 FORTE: Jimmy Carr: Crowd Work, "Cranes!" (Tamworth)
- **País:** 🇬🇧 · crowd work · **Pilar 1**
- **Tempos:** 9:35–11:35
- **Payoff:** *"Cranes!… Does he work in BDSM?"*, e também *"Have you considered becoming a stripper? The bar is pretty low in this town"* (0:55).
- **Grelha:** **24/27**
- **Vídeo:** oficial (Δ 19 s)
- **Limitações:** Jimmy Carr já usado na R1, por isso convém espaçar.

### 🟢 FORTE: Kill Tony #360 (Des Moines)
- **País:** 🇺🇸 · stand-up + roast · **Pilar 1**
- **Tempos:** 17:35–19:35
- **Hook:** *"She said: I wipe, fold, and then wipe again."*
- **Payoff:** *"I was so disgusted… I spit in her face. And that's how I met my wife."* Depois o roast: *"he looks like the lesbian Statue of Liberty… the Chewbacca of softball players."*
- **Grelha:** **23/27**
- **Vídeo:** oficial (Δ −42 s)
- **Limitações:** linguagem; formato roast (permitido pela política de 28/11 quando o alvo é o comediante).
- **Nota:** **a pesquisa normal no YouTube dificilmente o encontraria**: está enterrado num episódio de ~2 h.

### 🟢 FORTE: The Imperfects, "Imposter Syndrome" (podcast de saúde mental, não é comédia)
- **País:** 🇦🇺 · conversa · **Pilar 4**
- **Tempos:** 39:46–41:30 (~104 s)
- **Hook:** *"Burnout? For me it was a very sore anus."*
- **Payoff:** a professora cai de joelhos à frente da turma. O diagnóstico é *proctalgia fugax*, e os anfitriões não conseguem parar de rir (*"Why is that word so funny?"*).
- **Grelha:** **23/27**
- **Vídeo:** não encontrado (fila: só áudio, ou procurar no canal oficial)
- **Nota:** **o exemplo mais claro de "a categoria do programa não determina a qualidade do momento".** É o tipo de momento que a pesquisa tradicional não encontraria.

### 🟡 APROVÁVEL: Jo Sunday, "Get home safe" (Just For Laughs)
- **Pilar 1** · 0:45–2:10
- **Payoff:** *"what I hear is: hey listen slut, you're going to need a lot of luck… Fight in your miniskirt, fight."*
- **Grelha:** **22/27**
- **Vídeo:** oficial (Δ 1 s)
- **Limitações:** palavra repetida (bip opcional).

### 🔵 INVESTIGAR (8)

| Candidato | Pilar | Nota |
|---|---|---|
| *Snap Judgment*, "Genghis Khan" | 4 | Miúda de 12 anos contra um vizinho de 17; tensão e reviravolta. Vídeo encontrado. |
| *Stuff You Should Know*, Chester Weger | 4 | Confissão "alimentada" pela polícia. Vídeo oficial. |
| *Fitzy, Wippa & Kate* | 4/2 | Ouvinte: a colega expulsa de casa pela mãe, que ficou com o namorado. Vídeo NOVA FM. |
| *Friday Night Comedy* (BBC) | 1 | Punchline dos "perv glasses". Só áudio; atualidade. |
| *Parenting Hell* | 2 | O circo. Falta ouvir o payoff. |
| *2 Johnnies* (IE) | 2 | Motorista desvia o autocarro por causa dos hurleys. Sem vídeo. |
| *Conan*, Hans & Franz | 3 | Precisa de contexto. Vídeo do Ep. 1 não encontrado. |
| *Will & Woody* MINI | 2 | Primeiro beijo. Falta o fim. |

### 🔴 Rejeitados por prudência (exemplos)

- Uma alegação grave de assédio sobre uma pessoa identificável (*Dear Chelsea*).
- Piadas com violência sexual (*Derek Chisora*, no podcast de Paul Chowdhry).

---

## 4. Avaliação da qualidade editorial

- **O que funcionou:**
  - **Stand-up e crowd work com público:** a deteção de gargalhadas acerta (4 dos 5 fortes).
  - **Feeds que publicam segmentos já cortados pelo produtor:** clips do JFL, MINIs do Will & Woody, segmentos da Fitzy & Wippa. Estes têm uma taxa de acerto muito maior do que episódios de 2–3 h.
- **O que não funcionou:**
  - Janelas de 20 min de **episódios longos de conversa** (Joe Rogan, Theo Von, New Heights, Rest Is Football, Diary of a CEO): quase nada. O momento bom pode estar noutra parte do episódio.
  - **Detetor "história":** confunde narrativa com interesse (explicações, logística).
- **O que isto quer dizer:** para os Pilares 2, 3 e 4 a localização tem de vir de **outros sinais antes de transcrever**:
  - capítulos;
  - comentários com tempos (precisam da API);
  - títulos dos clips oficiais publicados pelos próprios programas;
  - transcrição do episódio inteiro só quando o título promete.

---

## 5. Problemas encontrados (e o que foi corrigido)

| Problema | Impacto | Estado |
|---|---|---|
| **Tempos da curva de som sem o desvio da janela** (+180 s): os excertos de gargalhada apareciam 3 min adiantados | Revisões iniciais erradas | ✅ Corrigido (`offset_s`), curvas guardadas deslocadas uma vez, momentos reanalisados e revistos |
| **Alucinação do Whisper** em música ("I said no one" × 11) | Falsa "história" no Kill Tony | ✅ Filtro de repetições |
| **iTunes 403** em rajada | 21 sementes por resolver | 🟡 Pausas de 3–12 s, resolução incremental |
| **Semente errada** (The Overlap → podcast de política) | 2 episódios perdidos | 🟡 Exige `artist` em nomes ambíguos; falta rever as outras correspondências |
| **HTTP sem proxy** (BBC, feeds antigos) | 2 episódios falhados e 5 feeds "mortos" | ✅ HTTPS primeiro e nos redirecionamentos; 3 feeds recuperados |
| **Gémeo:** canal errado (jackfrags), rubrica lida como convidado, Ep. 1 confundido com Ep. 4 | Falsos positivos | ✅ Regras de canal, série, convidado e número; precisão primeiro |
| **Emocional** com 1 827 marcações (termos banais) | Ruído | ✅ Lista estrita (9 no piloto) |
| **Hot Ones** sem feed | Não testável | ⛔ Depende da API e das transcrições do vídeo |

---

## 6. Antes de escalar (alterações necessárias)

1. **Prioridade por segmentos curtos:** alimentar primeiro a fila com feeds de clips e segmentos (JFL, MINIs, segmentos de rádio). Só depois episódios longos.
2. **YouTube API ativa:** permite capítulos, comentários com tempos e canais oficiais, para saber **onde** transcrever.
3. **Transcrição completa só com sinal.** Episódio inteiro só quando há título forte, capítulo, comentário com tempo ou convidado relevante. Custo: ~25 min de CPU por hora de áudio.
4. **Triagem de leitura pelo Claude em lote** (resumos de 2–3 linhas por janela antes da avaliação completa). É a etapa que mais melhora a precisão.
5. **Rever as correspondências das sementes** (há pelo menos 1 errada).
6. **Avaliar o ficheiro de vídeo pela via autorizada** para os candidatos fortes (decisão tua).

---

## 7. YouTube Data API: estado

- **Código pronto:** pesquisa (título, canal, convidado), canal oficial (uploads), detalhes, capítulos, comentários com tempos, gémeo v2 com o canal oficial como fonte, registo e limites de quota (`tools/yt_api`).
- **Testado:** só com respostas simuladas ✅. **Sem a chave não está funcional**, e não o considero funcional.
- **Para ativar** (passos no `tools/discovery/mdcat/README.md`):
  1. Crias o projeto e a chave restrita à YouTube Data API v3.
  2. Guardas a chave pelo formulário seguro do ambiente (`X-Goog-Api-Key`, `www.googleapis.com`), aberto por mim só com a tua aprovação.
  3. `YT_API_ENABLED=1`.
  4. Teste de 2 pesquisas.
  5. Comparação com a reserva.
- **Quota oficial:**
  - `search.list`: 100 chamadas/dia num limite próprio, a 1 unidade cada;
  - `videos.list`, `channels.list`, `playlistItems.list` e `commentThreads.list`: 1 unidade cada, de 10 000/dia.

---

## 8. Próximos passos recomendados (aguardam aprovação)

1. **Aprovar a chave da API** (é o passo que mais desbloqueia a Fase 3).
2. **Piloto 2, mais pequeno e dirigido:** ~30 segmentos curtos (feeds de clips) + 10 episódios longos com capítulos ou comentários, depois da API. Objetivo: subir de ~15% para ≥ 30% de episódios com candidato forte.
3. **Decidir a via de ficheiro** para os 6 candidatos fortes ou aprováveis (ex.: pedido ao JFL / CBC, que estão na lista de contactos).
4. **Só depois:** agendamento e integração (não pedidos agora).

Aguardo a tua aprovação antes de qualquer fase adicional, agendamento, integração ou produção.
