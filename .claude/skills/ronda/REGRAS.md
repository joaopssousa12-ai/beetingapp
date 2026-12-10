# MIC DROP: regras aprovadas e protocolo de conflitos

Este é o ficheiro de regras partilhado pelas 6 skills (ronda, descoberta, edicao, capas, semana, estudo-virais). Cada skill o lê **antes** de executar.

**Natureza do ficheiro:**
- É um **índice consolidado**: cada regra indica a fonte de onde vem. Não cria regras novas.
- Quando uma fonte e este índice divergirem, **prevalece a fonte** e assinala-se a divergência.
- **Alterar uma regra editorial só com autorização explícita do utilizador.** Depois de autorizada, regista-se aqui com data, na secção 3.

Consolidado a 10-12-2026 a partir de:
- `MIC_DROP_DIRETRIZES.md` (versão final, 05-12-2026);
- `tools/growth/LEARNINGS.md`;
- `tools/discovery/autopilot/series.json`;
- `MIC_DROP_RIGHTS_REGISTRY.md`;
- `MIC_DROP_EDITORIAL_STRATEGY_UPDATE_2026-11-28.md`;
- `MIC_DROP_IMPLEMENTATION_DECISIONS.md`;
- os relatórios das Rondas 10–13;
- as decisões do utilizador registadas na secção 3.

---

## 1. Ordem de prioridade (da mais alta para a mais baixa)

| Nível | O quê | Onde |
|---|---|---|
| **N0** | Limites de segurança: valem sempre, em qualquer tarefa | Secção 2 |
| **N1** | Decisões explícitas do utilizador, datadas | Secção 3 |
| **N2** | Diretrizes editoriais de 05-12-2026 | `MIC_DROP_DIRETRIZES.md` |
| **N3** | Regras aprovadas no LEARNINGS e decisões do `series.json` | `tools/growth/LEARNINGS.md` ("Regras de produção aprovadas", "Diretrizes finais"), `series.json` (`_doc`) |
| **N4** | Documentos anteriores, só onde não contradizem N1–N3 | Strategy Update 28-11, Playbook v1.0, Master Brief v2.0, Implementation Decisions |
| **N5** | Dados `[CONFIRMADO]`: orientam escolhas dentro das regras, **não mudam regras** | LEARNINGS, relatórios semanais |
| **N6** | `[HIPÓTESE]`, `[TESTE]`, sugestões dos relatórios e propostas do Claude: **nunca se sobrepõem a N0–N5** | Relatórios, conversa |

## 1.1 Protocolo de conflitos (obrigatório)

Quando duas instruções entram em conflito:

1. **Identificar:** citar as duas instruções, com a fonte (ficheiro e secção, ou a data da decisão).
2. **Classificar:** atribuir o nível (N0–N6) a cada uma.
3. **Resolver:**
   - **Níveis diferentes:** seguir a de **nível mais alto**.
   - **Mesmo nível:** se a mais recente trata **explicitamente** o mesmo ponto, segue-se a mais recente. Caso contrário, **não decidir**: parar esse ponto e perguntar ao utilizador. O resto da tarefa continua.
4. **Não inventar:** nunca criar uma terceira solução, um compromisso ou uma regra nova para resolver o conflito.
5. **Reportar:** na entrega, numa secção curta "Conflitos encontrados", indicar o conflito, a regra seguida e porquê.

**Hipóteses e dados:** uma hipótese ou um dado nunca derruba uma regra. Quando os dados contrariam uma regra aprovada, segue-se a regra e propõe-se a alteração ao utilizador, separada da entrega.

---

## 2. N0: limites de segurança (sempre)

*Fontes: Diretrizes §9 e instruções do utilizador.*

- **Publicação:** não publicar nem agendar nada. A publicação é manual.
- **Ferramentas:** não comprar ferramentas nem planos (OpusClip incluído) e não gastar créditos pagos sem aprovação.
- **Conteúdo aprovado:** não alterar clips, capas ou documentos aprovados sem autorização.
- **Estrutura e marca:** não fazer alterações estruturais nem criar tarefas automáticas. Não alterar a bio, o nome nem a identidade visual.
- **Recolha de dados:** nada de scraping, yt-dlp ou outra circunvenção.
- **Segredos:** nunca expor segredos. A chave da YouTube API é injetada pelo proxy: correr com `env -u YT_API_KEY`.
- **TikTok Social MCP:** só leitura. Nunca chamar ferramentas de escrita, comentário ou publicação.
- **Voz:** sem narração e sem voz de IA (decisão definitiva de 01-12, reafirmada a 10-12).
- **Crime:** não glorificar e nunca incluir instruções operacionais.
- **Privacidade:** não pôr dados pessoais do utilizador em pedidos a serviços externos.

---

## 3. N1: decisões do utilizador (datadas)

### 3.1 Categorias e séries
- **[05-12] Três categorias oficiais**, que se mantêm:
  - **1** Podcasts & Entertainment;
  - **2** Street Interviews & Public Entertainment;
  - **3** Interesting & Unbelievable Stories.
  - Detalhe nas Diretrizes §1.
- **[10-12] Quatro séries prioritárias** como **camada editorial adicional** sobre as categorias. Não substituem categorias.

  | Série | Categoria(s) |
  |---|---|
  | SEPARATED & REUNITED | 3 |
  | SCAM STORIES | 3/1 |
  | TV LEGENDS | 1/3 |
  | MONEY TWISTS | 3/1 |

  Estão definidas no `series.json` com `status: active`.
- **[10-12] Séries antigas:** as 17 do `series.json` continuam disponíveis, em segundo plano. Executam-se primeiro as 4 novas.
- **[10-12] Público:** o público real tem 45+ anos (83%), maioritariamente britânico e feminino. Pedido de 09-12: "conteúdo a dar target nessas idades (40-50)".

### 3.2 Pedidos e composição dos lotes
- **[05-12] Pedido de clips sem detalhe** = lote com as 3 categorias e **pelo menos uma street interview (Categoria 2)**. Fonte: LEARNINGS, "Regra do utilizador".
- **[05-12] "Histórias"** = histórias cativantes e interessantes. Não têm de ser sombrias nem divertidas.
- **[R16, 08-12] Categoria 1 diversa:** podcasts, talk shows, programas da manhã e YouTubers. Graham Norton só ocasionalmente. Não depender da LADbible nem de uma só fonte.
- **[05-12] Volume:** manter o volume atual de produção e de publicação (Diretrizes §2, LEARNINGS). **[10-12]** Preservar o pipeline e o volume atual.

### 3.3 Fontes
- **[R16] Rejeitar:** fontes verticais, com legendas gravadas ou de baixa resolução. Procurar o original horizontal em HD.
- **360p:** só como último recurso (Diretrizes §6).

### 3.4 Duração e partes
- **[09-12] Nunca cortar o essencial da história.** "As pessoas não entendem assim."
- **[09-12 e 10-12] Partes:** quando a história precisa, faz-se Parte 1/2 em vez de cortar.
  - [09-12] Num caso concreto, 3 partes foram consideradas demasiado.
  - Ver o conflito C2 na secção 5.
- **[10-12] 60–75 s é uma hipótese de edição, não uma obrigação.**

### 3.5 Hook e entrega
- **[05-12] Hook:** frase curta retirada da própria história, no campo `hook` existente. Sem elementos novos no vídeo.
- **[R14–R16] Formato de entrega por clip:**
  - nome e categoria;
  - pessoa e fonte original;
  - link;
  - ficheiro;
  - duração;
  - hook;
  - **caption EN pronta a publicar**;
  - estado do QC;
  - direitos: confirmado, "DIREITOS POR VERIFICAR" ou próprio.

  As captions vão na mesma mensagem que os vídeos, sem relatório estratégico. A resposta é em português europeu e as captions em inglês.

### 3.6 Capas
- **[09-12 e 10-12]**
  - Enquadramento de **meio corpo**, sem close-ups e sem desfocagem.
  - **Cor natural, sem dominante amarela.**
  - Manter o estilo v2 aprovado: cores, fontes, tamanho e posição do texto.
  - **Verificar a imagem em tamanho real e na grelha do perfil.**

### 3.7 Em espera ou em decisão (não executar sem nova autorização)
- **[10-12] LIVE:** em stand-by.
- **[10-12] Nome e bio:** mudança em análise. Nada se altera sem autorização.
- **[10-12] YouTube e Facebook:** "talvez". Não publicar nem preparar contas sem decisão.

---

## 4. Resumo operacional por área (com fonte)

| Área | Regra | Fonte | Nível |
|---|---|---|---|
| Categorias | 3 oficiais, flexíveis; a Categoria 3 com prioridade clara, **sem quotas** | Diretrizes §1–2 | N2 |
| Descoberta | As fontes são ponto de partida, nunca limite. Procurar fontes novas e diversidade. Evitar compilações e shorts verticais com legendas e logótipo | Diretrizes §3 | N2 |
| Temas | Alternar temas. Nunca uma sequência só de crime, prisão ou sobrevivência | Diretrizes §4 | N2 |
| Produção | Pedido → pesquisar → descobrir → selecionar (abrir no acontecimento) → verificar a qualidade → produzir → QC, capa e caption. Entregar clips, não listas de ideias | Diretrizes §5 | N2 |
| Abertura | Abrir no acontecimento ou na tensão. Os Originals nunca abrem com cartão | LEARNINGS R12 | N5/N3 |
| Direitos | Sem evidência documental, o estado é sempre **DIREITOS POR VERIFICAR** | Rights Registry; Diretrizes §6 | N2 |
| Capas | Estilo v2 (`cover2.py` com `v=2`). Nitidez inegociável. Verificar a pessoa no frame. Evitar lower thirds da fonte. Texto curto | Diretrizes §7 + N1 3.6 | N1/N2 |
| Análise | Métricas por categoria, fonte, formato e clip. Ler às 24 h, 48 h, 72 h e 7 dias. Dados em falta = **[PENDENTE]**, nunca zero. Amostras pequenas não dão conclusões | Diretrizes §8; LEARNINGS | N2 |
| Content Rewards | Não aderir a campanhas sem aprovação explícita, campanha a campanha | Implementation Decisions §5 | N4 |

---

## 5. Conflitos conhecidos entre fontes (identificados a 10-12-2026)

Cada linha segue o protocolo 1.1. **"Pergunta pendente"** quer dizer que não se decide sem o utilizador.

| # | Conflito | Fontes | Resolução aplicada |
|---|---|---|---|
| C1 | **Duração.** Strategy 28-11: histórias 60–120 s; 150–210 s excecional. Conversa de 09-12: 60–75 s | N4 vs N1 | **N1 [10-12]:** 60–75 s é hipótese, não obrigação. Mantém-se o princípio "duração mínima que preserva o contexto e o payoff" (N4, sem contradição) e "nunca cortar o essencial" (N1) |
| C2 | **Número de partes.** Diretrizes §5: "Partes 1/2/3 quando a história o pede". 09-12: "3 partes parece-me demasiado" (caso concreto); 10-12: "qualquer coisa fazemos duas parts" | N2 vs N1 | **Parte 1/2 por defeito (N1).** Se uma história parecer precisar de 3 partes: **pergunta pendente** ao utilizador antes de produzir. Não se decide sozinho |
| C3 | **Enquadramento da capa.** LEARNINGS: o v2 "aumenta a pessoa (z 0,86)". Diretrizes §7: "plano médio-próximo como primeira escolha". 10-12: "meio corpo, sem close-ups" | N3/N2 vs N1 | **N1: meio corpo.** O valor por defeito do script não muda (pipeline preservado). A skill `capas` define `z`/`y0` por capa |
| C4 | **Cor da capa.** v2: realce suave (autocontrast + cor +6%). 10-12: "cor natural, sem dominante amarela" | N3 vs N1 | **N1.** Usar os parâmetros **opcionais** `ac: "lum"` e `cool`/`sat`, desligados por defeito. As capas antigas não são afetadas. Ver a skill `capas` |
| C5 | **Pilares.** Strategy 28-11: 4 pilares 30/30/20/20. Diretrizes 05-12: 3 categorias, sem quotas | N4 vs N2/N1 | **N2/N1:** 3 categorias, sem quotas. As séries antigas do `series.json` usam a numeração antiga (`pillars` 1–4); as 4 séries novas usam `categories` 1–3 |
| C6 | **Narração.** Ronda 9: Originals com voz TTS (Kokoro). `series.json` 01-12 e N1 10-12: sem narração nem voz de IA | N4 vs N0 | **N0:** sem narração nem voz de IA. Originals fora de âmbito (LEARNINGS) |
| C7 | **Bio e nome.** Diretrizes §9: não alterar. Conversa de 10-12: mudança de nome em estudo | N2 vs proposta N6 | **N2:** nada muda sem autorização explícita |
| C8 | **Street interview obrigatória** (N1 05-12) vs dados: o conteúdo de rua jovem rende pouco com o público 45+ | N1 vs N5 | **N1:** manter ≥1 street interview por lote sem detalhe. Os dados servem para escolher **qual** (rua adequada a 45+), não para a retirar. Substituir por "vox-pop de estúdio" (como na R17_06) **não** cumpre a regra: assinalar como conflito e perguntar |
| C9 | **Volume.** Proposta do Claude de 10-12 ("1–2 publicações por dia") vs N1/N2: manter o volume atual | N6 vs N1/N2 | **N1/N2:** volume atual. A proposta fica como sugestão não aprovada |
| C10 | **Thumbnails, "uma cara clara pesa mais"** (pesquisa, orientação) vs meio corpo (N1) | N6/N2 orientação vs N1 | **N1:** meio corpo, com a cara nítida e legível dentro do enquadramento |

**Divergência de infraestrutura (não é editorial):** o pipeline de produção (`prod/prod.py`, `tools/cover2*.py`, `r13/*.py`, `r14test/w.py`, `brand/`) vive no **scratchpad da sessão**, não no repositório. Se não existir, as skills **param e reportam**. Não o reconstroem nem o movem sem autorização.
