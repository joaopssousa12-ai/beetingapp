# MIC DROP: regras aprovadas e protocolo de conflitos

Este é o ficheiro de regras partilhado pelas 6 skills (ronda, descoberta, edicao, capas, semana, estudo-virais). Cada skill o lê **antes** de executar.

**Natureza do ficheiro:**
- É um **índice consolidado**: cada regra indica a fonte de onde vem. Não cria regras novas.
- Quando uma fonte e este índice divergirem, **prevalece a fonte** e assinala-se a divergência. Exceção: as decisões N1 datadas da secção 3, que estão acima de todas as fontes N2–N6.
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

- **Publicação:** ~~não publicar nem agendar nada~~ → desde 19-12 o Maestro **agenda e publica no TikTok via vidIQ** (aprovado pelo utilizador), na janela 19:00–00:00 Luxemburgo. (atualizado 19-12: ver REGRAS «Atualização 19-12»)
- **Ferramentas:** não comprar ferramentas nem planos (OpusClip incluído) e não gastar créditos pagos sem aprovação.
- **Conteúdo aprovado:** não alterar clips, capas ou documentos aprovados sem autorização.
- **Estrutura e marca:** não fazer alterações estruturais sem aprovação. Tarefas automáticas: as da tabela de OBJETIVOS.md estão aprovadas (19-12).  Não alterar a bio, o nome nem a identidade visual.
- **Recolha de dados:** nada de scraping, yt-dlp ou outra circunvenção.
- **Segredos:** nunca expor segredos. A chave da YouTube API é injetada pelo proxy: correr com `env -u YT_API_KEY`.
- **TikTok Social MCP:** leitura livre. Nunca publicar, agendar, apagar, mudar visibilidade ou autorizações de anúncios. **Exceção aprovada a 13-12 (utilizador): responder a comentários e fixar comentários nos nossos vídeos**, mas só depois de o utilizador aprovar o texto exato de cada resposta (pode aprovar várias de uma vez). Nunca responder sem esse "sim"; nunca comentar em vídeos de outras contas.
- **Voz:** nos **clips** de terceiros, sem narração nem voz de IA. Nos **originais** (histórias contadas por nós), voz 14a (Kokoro `am_echo`, 1.3×) com rótulo de IA, aprovada a 19-12. (atualizado 19-12: ver REGRAS «Atualização 19-12»)
- **Crime:** não glorificar e nunca incluir instruções operacionais.
- **Privacidade:** não pôr dados pessoais do utilizador em pedidos a serviços externos.

---

## 3. N1: decisões do utilizador (datadas)

### 3.0 Posicionamento e direção editorial [N1, 10-12, 5.ª decisão]

- **O que é o Mic Drop:** sobretudo uma página de **entretenimento** baseada em **histórias extraordinárias e momentos cativantes**. O denominador comum é **uma boa história ou um momento verdadeiramente interessante**: algo que deixe as pessoas curiosas, surpreendidas, a rir, emocionadas ou com vontade de saber o que aconteceu a seguir.
- **Não somos** uma página exclusivamente de crime, podcasts, celebridades ou comédia.
- **Variedade de géneros (lista aberta):** emoção, reencontros e experiências humanas; histórias engraçadas, absurdas e inesperadas; celebridades, experiências pessoais e bastidores; pessoas comuns com histórias extraordinárias; sobrevivência, aventuras e acontecimentos improváveis; coincidências e descobertas; dinheiro, heranças, lotarias e reviravoltas financeiras; burlas, fraudes, crimes e mistérios; história e acontecimentos extraordinários; momentos de podcasts, talk shows e entrevistas; street interviews e interações com desconhecidos. **Histórias leves e engraçadas são tão bem-vindas como as dramáticas.**
- **Aprender com os nossos vencedores:** Phil Collins (história pessoal surpreendente, revelação progressiva), Vinnie Jones (história extraordinária de uma pessoa conhecida), bombeiro/esquiador desaparecido (sobrevivência) e outros que os dados da `semana` identifiquem. Procurar histórias **novas** com características narrativas semelhantes (acontecimento difícil de acreditar, experiência pessoal extraordinária, famoso com história pouco conhecida, pessoa comum com experiência surpreendente, revelação ou reviravolta, tensão forte, hook que desperta curiosidade, desfecho que recompensa). **Não copiar os mesmos temas ou fontes.** Distinguir padrões comprovados de hipóteses (etiquetas de 3.8).
- **Orientação de pesquisa 70/30:** ~70% da exploração em histórias próximas dos padrões vencedores, ~30% em temas, formatos e fontes novos. **É uma orientação de pesquisa, não uma quota de publicação:** a qualidade decide sempre o que entra.
- **Fontes diversas:** podcasts e entrevistas; talk shows UK e US; programas de TV; documentários; entrevistas de rua; YouTubers e criadores; histórias de pessoas comuns; arquivos e acontecimentos históricos; outras fontes relevantes. Evitar dependência de um único programa, apresentador, criador ou canal. Preferência por conteúdo relevante para o Reino Unido e os EUA, sem excluir histórias internacionais.
- **Mic Drop Originals:** a descoberta (clips de terceiros) continua a ser o **motor principal**. Em paralelo, desenvolvem-se **progressivamente** formatos próprios (TOP 5, WHO WINS?, THE MIC DROP LIST, RANKED), **com testes próprios e sem complicar a produção atual**. Primeiro consolida-se a descoberta. Os Originals têm de acrescentar valor editorial genuíno (não são compilações de clips de terceiros), **sem narração nem voz de IA (N0)** e sem abrir com cartão (LEARNINGS R12). Não entram nas rondas por defeito: só quando o utilizador pedir ou aprovar um conceito (`series.json`, `originals_rules.process`: apresentar 2–3 conceitos antes de produzir). Ver C15 e C16.

### 3.1 Categorias oficiais e categorias de histórias
- **[05-12] Três categorias oficiais**, que se mantêm:
  - **1** Podcasts & Entertainment;
  - **2** Street Interviews & Public Entertainment;
  - **3** Interesting & Unbelievable Stories.
  - Detalhe nas Diretrizes §1.
- **[10-12, revisto pela 5.ª decisão de 10-12] Quatro categorias de histórias**, que são **instrumentos de organização e descoberta**, não séries de publicação:
  - **sem quotas** e sem obrigação de preencher nenhuma;
  - **não limitam a pesquisa:** uma história pode pertencer a **várias** ou a **nenhuma**. Não forçar classificações;
  - não substituem as categorias oficiais.

  | Categoria de história | Categoria(s) oficial(is) habitual(is) |
  |---|---|
  | SEPARATED & REUNITED | 3 |
  | SCAM STORIES | 3/1 |
  | TV LEGENDS | 1/3 |
  | MONEY TWISTS | 3/1 |

  Estão definidas no `series.json` com `status: active` (o ficheiro mantém o nome técnico "series"). Ver C17.
- **[10-12] Séries antigas:** as 17 restantes do `series.json` ficam em segundo plano, como ideias de rótulo ou de formato. Nenhuma tem prioridade de execução.
- **[10-12, 2.ª decisão, clarificada] Público:** os dados demográficos são **informação e hipótese (N5/N6), não regra editorial**.
  - Dados de 10-12: 83% com 45+, maioritariamente britânico e feminino.
  - **Dar alguma preferência** a histórias que possam interessar ao público mais maduro que temos hoje.
  - **Orientação de público [N1, 10-12, 4.ª decisão]:** pelo menos **50% dos clips de cada ronda com "40+ appeal"**, isto é, histórias com potencial de interesse para espectadores com 40 ou mais anos. Conta o público a quem a história pode interessar, não a idade de quem aparece no vídeo. É um **objetivo, não uma quota**: nunca se escolhe uma história inferior para chegar aos 50%. Cada clip é classificado como **40+ appeal**, **Broad appeal** ou **Younger appeal**. Histórias com potencial para públicos mais jovens continuam bem-vindas; a página não passa a ser exclusivamente para um público mais velho. Se não houver histórias fortes suficientes para os 50%, entrega-se assim mesmo e diz-se porquê.
  - **Os 45+ não são requisito nem limite. Não excluir histórias com potencial para públicos mais jovens.** O objetivo é encontrar histórias com potencial de retenção e crescimento.
  - Substitui a leitura do pedido de 09-12 ("conteúdo a dar target nessas idades") como regra. Ver C11.
- **[10-12] As três categorias oficiais mantêm-se, mas são apenas classificações.** A qualidade da história é o que determina o que se produz.

### 3.2 Pedidos e composição dos lotes
- **[10-12, 2.ª decisão, clarificada] Composição dos lotes:**
  - **A prioridade editorial é encontrar histórias genuinamente interessantes.** Se houver 5 histórias excelentes, produzem-se 5 histórias.
  - **Street Interviews (2) e Podcasts & Entertainment (1) são categorias secundárias.** Só entram quando há momentos genuinamente fortes. Esses momentos fazem parte da variedade desejada (3.0): a qualidade decide, sem quotas em nenhum sentido.
  - **Não existem quotas mínimas por categoria** e não há obrigação de entrevistas de rua por ronda.
  - Substitui a regra de 05-12 do LEARNINGS ("pelo menos uma street interview"), que está marcada lá como substituída. Ver C8.
- **[05-12] "Histórias"** = histórias cativantes e interessantes. Não têm de ser sombrias nem divertidas.
- **[R16, 08-12] Categoria 1 diversa:** podcasts, talk shows, programas da manhã e YouTubers. Graham Norton só ocasionalmente. Não depender da LADbible nem de uma só fonte.
- **[05-12] Volume:** manter o volume atual de produção e de publicação (Diretrizes §2, LEARNINGS). **[10-12]** Preservar o pipeline e o volume atual.
- **[10-12, 3.ª decisão] Lotes:** o número pedido é um **máximo, não uma obrigação**. Se o pedido for de 6 clips e só 5 histórias cumprirem os critérios de qualidade, entregam-se **5**. **Nunca se escolhe uma história mais fraca para completar o lote.** Na entrega, dizer quantos se pediram e porque saíram menos. Ver C13.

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
- **[10-12] Nome:** mudança em análise. Nada se altera sem autorização.

### 3.7.1 Decisões de 10-12 sobre o plano 20k [N1, 6.ª decisão]
- **Bio aprovada:** "Real stories that sound made up 🎤 / Unbelievable · Funny · Unforgettable". Quem a muda é o utilizador.
- **Volume:** mantém-se o volume atual do utilizador (5–6 clips publicados por dia). Prioridade às histórias mais fortes; o número pedido continua a ser um máximo (C13).
- **YouTube Shorts aprovado:** os mesmos clips também vão para o YouTube Shorts; a publicação é do utilizador. Facebook continua em "talvez".
- **vidIQ:** os 20 créditos foram aprovados e gastos no estudo de virais de 10-12. Novos gastos continuam a precisar de aprovação.
- **Análise recorrente aprovada:** uma tarefa agendada semanal (segunda-feira) corre a `semana` e, de 4 em 4 semanas, a `estudo-virais` só com ferramentas grátis. É a única tarefa automática autorizada (C19). Nunca publica nem agenda vídeos.
- **Divisão de trabalho:** "tratas de tudo e eu só publico": a descoberta, a edição, as capas, a análise e o plano são meus; a publicação é sempre do utilizador.
- **[10-12, 7.ª decisão] Teste "AI Stories":** o utilizador autorizou voz e vídeo de IA para um teste de 3 clips de histórias (guiões em `ai_stories/`). Regras do teste: histórias verdadeiras e verificáveis; sem rostos realistas de pessoas reais (estilo ilustrado); rótulo de conteúdo IA ativado no TikTok; nada de subscrições ou créditos sem aprovação. Os clips reais continuam sem narração (C20).
- **[10-12] Voz padrão dos "AI Stories": 14a** (Kokoro `am_echo`, pronúncia britânica `en-gb`, velocidade **1.3**, atualizado a 11-12; antes 1.1). Usar sempre esta voz primeiro; outra só se o utilizador pedir. Amostras em `ai_stories/vozes*/`.

---

### 3.8 Ciclo de aprendizagem contínua [N1, 10-12]

O Mic Drop aprende com os resultados e melhora a cada ronda. **A prioridade absoluta mantém-se:** encontrar e produzir histórias genuinamente interessantes. Um teste nunca justifica escolher uma história mais fraca.

**O ciclo:**
1. **Medir** (`semana`): resultados dos nossos clips.
2. **Estudar** (`estudo-virais`): o que os clips virais relevantes nos ensinam.
3. **Registar** no `tools/growth/LEARNINGS.md`.
4. **Aplicar e testar** na ronda seguinte (`ronda` → `descoberta`, `edicao`, `capas`).
5. **Medir de novo**, comparar, manter o que funciona e reavaliar o que deixou de funcionar.

**Memória do sistema:** `tools/growth/LEARNINGS.md`, secção "Ciclo de aprendizagem". As skills leem-na antes de cada ronda.
- **"Aplicar na próxima ronda":** aprendizagens em vigor, curtas, cada uma com etiqueta e evidência.
- **"Registo de experiências":** cada teste, com o clip, a variante e o resultado.
- **"Padrões de virais":** o que o estudo de virais ensinou.

**Etiquetas de evidência (obrigatórias em cada aprendizagem):**

| Etiqueta | Quando se usa |
|---|---|
| **[CONFIRMADO]** | Padrão visto em **≥2 leituras independentes** (semanas ou lotes diferentes), com **n ≥5 clips por grupo** e a mesma direção. Ou um teste que isolou a variável. Também factos verificados (ex.: dados de uma fonte) |
| **[HIPÓTESE]** | Padrão observado uma vez, ou ideia vinda dos virais, ainda não testada |
| **[TESTE]** | Em teste: tem um ID (T#), uma variável, um grupo de teste e um de comparação |
| **[PENDENTE]** | Faltam dados, ou a amostra ainda é pequena para ler (vídeos com <7 dias, n <5) |

**Regras de evidência:**
- **Amostras pequenas** não dão conclusões definitivas. Um viral isolado é um caso, não um padrão.
- **Correlação não é causalidade.** Registar os fatores que confundem a leitura (nome famoso, tema, hora, dia, duração, capa) e não atribuir o resultado a uma só variável sem teste.
- **Ler aos 7 dias**, com a evolução às 24, 48 e 72 h. Não julgar pelas primeiras horas.
- **Usar a mediana** e a taxa de acerto (% de clips acima de X views), não só médias. Os virais distorcem as médias.

**Estado de cada aprendizagem [N1, 10-12, 3.ª decisão]:**
- **Ativa:** está em vigor em "Aplicar na próxima ronda".
- **Ultrapassada:** foi substituída por uma aprendizagem melhor ou já não se aplica (mudou o contexto, o formato ou o público). Passa para o "Histórico", com a data e o motivo.
- **Rejeitada:** um teste mostrou que não funciona. Passa para o "Histórico", com o teste e os números.
- Nada se apaga: o histórico evita repetir erros.

**Sustentabilidade do ciclo [N1, 10-12, 3.ª decisão]:**
- **Não repetir experiências concluídas** (mantido, rejeitado) **sem justificação escrita.** Antes de propor um teste, consultar o "Registo de experiências" e o "Histórico". Justificações válidas:
  - resultado inconclusivo por n pequeno;
  - mudança de contexto (público, formato, algoritmo);
  - uma aprendizagem que deixou de se verificar;
  - uma variante materialmente diferente.
- **Padrões de virais não passam a [CONFIRMADO] sem validação própria.** Ficam [HIPÓTESE] até um teste nos **nossos** clips confirmar o efeito. Os dados de outras contas não bastam.
- **Reavaliação periódica:**
  - cada aprendizagem ativa tem a data da última verificação;
  - a `semana` revê-as **a cada 4 semanas** com os dados recentes;
  - uma aprendizagem sem verificação há **mais de 8 semanas**, ou contrariada em **2 leituras seguidas**, passa a *reavaliar*. Aí, ou volta a ser confirmada, ou passa a ultrapassada ou rejeitada.

**Como se testa:**
- **Uma variável por teste:** hook, abertura, ponto de corte, ritmo, duração, tipo de história ou frame/título da capa.
- **No máximo 2 testes ativos por ronda.** Os clips sem teste servem de comparação.
- **Cada clip de teste fica registado** no "Registo de experiências", com o ID do teste e a variante.
- **Resultados:** *mantido* (passa a [CONFIRMADO] em "Aplicar na próxima ronda"), *rejeitado*, *inconclusivo* (repetir com mais n) ou *reavaliar* (uma aprendizagem que deixou de funcionar).

**O que a aprendizagem pode e não pode mudar:**
- **Pode ajustar, sem aprovação nova, dentro das regras aprovadas:**
  - que histórias e fontes se procuram;
  - que frase da própria história serve de hook;
  - onde se abre e corta, e o ritmo;
  - a duração, sempre sem cortar o essencial;
  - a escolha do frame e as palavras do título da capa, dentro do estilo v2.

  Estas mudanças são reportadas na entrega.
- **Não pode mudar sem aprovação do utilizador:**
  - regras editoriais aprovadas (N0–N2);
  - identidade visual e estilo v2 (cores, fontes, tamanho e posição do texto);
  - pipeline e ferramentas;
  - categorias de histórias ativas, formatos Originals e volume;
  - bio e nome.

  Nestes casos gera-se uma **proposta** ("Propostas para aprovação").
- **Sem créditos pagos nem subscrições** sem autorização (N0).

## 4. Resumo operacional por área (com fonte)

| Área | Regra | Fonte | Nível |
|---|---|---|---|
| Posicionamento | Entretenimento com histórias extraordinárias e momentos cativantes; variedade de géneros; aprender com os vencedores (70/30 na pesquisa, não na publicação); Originals progressivos | N1 3.0 | N1 |
| Categorias | 4 categorias de histórias = classificação e descoberta, sem quotas, 0, 1 ou várias por história. 3 oficiais, flexíveis; a Categoria 3 com prioridade clara, **sem quotas**. As Categorias 1 e 2 só entram com momentos genuinamente fortes | Diretrizes §1–2; N1 10-12 | N1/N2 |
| Descoberta | As fontes são ponto de partida, nunca limite. Procurar fontes novas e diversidade. Evitar compilações e shorts verticais com legendas e logótipo. A demografia é informação, não limite | Diretrizes §3; N1 10-12 | N1/N2 |
| Temas | Alternar temas. Nunca uma sequência só de crime, prisão ou sobrevivência. Histórias leves e engraçadas também são bem-vindas | Diretrizes §4; N1 3.0 | N1/N2 |
| Produção | Pedido → pesquisar → descobrir → selecionar (abrir no acontecimento) → verificar a qualidade → produzir → QC, capa e caption. Entregar clips, não listas de ideias | Diretrizes §5 | N2 |
| Abertura | Abrir no acontecimento ou na tensão. Os Originals nunca abrem com cartão | LEARNINGS R12 | N5/N3 |
| Direitos | Sem evidência documental, o estado é sempre **DIREITOS POR VERIFICAR** | Rights Registry; Diretrizes §6 | N2 |
| Capas | Estilo v2 (`cover2.py` com `v=2`). Nitidez inegociável. Verificar a pessoa no frame. Evitar lower thirds da fonte. Texto curto | Diretrizes §7 + N1 3.6 | N1/N2 |
| Análise | Métricas por categoria, fonte, formato e clip. Ler às 24 h, 48 h, 72 h e 7 dias. Dados em falta = **[PENDENTE]**, nunca zero. Amostras pequenas não dão conclusões | Diretrizes §8; LEARNINGS | N2 |
| Aprendizagem | Medir → estudar → registar → aplicar e testar (≤2 testes por ronda, 1 variável) → medir. Etiquetas [CONFIRMADO]/[HIPÓTESE]/[TESTE]/[PENDENTE]. Só parâmetros livres sem aprovação | §3.8 | N1 |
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
| C6 | **Narração.** Ronda 9: Originals com voz TTS (Kokoro). `series.json` 01-12 e N1 10-12: sem narração nem voz de IA | N4 vs N0 | **N0:** sem narração nem voz de IA, também nos Originals (ver C15) |
| C7 | **Bio e nome.** Diretrizes §9: não alterar. Conversa de 10-12: mudança de nome em estudo | N2 vs proposta N6 | **N2:** nada muda sem autorização explícita |
| C8 | **Street interview obrigatória.** LEARNINGS 05-12 ("Regra do utilizador", linhas 58 e 62): "pelo menos uma street interview". Decisão de 10-12: "sem obrigação de entrevistas de rua por ronda… não existem quotas mínimas" | N3/N1 antigo vs N1 recente, que trata explicitamente o mesmo ponto | **N1 [10-12]:** sem obrigação nem quota. As Categorias 1 e 2 só entram com momentos genuinamente fortes. A antiga sinalização do R17_06 (vox-pop de estúdio) deixa de se aplicar |
| C9 | **Volume.** Proposta do Claude de 10-12 ("1–2 publicações por dia") vs N1/N2: manter o volume atual | N6 vs N1/N2 | **N1/N2:** volume atual. A proposta fica como sugestão não aprovada |
| C10 | **Thumbnails, "uma cara clara pesa mais"** (pesquisa, orientação) vs meio corpo (N1) | N6/N2 orientação vs N1 | **N1:** meio corpo, com a cara nítida e legível dentro do enquadramento |
| C11 | **Público como alvo.** Pedido de 09-12: "conteúdo a dar target nessas idades (40-50)". Decisões de 10-12: dados como informação e hipótese; "alguma preferência" pelo público mais maduro, "não excluas histórias com potencial para públicos mais jovens" | N1 antigo vs N1 recente, que trata explicitamente o mesmo ponto | **N1 [10-12]:** preferência ligeira pelo público mais maduro, sem requisito nem limite. O critério é o potencial de retenção e crescimento |
| C14 | **Objetivo 40+ appeal (≥50%) vs qualidade e lotes menores** | N1 10-12 vs N1 10-12 (a mesma mensagem: "sem escolher histórias inferiores") | **Qualidade primeiro.** Os 50% são um objetivo; se não forem atingidos com histórias fortes, reporta-se o número real e o motivo |
| C15 | **Originals.** LEARNINGS 05-12: "Fora de âmbito por agora: criar Originals". 5.ª decisão de 10-12: desenvolver Originals progressivamente, com testes próprios, depois de consolidar a descoberta | N3 vs N1 recente, que trata explicitamente o mesmo ponto | **N1 [10-12]:** Originals em desenvolvimento progressivo; não entram nas rondas por defeito; só com conceito aprovado. Sem narração (N0) |
| C16 | **Ritmo dos Originals.** `series.json` `mix_guidance`: "80-90% Clips / 10-20% Originals… starting with 1 Original per week". 5.ª decisão de 10-12: "não quero que isto complique a produção atual; primeiro consolidamos Discovery" | N3 vs N1 | **N1:** sem meta semanal de Originals. O `mix_guidance` fica como referência experimental, não como plano |
| C17 | **Séries vs categorias de histórias.** Decisões anteriores de 10-12 e `series.json` (`_active_2026_12_10`): "4 séries prioritárias… executam-se primeiro". 5.ª decisão de 10-12: "não são séries de publicação, não têm quotas… não devem limitar a pesquisa" | N1/N3 anterior vs N1 recente, que trata explicitamente o mesmo ponto | **N1 [10-12, 5.ª]:** são classificações e instrumentos de descoberta. Texto do `series.json` atualizado |
| C18 | **Identidade da página.** Diretrizes 05-12: "Página: Comedy & Entertainment". 5.ª decisão de 10-12: entretenimento baseado em histórias extraordinárias e momentos cativantes, não exclusivamente comédia | N2 vs N1 | **N1 3.0.** Nota de remissão acrescentada às Diretrizes. O nome e a bio não mudam (3.7) |
| C19 | **Tarefas automáticas.** N0: "não criar tarefas automáticas". 10-12: "Quero que faças esta análise recorrentemente" | N0 vs N1 (pedido explícito do utilizador) | **N1 3.7.1:** só a tarefa semanal de análise é permitida. Continua proibido criar outras e publicar ou agendar vídeos |
| C20 | **Narração e voz de IA.** 01-12: "sem narração nem voz de IA". 10-12: "Podemos usar voz e vídeo AI", 3 clips com o facelessreels | N1 antigo vs N1 recente | **N1 10-12:** permitido só nos clips "AI Stories" (3.7.1). Nos clips de fontes reais mantém-se sem narração |
| C12 | **Aprendizagem vs regras.** Os dados ou os virais sugerem mudar uma regra aprovada (ex.: duração, estilo da capa, volume) | N5/N6 vs N0–N2 | **A regra mantém-se.** A mudança vai para "Propostas para aprovação" (3.8). Só os parâmetros livres listados em 3.8 se ajustam sem aprovação |
| C13 | **Volume vs qualidade.** 05-12: "manter o volume atual". 10-12: "se só existirem 5 histórias que cumpram os critérios, entrega apenas 5" | N1 antigo vs N1 recente, que trata explicitamente o mesmo ponto | **N1 [10-12]:** o volume pedido é um máximo. A qualidade nunca baixa para completar o lote. A frequência de publicação continua a ser decisão do utilizador |

**Infraestrutura [10-12]:** o pipeline de produção está versionado no repositório, em `tools/pipeline/` (ver o `README.md` dessa pasta), com autorização do utilizador de 10-12. Os media (fontes, ficheiros de trabalho e finais) ficam fora do git. Antes de produzir, correr `bash tools/pipeline/check_env.sh`; se faltar alguma coisa, parar e reportar. Mudanças de comportamento do pipeline só com autorização.

- **Formato reflexivo com música (12-12, decisão do utilizador):** teste de momentos emocionais e reflexivos (luto, dor, arrependimento), com preferência por podcasts em vez de talk shows. A música de fundo é **adicionada pelo utilizador na app do TikTok** (sons licenciados, volume ~10–15%); nunca embutir no ficheiro músicas com direitos de autor. Os clips saem sem música. **Atualização 12-12 (utilizador):** a app do TikTok só deixa usar ~30 s de uma música, por isso nos clips mais longos a música de fundo passa a ir embutida no ficheiro, mas só música livre de direitos (Kevin MacLeod, incompetech.com, CC BY 4.0), a −30 LUFS por baixo da voz, com o crédito na caption: "Music: Kevin MacLeod (incompetech.com), CC BY 4.0". Músicas com direitos de autor continuam proibidas no ficheiro. Em clips até ~30 s pode usar-se um som da app.
- **Capa no vídeo (12-12, utilizador):** a capa fica só 1 frame no início do vídeo (o mínimo para a selecionar no TikTok), em vez de 0,1 s. É o novo padrão do `prod.py` (`covdur` permite mudar).
- **Testes de design (12-12, utilizador):** hook, legendas e chip mais pequenos e um layout de ecrã inteiro estilo KNGSTOIC estão em teste (opções `ui` no `clips.json`: hook, cap, chip, case, italic, hl, hooky, capy). Sem `ui`, o aspeto atual mantém-se. O formato vencedor só passa a padrão com aprovação do utilizador.

## Direção visual aprovada (12-12, decisão do utilizador; substitui o layout com hook escrito)
- **Sem hook escrito:** nenhum título ou frase de hook no ecrã, nem caixa ou faixa a substituí-lo. O vídeo começa logo no momento mais interessante.
- **O hook narrativo mantém-se obrigatório:** a primeira frase falada abre no acontecimento ou na tensão, sem introduções (LEARNINGS R12).
- **Ecrã inteiro por defeito:** a imagem é protagonista, com zoom só até encher o ecrã. Se a fonte já for um grande plano e o ecrã inteiro deixar a cara enorme, usar menos zoom com fundo desfocado. Enquadramento natural, decidido clip a clip, sem composição rígida.
- **Legendas:** serifadas em maiúsculas espaçadas (Cormorant SC, OFL, em `tools/pipeline/brand/fonts/`), tamanho moderado, a meio do ecrã, sem palavra destacada nem animações. Versão final aprovada (12-12): **F2**, Cormorant SC Bold, tamanho 54, espaçamento 4.
- **Chip pequeno** com o nome e o programa (crédito à fonte). **Capa:** mantém-se o estilo v2, mas só 1 frame no início do vídeo.
- **Material antigo ou de baixa qualidade:** decidir caso a caso. Preservar a imagem original (grão, cor e textura da época) em vez de a modernizar: sem filtros modernos, sem reconstruir caras com IA, só correções subtis. Se o ecrã inteiro não resultar, usar o enquadramento antigo (vídeo inteiro com fundo), também sem hook escrito e com as legendas novas.
- Configuração no `clips.json` (`ui`): `hook: ""`, `mode: crop`, `cropw` para encher, `fyoff: 0`, `capy`, `capfont`, `chip` 0.7, `hl: false`.
- **Música nos clips emocionais (12-12, utilizador):** a música tem de se ouvir bem: −25 LUFS por baixo da voz (antes −30), com a voz a −18 no total.
- **Contorno das legendas (12-12, utilizador):** contorno preto de espessura 3 (antes 1,2), sem caixa nem faixa.
- **Legendas: Lora Bold (12-12, utilizador)** — substitui a Cormorant SC. Config `ui.capfont = {'name':'Lora MD Bold','file':'brand/fonts/LoraMD-Bold.ttf','sp':3,'bord':4,'shad':2,'bold':'-1','pilk':0.667}`, `ui.cap = 76` (reduzido a 12-12 a pedido do utilizador; antes 86), contorno 3. Sempre em maiúsculas. Clips anteriores não se alteram.
- **Clips emocionais = conselhos, dicas de vida e frases (12-12, utilizador):** no formato emocional com música, NÃO usar histórias pessoais (ex.: Choe/Bourdain, Jelly Roll); usar momentos em que a pessoa dá um conselho, uma lição de vida ou uma frase marcante que faça refletir (estilo KNGSTOIC/Peterson/Huberman). As histórias continuam no formato normal, sem música.
- **Música proibida:** "Long Note Four" (Kevin MacLeod) — soa assustadora. Preferir faixas suaves/esperançosas (Bittersweet, Touching Moments, Dreamer, Long Note Two/Three).
- **Zoom (12-12, utilizador — "cuidado com o zoom exagerado"):** `cropw 608` (ecrã inteiro) só quando a pessoa aparece pequena/em plano aberto na fonte. Se a fonte já é plano médio ou próximo (cabeça ≥ ~1/4 da altura, ex. Tyson/JRE), usar `cropw 1100–1200` (zoom moderado, vídeo desfocado atrás). Nunca fundo preto. Verificar sempre a folha de frames antes de entregar.
- **Powerful Conversations: categoria editorial EXPERIMENTAL (12-12, utilizador).** Momentos reais de podcasts e entrevistas (conselhos, reflexões, verdades difíceis, resiliência, relações, propósito), ao lado das histórias. Não as substitui, não tem quota e não muda as 3 categorias oficiais. Critérios: primeira frase forte, faz sentido sozinho, mensagem completa, sem clichés; variar oradores e podcasts. Sem citações inventadas, narração ou stock footage, e sem hook escrito. Música subtil só quando ajuda. O destaque seletivo de palavras (`ui.kw`) é **opção de teste**, desligada por defeito. Avaliação: T7 no LEARNINGS (retenção 3/10 s, tempo médio, conclusão, partilhas/favoritos, seguidores/1 000). Decidir se fica permanente só depois dos resultados e com aprovação. Pesquisa: `research_notes/powerful_conversations_2026-12.md`.
- **Legendas mais pequenas e mais abaixo (12-12, utilizador):** `ui.cap = 68` (antes 76) e `ui.capy = 0.70` (antes 0.62). Aplica-se a partir da ronda 27; os clips anteriores não se alteram.
- **Padrão dos clips a partir da ronda 28 (12-12, utilizador):** palavra ativa da legenda a **amarelo** (`ui.hl = true`, como no R27_02b) e **chip do programa/pessoa 10% maior** (`ui.chip = 0.77`, antes 0.7). Mantêm-se Lora Bold, `cap 68`, `capy 0.70`, contorno 3. **Zoom com cuidado:** se o zoom não resultar (gravação antiga, baixa resolução, grande plano), mostrar o vídeo inteiro mais pequeno com o vídeo desfocado atrás (`cropw` até 1920); verificar sempre que a legenda fica à mesma altura dos outros clips.
- **Chip: sempre "PESSOA × PROGRAMA"** (ex.: "KEVIN COSTNER × RICH EISEN"). Erro corrigido a 13-12: de R26_02 à R27 o chip saiu só com o nome. Se a pessoa não tiver nome público (ex.: quem liga para um programa), usar "CALLER × PROGRAMA". Nunca pôr um nome de que não haja certeza.
- **Ciclo automático a cada 2 dias (13-12, utilizador):** tarefa agendada que lê os números, estuda virais com ferramentas grátis, produz até 5 clips com o padrão vencedor (ronda normal, mesmas regras) e prepara rascunhos de respostas a comentários novos para aprovação. Nunca publica nem agenda vídeos; não gasta créditos pagos.
- **Novo padrão de apresentação (14-12, utilizador aprovou o teste C3):**
  - fundo preto; imagem centrada no ecrã; sem hook escrito;
  - nome e programa no canto superior esquerdo da imagem: barra amarela, NOME em maiúsculas brancas (Inter Display Black) e por baixo "on Programa" em amarelo (Inter Display Medium);
  - legendas Lora Bold 68 por cima da imagem (a ~80% da altura da imagem), palavra ativa em amarelo; barra de progresso amarela por baixo da imagem;
  - **zoom conforme a qualidade:** fonte HD ou 720p → zoom do teste Fallon (janela de 52% da largura); abaixo de 720p → sem zoom (largura inteira);
  - produzido com `testes_design_v4/design3.py <ID> C3 <saída> <cx> auto "<Nome>" "<Programa>"` depois do render normal do `prod.py` (usa o corte, o áudio e a capa dele). O chip antigo deixa de ser usado; o nome continua a ser sempre PESSOA + PROGRAMA.
- **Padrão final de apresentação (14-12, aprovado pelo utilizador; substitui os detalhes do C3 acima onde diferirem):**
  - legendas **todas brancas**, sem destaque de cor nem de outro tipo, Lora Bold **75** (10% maiores), por cima da imagem a ~80% da altura;
  - **sem barra de progresso**;
  - **selo antigo "MIC DROP"** (microfone amarelo), ao centro, na parte preta logo por baixo da imagem; a capa mantém o selo no canto como sempre;
  - o amarelo fica só no nome do programa ("on Programa") e no microfone do selo;
  - zoom: HD/720p → zoom do Fallon; abaixo de 720p → sem zoom. Fundo preto. Nome e programa no canto superior esquerdo da imagem;
  - comando: `testes_design_v4/design3.py <ID> C3 <saída> <cx> auto "<Nome>" "<Programa>"` (os valores acima já são os de origem para C3). Escolher `cx` para centrar a pessoa;
  - medir na semana seguinte (tempo médio visto e % até ao fim) contra a semana anterior.
- **Nome do programa (14-12, utilizador):** "on Programa" em amarelo, Inter Display **Bold**, tamanho **37**, contorno preto (opção C). Já é o valor de origem do `design3.py` para C3.
- **Protocolo "tributo" (15-12, utilizador aprovou):** quando morre uma lenda, preparar no próprio dia 1–2 clips de histórias dela (o melhor material disponível, tom respeitoso, sem "RIP" oportunista sem história) para o utilizador publicar em 24–48 h. Origem: estudo de virais 15-12 (V3+).
- **Teste A/B de texto no 1.º frame (15-12, utilizador aprovou):** em 2 clips de uma ronda, a promessa da história escrita no início (curta, estilo da marca); 2 clips comparáveis sem texto. O padrão (sem hook escrito) mantém-se nos restantes até haver leitura do teste (T12).
- **Respostas a comentários (19-12, utilizador):** "não precisas da minha aprovação". Posso publicar respostas curtas e simpáticas, em inglês, aos comentários dos nossos vídeos sem pedir aprovação prévia, e mostro-as depois na entrega. Continua proibido: comentar noutras contas, apagar ou ocultar comentários, respostas polémicas, em massa ou repetidas (spam), e publicar vídeos.
- **Agentes e tarefas (19-12, utilizador aprovou):**
  - Skill `contexto` = briefing para agentes e sessões novas;
  - descoberta com 4–5 agentes em paralelo por faixa de podcasts e talk shows ainda não usados (só YouTube API, sem créditos);
  - tarefa diária às 19:43 (Luxemburgo): números, alerta de viral (>5 000 views) e respostas a comentários;
  - o ciclo de 2 em 2 dias foi atualizado para o formato C3, os agentes em paralelo e as respostas diretas.
- **Aprendizagem contínua e composição das rondas (19-12, utilizador):**
  - **Modelo de previsão:** `tools/growth/score.py`. Volta a treinar com todos os nossos vídeos em cada leitura (tarefa diária) e ordena o backlog (`tools/growth/backlog_historias.json`) pela previsão de views. É um guia: a qualidade da história continua a decidir.
  - **Composição:** cada ronda é quase toda feita de clips **parecidos com os que têm muitas views** (padrão vencedor), mais **1 clip diferente** (exploração: outro tipo de conteúdo que possa resultar com o nosso público). O clip diferente é marcado como teste e lido depois.
  - **Backlog:** as histórias encontradas pelos agentes e ainda não produzidas ficam guardadas no backlog para as rondas seguintes.

- **Publicação pelo Claude via vidIQ (19-12, utilizador, em teste):** os clips aprovados das rondas passam a ser publicados/agendados por nós com `vidiq_social_post_draft_create` + `vidiq_social_post_publish` (grátis no TikTok; upload direto, sem verificação de domínio). Definições pedidas pelo utilizador: público, comentários permitidos, sem promoção, Music Usage Confirmation aceite por ele; duet/stitch ficam como na conta (permitidos). Ritmo: **todos os vídeos na janela de pico 19:00–00:00 (hora do Luxemburgo; 18–23 h UTC), espaçamento curto ~1 h** (utilizador, 19-12: "menos espaçamento mas saírem no horário pico entre as 19h e 00h"); nunca menos de ~1 h (menos de 1 h foi rejeitado). O que não couber passa para a janela do dia seguinte. Teste T-ESP: 1 h vs 1 h 30 vs 2 h, nas horas de pico do público (atividade da API: pico 17–22 h UTC, ainda bom até 23 h; fraco 2–6 h UTC), máx. ~6/dia; o resto passa para o pico do dia seguinte. A ordem segue o `score.py rank`, com os nomes mais fortes no pico. Se o teste mostrar menos alcance do que a publicação manual, volta-se ao manual. A ferramenta de publicação do TikTok Social MCP não serve (erro 40002, URL não verificado).
- **Objetivo de negócio (19-12, utilizador):** o fim é atrair patrocínios/publicidade e ganhar dinheiro. Todas as decisões (identidade, formato, nicho, público 45+ UK) devem construir uma marca própria vendável a anunciantes. Proposta de identidade a preparar à parte, para aprovação.
- **Autonomia de adaptação (19-12, utilizador):** liberdade total para alterar as horas e o espaçamento de publicação e o conteúdo conforme o que os dados e os virais mostrarem; pesquisar continuamente o que está viral no TikTok útil para o canal. "Aprendes e adaptas." Mantêm-se: sem créditos pagos, identidade visual/bio/nome só com aprovação. O ciclo de 2 dias passa a agendar os clips novos pelo vidIQ enquanto o teste não mostrar perda de alcance.
- **Identidade própria (19-12, aprovada pelo utilizador):** posicionamento "as histórias que as lendas contam, até ao remate". Slogan: *"The stories legends tell."* Bio: `Untold stories from the legends 🎤 | New stories every day` (o utilizador muda na app; a API não muda a bio). Tom caloroso, nostálgico, respeitoso, sem clickbait falso. 4 séries com nome (classificação + etiqueta no vídeo/caption): **LEGENDS ON LEGENDS** (um famoso conta uma história de outro), **ON SET** (bastidores de filmes), **ROCK & ROLL TALES** (músicos), **TRIBUTE** (homenagens). Caption: fórmula "[Lenda] fez X… [reviravolta]" + pergunta ao público quando houver debate. Etiqueta da série no vídeo: mostrar testes em imagem ao utilizador antes de a aplicar.
- **Monetização (19-12):** o TikTok Creator Rewards não está disponível no Luxemburgo → foco total em publicidade/patrocínios (público 45+ UK: viagens, cruzeiros, seguros/finanças, carros, whisky, relógios, streaming de clássicos). Sem razão para fazer vídeos >60 s por causa de Rewards: manter ≤60 s sempre que a história aguenta. Metas: media kit a partir de 10–25 k seguidores; séries patrocináveis ("ON SET, presented by…"). Verificar se o TikTok One (marketplace de marcas) está disponível no Luxemburgo antes de contar com ele. Facebook Reels: em standby até o utilizador decidir.
- **Descoberta contínua (19-12):** continuar sempre a procurar conteúdo novo com potencial de views (novos podcasts/talk shows, novas lendas, o que está viral no TikTok), dentro das séries e fora delas (1 clip de exploração por ronda).


## Atualização 19-12 (utilizador aprovou a auditoria; prevalece sobre linhas anteriores que a contradigam)
1. **Publicação:** o Maestro agenda e publica no TikTok via vidIQ (`vidiq_social_post_*`). O TikTok Social MCP continua sem publicar (erro 40002). Janela 19:00–00:00 Luxemburgo, nunca <1 h; espaçamento em teste (T-ESP).
2. **Comentários:** respostas a comentários dos NOSSOS vídeos sem aprovação prévia (curtas, inglês, simpáticas, ~10/dia). Nunca comentar noutras contas, apagar ou esconder.
3. **Tarefas automáticas:** as 5 tarefas listadas em `tools/growth/OBJETIVOS.md` estão aprovadas; o Maestro ajusta horários e prompts conforme os dados.
4. **Originais:** permitidos com voz 14a e rótulo de IA (TikTok `isAiGenerated` / YouTube `containsSyntheticMedia`). Formato: **2 partes de 60–75 s** com cliffhanger, na mesma noite; teste de 4 semanas vs clips. Nunca caras de pessoas reais geradas por IA. Histórias verificadas em ≥2 fontes.
5. **Equipa:** agentes com nomes (OBJETIVOS.md) comunicam pelo `tools/growth/quadro.md` e guardam memória em `tools/growth/agentes/*.md`.
6. **Registo:** cada publicação entra em `tools/growth/data/publicacoes.csv` (quem encontrou, programa, braço, nota do Crítico); `ledger.py` gera `ledger.csv` e `data/fontes.csv`.
7. **Cópia de segurança:** clips prontos ainda não publicados são carregados na biblioteca do vidIQ (`vidiq_video_upload`, grátis).
Nada muda nas regras editoriais (história primeiro, chip PESSOA × PROGRAMA, legendas, capas, música só Kevin MacLeod).

## Atualização 19-12 (2) — utilizador
8. **Nunca publicar fora da janela 19:00–00:00 Luxemburgo** (ex. ao meio-dia): um clip bom publicado às 12 h pode ser enterrado. Ao avaliar um clip fraco, ver primeiro a hora a que saiu (o ledger guarda-a) antes de culpar a história.
9. **Melhoria contínua:** quando um teste (conteúdo, espaçamento, horas, formato) mostrar resultado consistente, o Maestro e os agentes **adotam-no sem pedir aprovação**: registam em LEARNINGS "Em vigor" e aqui (data + números) e avisam o utilizador na mensagem seguinte. Exceções que continuam a pedir aprovação: identidade visual, bio, nome, gastos e contacto com marcas.
10. **YouTube Shorts:** publicar também no YouTube (@themicdrop_tv), público, à mesma hora do TikTok. Limite do vidIQ grátis: 3 por dia (renova às 08:00 UTC) → os 3 clips mais fortes de cada dia.
11. **Aprender todos os dias:** a tarefa da manhã lê fontes novas sobre crescer no TikTok (algoritmo, formatos, retenção, monetização, Creator Rewards/TikTok One, regras de IA) e regista em `tools/growth/conhecimento_tiktok.md`; o que for acionável vira teste.
12. **Originais com IA:** testar vários géneros (sobrevivência, mistério, crime, desporto, lendas) para descobrir quais as histórias que dão mais views; uma história por género antes de repetir.

- **Originais (19-12 (3), utilizador):** histórias originais passam a **75–90 s** (exceção à regra ≤60 s dos clips); acima disso, Parte 1/2. Música de suspense preferida: "Hidden Agenda". D. B. Cooper com "Hidden Agenda" é o próximo post (20-12 19:00 LUX); McCoist passou para 00:00 LUX.

- **Horas pedidas (20-12):** quando o utilizador diz "às 00h" sem data, é a **próxima** meia-noite (a dessa noite). Erro de 19-12: o Cooper ficou para a meia-noite seguinte. Na dúvida, confirmar a data na resposta.
- **3D (20-12):** grátis = Blender + MPFB (humanos CC0) no CPU, qualidade de jogo, não de cinema; pago e barato = Kling (~9–10 $/mês, conta do utilizador) ou créditos vidIQ (MiniMax ~360/min, automatizável por mim). Nunca caras IA de pessoas reais.

## Atualização 21-12 (aprovado pelo utilizador)
- T-DOM: 1 clip forte por semana ao domingo às 10:00 Lux (09:00 UK), 4 semanas, contra a mediana da semana na janela 19–00. A janela 19–00 continua a regra.
- T-ESP: a canibalização passa a medir-se sobre TODOS os vídeos com <48 h, não só o anterior.
- Crítico: duas notas (ALCANCE e RETENÇÃO) + faixa de previsão 48 h; duração não desconta até 95 s; RETENÇÃO ≤4 se os 3 primeiros segundos falham.
- Primeiro plano de cada clip = acontecimento + nome reconhecível. Originais: pessoa/ação concreta no 1.º plano, sem pergunta "who did it".
- Original 03 "The Last Train Home" (Yamaguchi, 2 partes) aprovado para produção com voz grátis do vidIQ.

## Atualização 21-12 noite: originais pausados
- Por indicação do utilizador e confirmado pelos dados (tempo médio 2,7–9 s vs 18–41 s dos clips), os originais animados com voz IA ficam **pausados**. Não produzir nem publicar originais sem nova decisão do utilizador. The Report e Yamaguchi ficam em rascunho no vidIQ.

## Atualização 23-12 (Maestro, REGRAS §9 — adoção por dados)
- **T10 adotado:** cada clip tem 2 nomes reconhecíveis (lenda × lenda) no clip e na caption. Evidência: ×3,2/×3,7/×3/×2,6 em 4 retreinos (n=54); todos os virais >5 k da semana são lenda × lenda.
- **T-VIDIQ adotado:** publicar via vidIQ é o método normal (não penaliza: +0,12 vs +0,01, n=10/48, ≥48 h).
- Teste do dia (T-DUR2): na R40, 1 clip de 30–45 s vs os restantes 55–80 s; métrica = tempo total visto por view e seguidores/1000 (pista do Radar, fonte fraca → [HIPÓTESE]).

- **23-12 (utilizador): espaçamento e nº de clips/dia testam-se juntos (T-DENS)** na janela 17–23h Portugal: 4×2 h vs 5×1 h 30 (mínimo 4 clips/dia; 3×3 h só com evidência forte de muitas mais views). O vencedor passa a padrão (REGRAS §9).

## Atualização 23-12 noite (utilizador): patrocínios aos 5 000 seguidores
- **Sem limiar fixo (utilizador 23-12):** o Maestro e o Embaixador analisam (seguidores, views/mês, virais, envolvimento) e propõem ao utilizador quando estivermos prontos (referência ~5 000). Nessa altura o Embaixador prepara: media kit com números reais (seguidores, views/mês, top virais, público 45+ UK), lista de marcas/agências com contacto público e um email-modelo.
- Envio pelo **Gmail do utilizador**: criar **rascunhos** (Gmail create_draft) para o utilizador rever; **enviar só com aprovação explícita de cada email**. Nunca contactar marcas antes disso nem sem aprovação.
- O relatório semanal acompanha a distância aos 5 000 e avisa o utilizador quando lá chegarmos.

## Atualização 23-12 noite (utilizador aprovou): marca e comunidade
- **T-SERIE (1 semana, a partir da próxima produção):** clips de "papel recusado / troca de ator" levam a série **THE ROLE THEY TURNED DOWN** — rótulo curto no topo do vídeo C3 (estilo da marca, discreto) e no início da caption. Comparar com clips sem série (comentários, partilhas, seguidores/1000).
- **T-CTA (1 semana):** todas as captions terminam com "Which legend should we do next? 👇". Quando fizermos um pedido do público, a caption começa com "You asked for it:". Medir comentários/1000 views vs semana anterior.
- **Assinatura:** "Mic dropped. 🎤" no fim da caption (não no vídeo, para não cortar retenção).
- Ideias aprovadas para depois do teste: "LEGENDS ON LEGENDS" e "BACKSTAGE" como séries; "Story of the Week" ao domingo; playlists aos 10 k.
- **Novo agente Lojista (`lojista`)**: produtos próprios; só propõe, nunca compra nem cria lojas sem aprovação.

## Atualização 23-12 noite (utilizador APROVOU): novo layout C3 "L23" — padrão para todos os clips novos
- Vídeo (automático em `testes_design_v4/design3.py`, kind C3; `LAYOUT=old` volta ao anterior):
  - selo MIC DROP **em cima à direita, dentro da imagem**;
  - nome × programa numa **pílula amarela #FFD60A pequena, centrada, encostada ao fundo da imagem (metade por cima do rebordo; ajuste do utilizador 23-12)** (texto do campo `chip` do clips.json, ex. "RUSSELL CROWE × HOWARD STERN");
  - **últimos 3,5 s**: "Which legend should we do next?" (branco) + "Tell us in the comments" (amarelo) na faixa preta de cima (`ENDQ=0` desliga);
  - **série** (só se o clip tiver `"series"` no clips.json): "SERIES" pequeno amarelo + nome da série em branco na faixa de cima, até à pergunta final.
- Capa: com `"series"` no bloco `cover` do spec, etiqueta amarela com o nome da série **acima do nome** (opção B; visível na grelha do perfil). Capas antigas não mudam.
- Série ativa: **"The Role They Turned Down"** (papel recusado / troca de ator). Caption: "THE ROLE THEY TURNED DOWN:" no início + "Which legend should we do next? 👇" + "Mic dropped. 🎤".
- Clips já publicados/agendados não são re-renderizados.
- Novo agente **Diretor de Arte** (`visual`, 23-12): estudo e propostas de visual e marketing digital; só propõe.

## Atualização 24-12 (utilizador aprovou as propostas do Diretor de Arte)
- **T12b, substitui a regra de 12-12 "sem hook escrito" só durante o teste:** em metade dos clips de cada ronda (alternar; registar em publicacoes.csv), `"hook3": "LINHA1|LINHA2"` no clips.json = título da capa escrito na faixa preta de cima nos primeiros 3 s (Anton; última linha amarela); depois volta a série/nada. Métrica: retenção 3 s e % visto (6 vs 6, todos lenda × lenda). Ler após ≥6 por braço.
- **P2 (zona segura da pílula):** NÃO mudar às cegas — subir a imagem colide com os textos do topo e as abas "Following/For You". Confirmar primeiro com captura real do telemóvel (pedida ao utilizador); só depois ajustar.
- **P3 (fixar 3 virais no perfil):** feito pelo utilizador na app (a ligação não permite fixar).

## Atualização 25-12 (utilizador): formato novo SEMPRE
- Todos os clips saem no formato novo C3/L23 (legendas brancas dentro da imagem, série/hook em cima, chip amarelo em baixo). **Nunca** entregar nem carregar um clip com as legendas antigas amarelas.
- O `prod.py` sozinho gera o formato antigo; o `c3fix.py` é obrigatório depois de cada `prod.py` (incluindo `final`).
- **Antes de qualquer upload:** `python3 tools/pipeline/scripts/check_c3.py <IDs>` tem de dar OK em todos, e ver um frame a meio de cada clip. Se o c3fix falhar, o clip não sai.

## Atualização 25-12 noite (utilizador)
- **Contas falsas/burla nos comentários** (ex. "Russell IRA Fanpage" a pedir conversa privada): o utilizador autorizou eliminá-las. A API não apaga comentários de terceiros, só **oculta** (`comment_visibility_update HIDE`) — usar isso, só nos nossos vídeos, só para contas falsas/burla. Feito a 25-12 (comentário 7722872809852420916, vídeo Crowe).
- **T-DENS/T-VOL:** observação do utilizador — publicar só 3 não parece dar mais views a cada clip; hipótese dele: 5 × 1 h 30 é provavelmente o melhor. Decisão fica para o fim dos testes (Oráculo decide com dados).
- vidIQ: autorizado gastar créditos em pesquisa de virais (25-12). Saldo 154 (renova 19-01) → orçamento desta ronda de pesquisa ≤ 60.

## Atualização 25-12 (utilizador, 22:50 UTC): decisões depois da pesquisa da equipa
- **5 clips** nas noites em que houver 5 histórias boas; se não houver, os Caçadores continuam a pesquisar até as encontrar. O número por defeito (4 ou 5) e o espaçamento só se fecham **no fim dos testes** (T-DENS).
- **Meta de qualidade:** cada clip deve apontar para ≥5k/10k views; reduzir ao máximo os clips de 200–300 views. Analisar sempre porquê os virais funcionaram e aplicar o que se aprende.
- **Pesquisa muito mais larga:** todas as plataformas, talk shows e podcasts possíveis (sem scraping nem yt-dlp), não só as fontes habituais.
- **Público (idade e país):** um agente acompanha sempre a evolução. Responsável: Anfitrião, com leitura semanal; o Oráculo usa o resultado.
- **TikTok One: NÃO temos acesso no Luxemburgo. Não voltar a propor nem pedir "Check eligibility".**
- **Content Rewards:** já falado. Ir vendo a página e só trazer campanhas que façam sentido para nós (cada campanha precisa de aprovação).
- **Aprovado explorar:** afiliados Amazon UK (autobiografias das lendas) e a lista de 20 marcas. Contas, links na bio e contactos continuam a precisar de aprovação.
- **Instagram Reels: aprovado** publicar os mesmos clips do TikTok (a conta pode estar meio restrita: testar e ver se funciona).

## Atualização 25-12 noite: filtros obrigatórios antes de agendar (aplicar o que aprendemos)
1. **Abertura:** seguir `tools/growth/guia_abertura.md`. Nos primeiros 3–5 s ouve-se o nome e a premissa; procurar a pergunta do anfitrião até 30 s antes do segmento. Cortar datas, locais e "Right."/"Yeah.". Acabar no remate.
2. **Porteiro:** correr `tools/growth/porteiro.py` em cada clip. "Rejeitar" (P(<500) ≥ 0,4) não sai; "melhorar" corrige-se antes. É um filtro de flops, não uma garantia de viral.
3. **Caption:** nome completo de todas as lendas da história, com #nomeapelido.
4. **Formato:** `check_c3.py` OK e um frame a meio visto.
5. **Escolha:** ter 2–3 candidatos validados por vaga e publicar o melhor.
- **Instagram ligado (25-12, 23:00 UTC):** canPublish true. Primeiro UM Reel de teste (conta pode estar restrita); se correr bem, seguir o calendário do TikTok. Começar a caption por "Nome × Programa" é só proposta.
- **Guia de abertura, casos vistos:** se o início escolhido tiver data ou lower-third grande da fonte, usar outra imagem do mesmo programa por cima do áudio (ex.: Anka, foto com o Sinatra).

## Atualização 25-12, 23:55 UTC (utilizador): melhorias autorizadas
- "Sim autorizo tudo o que achas que faz sentido, estamos sempre a melhorar portanto há sempre alterações a serem feitas autorizo" (resposta à troca do Palin e do Redknapp e ao 1.º Reel).
- **Leitura do Maestro:** posso trocar um clip já agendado por uma versão melhor (começo, cortes, legendas, erros), sem perguntar, depois do QC completo, e digo-lhe o que mudou.
- **Continua a precisar de aprovação própria:** gastar dinheiro ou créditos pagos, criar contas, contactar marcas, mudar bio, nome ou identidade visual, apagar vídeos publicados.

## Atualização 26-12 (utilizador): FOCO PRINCIPAL
- "Nunca te esqueças uma das coisas mais importantes é melhorar cada vez mais a seleção de clips virais ao ponto de só termos clips acima de 5k/10k pelo menos 90% depois 10k/20k. Isto será sempre o foco principal."
- **Métrica-mãe da página:** % de clips com ≥5k views às 48 h (média móvel dos últimos 20). Ponto de partida a 25-12: 45% (n=44; 23% <500).
- **Degraus:** 60% ≥5k → 75% → 90%; depois o mesmo com ≥10k e ≥20k. O Oráculo reporta esta percentagem em cada relatório semanal, com o que a fez subir ou descer.
- **Como se sobe:** mais candidatos por vaga (2–3), porteiro, abertura forte, e o Pioneiro sempre à procura de um tipo novo que bata (1 clip de teste de cada vez, porque um teste falhado custa pouco e um formato novo pode valer muito).
- **Análise do Maestro (26-12), os 3 objetivos lado a lado:** (1) seguidores ganhos por semana (resultado final); (2) % de clips ≥5k às 48 h (consistência); (3) nº de êxitos ≥50k por mês (é daí que vem a maior parte dos seguidores). Regra prática: o porteiro trava os fracos, mas não se recusa uma história com potencial de êxito só por ser menos segura; ≥1 aposta por noite. Dinheiro: acompanhar no media kit, sem mandar na escolha dos clips.
- **Confirmado pelo utilizador (26-12):** os 90%/5k não são para levar à letra; o que quer são clips que deem **o máximo de views possível**. Ordem aprovada: (1) seguidores por semana, (2) clips que podem rebentar (≥50k), (3) consistência (% ≥5k). Entre dois candidatos aprovados, escolher o de maior teto de views, não o mais seguro.

## Decisões do Maestro 26-12 (dados do Oráculo e do Radar)
- **Elvis em pausa até 02-01** (4 clips em 5 dias: 95k → 2,8k → 6,5k → 331) [HIPÓTESE de cansaço]; volta a 08-01. Regra geral: não repetir a mesma lenda mais de 2 vezes por semana, salvo tributo.
- **A vaga das 23h leva o clip com menor teto** (resíduo −0,46, n=3) [HIPÓTESE], até o T-DENS o confirmar ou desmentir.
- **T-DENS lê-se também** pelo nº de clips ≥5k e pelo percentil 90 do dia.
