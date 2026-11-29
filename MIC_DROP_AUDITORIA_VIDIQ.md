# MIC DROP — Auditoria do vidIQ e da aquisição de conteúdo (29/11/2026)

**Natureza:** diagnóstico e testes.
- Nada foi alterado, instalado, comprado ou subscrito.
- Nenhum conector foi mexido.
- **[V]** = confirmado por teste nesta sessão.
- **[DOC]** = confirmado na documentação oficial do vidIQ.
- **[T]** = possibilidade teórica, não testada.

---

## A. Configuração atual

| Item | Estado | Fonte |
|---|---|---|
| Tipo de integração | **Conector oficial do diretório do Claude** ("vidIQ", `directoryUuid` presente, sem cliente OAuth próprio, `connected: true`, ativo neste chat). Não é extensão de browser nem MCP personalizado | [V] ListConnectors |
| Ligação MCP | Ativa. Servidor oficial `https://mcp.vidiq.com/mcp` (responde 401 sem sessão, o que é normal) | [V] |
| Conta vidIQ | A tua conta pessoal (o email associado ao Claude) | [V] vidiq_get_profile |
| Plano | **Free**: limite de 150 créditos renováveis por mês, sem créditos extra | [V] vidiq_balance · [DOC] |
| Créditos | **0 de 150.** Renovam a **19/12/2026** | [V] |
| Gasto recente | Os 150 foram gastos até 22/11, sobretudo em "TikTok Profile Videos" e "Instagram Profile Reels" (5 cada), das tarefas antigas de análise de perfis | [V] vidiq_credit_usage_list |
| Compra de créditos | O Free **não pode** comprar créditos extra (só o Max). Só fazendo upgrade | [DOC] |

### Ferramentas efetivamente acessíveis

**Disponíveis sem créditos [V]:**
- **Importação de vídeos do YouTube** (`vidiq_video_upload`). **Funciona e é grátis.** Usada em 29 importações na Ronda 3; 1 falhou.
- Estado de trabalhos (`job_poll`), saldo, perfil e histórico de créditos.

**Bloqueadas por falta de créditos:**
- [V] Testei `vidiq_youtube_search` agora: *"Not enough credits. This tool costs 5 credits."* Nada foi cobrado.
- Pela mesma mensagem, **todas** as ferramentas pagas estão bloqueadas:
  - pesquisa;
  - outliers;
  - trending;
  - estatísticas de canais e vídeos;
  - transcrições;
  - comentários;
  - canais semelhantes;
  - keyword research;
  - Video Watch;
  - Generate Clips.

**Contradição entre a documentação e a realidade:**
- A ajuda oficial diz que a versão do diretório **não inclui** importação de ficheiros de vídeo, Comment Insights, geração de capítulos, miniaturas, música, voz e edição de vídeos do YouTube [DOC].
- **Nesta sessão** essas ferramentas aparecem (`vidiq_video_upload`, `vidiq_comment_insights`, `vidiq_generate_video_chapters`, `vidiq_generate_thumbnail`, `vidiq_voiceover_generate`…), e a importação **funciona** [V].
- Conclusão: hoje o conector do diretório expõe, na prática, o conjunto completo, ou quase.
- Não consigo confirmar as ferramentas pagas sem créditos.

---

## A2. Teste prático com os 5 tipos de conteúdo

As ferramentas pagas do vidIQ estão bloqueadas por créditos [V], por isso o teste usa a via que funciona: pesquisa direta no YouTube, importação vidIQ grátis, transcrição local e fotogramas. Foi executado na Ronda 3 de hoje.

| Tipo | Descoberta | Momento concreto e timecodes | Transcrição | Funciona sozinho? | Acesso ao ficheiro original |
|---|---|---|---|---|---|
| Stand-up / crowd work | ✅ Live at the Apollo | ✅ Rob Beckett, 1:42.3–3:59.0 | ✅ local | ✅ | ✅ 1080p [V] |
| Podcast americano | ✅ Team Coco | ✅ Conan, selfie, 0:30–4:30 | ✅ | ✅ (longo) | ✅ 1080p |
| Podcast britânico | ✅ Absolute Radio / Parenting Hell | ✅ 0:19–2:41 | ✅ | ✅ | ✅ 1080p |
| Sketch | ✅ Netflix Is A Joke, BBC, Hat Trick | ✅ ITYSL 0:00–1:30 | ✅ | ✅ | ✅ 1080p (ITYSL); ⚠️ SD (BBC antigo); ❌ 1 falha (SNL) |
| Talk show | ✅ Graham Norton, Tonight Show | ✅ Greg Davies 0:25–2:24 | ✅ | ✅ | ✅ 1080p |

**O que não deu para testar (pagas, 0 créditos):**
- outliers e VPH;
- trending;
- "most viewed";
- canais semelhantes;
- keyword research;
- comentários;
- transcrições do YouTube;
- Video Watch;
- Generate Clips.

---

## B. Diagnóstico das limitações das rondas anteriores

### 1. Descoberta

| Problema concreto | Origem | De quem é a limitação | Solução legítima | O Claude executa? |
|---|---|---|---|---|
| Sem outliers, trending, VPH nem "most viewed" nas Rondas 2 e 3 | Créditos a 0 (Free, 150/mês) | **vidIQ (plano)** | Upgrade para Boost ou Max, ou esperar por 19/12 | Sim, depois de haver créditos |
| A pesquisa direta no YouTube devolve só título, canal, views e data, sem rácio contra a média do canal nem VPH | É uma pesquisa pública e simples | Ferramenta improvisada | YouTube Data API v3 (oficial, gratuita com quota) ou vidIQ com créditos | Sim, com chave de API |
| Algumas pesquisas voltaram vazias | Página de consentimento ou limite do YouTube a pedidos automáticos | **YouTube** | API oficial em vez de ler a página de pesquisa | Sim |
| A página de visualização do YouTube redireciona para "google.com/sorry" (verificação anti-robô) | Proteção anti-bot | **YouTube** | **Não contornar.** Usar a API oficial ou o vidIQ | — |
| Dependência de uma lista fixa de fontes conhecidas | Método manual | Processo | Outliers e "canais semelhantes" do vidIQ, e listas de canais por pilar e país, verificadas semanalmente | Sim |

### 2. Análise

| Problema concreto | Origem | De quem é a limitação | Solução legítima | O Claude executa? |
|---|---|---|---|---|
| As transcrições do vidIQ custam 5 créditos e estavam bloqueadas | Créditos | vidIQ | Com créditos: transcrição de triagem **antes** de importar (poupa tempo) | Sim |
| A transcrição local (Whisper) exige importar o vídeo primeiro e é lenta (o modelo preciso demora ~1 min por cada min de áudio com o processador partilhado) | Capacidade de processamento da sessão (4 núcleos) | Ambiente | Triagem com o modelo "small" (feito na Ronda 3) e modelo preciso só nos finalistas (feito) | Sim [V] |
| Identificar quem fala | A transcrição não separa vozes | Técnica | Folhas de fotogramas (feito) | Sim [V] |
| Encontrar o momento num episódio longo | Muito material | Processo | Comentários com timestamps ("12:34 had me dying") e Video Watch do vidIQ (25 créditos) | Sim, com créditos |
| Não consigo **ouvir** o áudio | Limitação do modelo | Claude | Excertos em MP3 para revisão humana (feito na Ronda 2) | Parcial |

### 3. Aquisição (atenção: encontrar um vídeo **não é** obter o ficheiro)

| Problema concreto | Origem | De quem é a limitação | Solução legítima | O Claude executa? |
|---|---|---|---|---|
| **A qualidade depende da duração do vídeo:** até ~8 min sai a 1080p; ~10 min a 720p; episódios longos a 360–480p | Regra da importação do vidIQ (limite de tamanho do ficheiro, ~299 MB) | **vidIQ** | Escolher **clips oficiais curtos** do mesmo momento (já é a regra) | Sim [V] |
| A importação fica guardada por vídeo: importar de novo devolve o mesmo ficheiro | Cache do vidIQ | vidIQ | Nenhuma conhecida | — |
| Uploads com menos de ~6 h só existem em 360p | O YouTube ainda não processou as versões HD | YouTube e vidIQ | Esperar mais de 6 h antes de importar | Sim |
| 1 importação falhou (SNL "New Airline Class": "could not download") | Vídeo restrito ou recusado | YouTube | Não contornar. Usar outro upload oficial | — |
| Bitrates muito baixos em material antigo (ex.: Armstrong & Miller, 360p a 0,1 Mbps; YMH a 0,17 Mbps) | O próprio upload original | Fonte | Procurar upload oficial melhor ou desistir | — |
| Os ficheiros importados expiram (links assinados) | vidIQ | vidIQ | Descarregar logo para a sessão (já fazemos) | Sim [V] |

### 4. Direitos

| Problema concreto | Origem | Solução legítima |
|---|---|---|
| Todos os clips estão "por verificar" | Usamos material de terceiros sem licença | **Programas de clipping autorizados** ou pedidos de autorização diretos (ver D e E) |
| **A ferramenta de importação do vidIQ diz: "Only import videos the user owns or may reuse."** [V, na descrição da própria ferramenta] | Termos do vidIQ | Ver abaixo |
| Os Termos do YouTube proíbem descarregar conteúdo fora das funções oferecidas pelo próprio YouTube [conhecimento geral; não verifiquei a versão atual] | YouTube | Material fornecido pelo detentor dos direitos |
| A publicação num canal oficial não autoriza a republicação | — | Igual |

**Sobre a importação do vidIQ e os direitos:**
- Estamos a usar uma função oficial, **sem contornar nada técnico**.
- Mas os termos dessa função pedem que só se importem vídeos que temos direito de reutilizar.
- **É o ponto mais frágil do sistema atual e tem de ficar registado.**

### O que estamos a fazer mal ou a deixar por aproveitar
1. **Os 150 créditos foram gastos em análises de perfis de TikTok e Instagram (tarefas antigas), não em descoberta para o Mic Drop.** Com créditos limitados, devem ir para outliers, trending e comentários.
2. Não usamos os **comentários** para encontrar momentos. Os espectadores costumam deixar timestamps dos melhores momentos.
3. A descoberta depende de pesquisa por palavras. Falta uma **lista de canais acompanhada semanalmente** com rácio contra a média (outliers).
4. Não temos nenhuma via de **material licenciado** (programas de clipping ou autorizações).

---

## C. MCP: conector do diretório contra conector personalizado

| | A. Diretório do Claude (atual) | B. Personalizado (`https://mcp.vidiq.com/mcp`) |
|---|---|---|
| Instalação | Um clique, com OAuth | Colar o URL em Customize → Connectors, com OAuth |
| Ferramentas segundo a documentação [DOC] | Pesquisa, análise, títulos, guiões, clipping e edição. Sem importação de ficheiros, Comment Insights, capítulos, miniaturas, música, voz e edição de vídeos do YouTube | Conjunto completo |
| Ferramentas na prática, nesta sessão [V] | Aparecem também as que a documentação diz que faltam, e a importação funciona | Não testado (não instalado) |
| Créditos | Os mesmos do plano vidIQ (partilhados com a app web) | Iguais |
| Plano do Claude | Sem restrição | No plano gratuito do Claude só se pode ter 1 conector personalizado |
| Ações de escrita (editar vídeos do YouTube, publicar Reels) | Não | Sim, com aprovação. **Não precisamos disto** |

**Recomendação:** **manter o conector atual.**
- Na prática já tem as ferramentas de que precisamos: importação, transcrições, outliers, trending, comentários, Video Watch e clips.
- A diferença relevante do personalizado são ações de escrita no YouTube, que não usamos.
- O que falta **não é o conector, são os créditos.**
- Só reconsidero se alguma ferramenta necessária deixar de aparecer.

---

## D. Fluxo de trabalho otimizado

| Etapa | O que faz | Ferramenta | Custo por ronda (estimativa) |
|---|---|---|---|
| 1. Descoberta | Outliers e trending por pilar e país; lista fixa de ~40 canais (EUA, Reino Unido, Irlanda, Canadá, Austrália) com outliers semanais por `channelIds`; canais semelhantes para descobrir fontes novas | vidIQ outliers, trending e similar_channels | ~10–15 chamadas × 5 = **50–75 créditos** |
| 2. Pesquisa | Comentários com timestamps nos vídeos promissores, para localizar o momento | vidIQ video_comments (5) | ~10 × 5 = **50** |
| 3. Transcrição de triagem | Transcrição do YouTube **sem importar**: confirma o arco e os tempos aproximados | vidIQ video_transcript (5) | ~15 × 5 = **75** |
| 4. Seleção do momento | Grelha do Playbook, vetos e variedade | Claude | 0 |
| 5. Aquisição | Só os finalistas: importação (grátis), preferindo clips oficiais curtos (1080p), ou **ficheiros fornecidos por programas de clipping ou pelo criador** (Google Drive, já ligado) | vidIQ video_upload (0) · Google Drive | 0 |
| 6. Transcrição final | Whisper preciso, tempos ao centésimo e energia do áudio | Local | 0 |
| 7. Edição | Pipeline Mic Drop: corte, enquadramento por planos, legendas, bips, marca e capa | Local (ffmpeg e Python) | 0 |
| 8. Controlo de qualidade | Transcrição do ficheiro final contra as legendas, LUFS, junções, classificador de música, folhas de fotogramas | Local | 0 |
| 9. Aprovação | Tu aprovas; publicação manual | — | 0 |

**Uma ronda completa custa ~175–200 créditos.** O Free (150 por mês) não chega para uma única ronda.

---

## E. Ferramentas complementares

| Ferramenta | O que acrescenta | Integração com o Claude | Custo aproximado | Limitações | Prioridade |
|---|---|---|---|---|---|
| **vidIQ Boost** | 2 000 créditos por mês [DOC; valor da página de suporte] | Já ligado | ~19 USD/mês ou 199/ano (preço dos EUA, a confirmar no checkout) | Sem compra de créditos extra; ~10 rondas por mês | **1** |
| vidIQ Max | 6 000 créditos por mês e créditos extra | Já ligado | ~49 USD/mês | Excessivo para já | 3 |
| **YouTube Data API v3** (oficial, Google) | Pesquisa, estatísticas, listas de uploads e **comentários** de forma oficial, sem bloqueios anti-bot. Quota grátis diária, que é um número de "unidades" e não de chamadas [conhecimento geral; confirmar na consola] | **Sim:** o Claude chama-a por linha de comandos. O endereço da API responde nesta sessão (403 "sem chave", testado). Precisa de uma **chave de API** criada por ti na Google Cloud, gravada como credencial segura | **Grátis** dentro da quota | Não dá outliers prontos nem ficheiros de vídeo. As legendas de vídeos de terceiros não estão disponíveis pela API oficial | **2** |
| **Programas de clipping autorizados** (ex.: campanhas da Whop "Content Rewards" e afins; já existe um relatório sobre o Clipadoo nos ficheiros do projeto) | **Resolve direitos e qualidade:** o criador autoriza o clipping e costuma dar os ficheiros originais | Indireta (links de Drive ou ficheiros que tu passes) | Grátis para participar; pagam por views | Cada campanha tem regras próprias (marcas, menções, formatos). Pode limitar a escolha de fontes [T: depende de cada programa] | **2** |
| Pedido de autorização direto a comediantes e podcasts pequenos | Direitos claros e ficheiros em alta qualidade | Por email; o Gmail está ligado, mas **só com aprovação tua** | Grátis | Lento e com taxa de resposta incerta | 4 |
| Higgsfield (já ligado) | Edição, reenquadramento e aumento de resolução | Ligado | Créditos próprios | **Não serve para aquisição:** só importa URLs diretos de ficheiros (≤ 50 MB), não YouTube [V, descrição da ferramenta] | Baixa |
| vidIQ Generate Clips | Recebe um link do YouTube e um intervalo e devolve clips verticais com legendas no estilo deles | Ligado | 9 créditos por minuto do intervalo | Estilo diferente do nosso template. A resolução e a reutilização do ficheiro não foram testadas [T] | Baixa |
| Serviços de transcrição de terceiros que leem legendas do YouTube | Transcrições baratas | API | Variável | Normalmente leem as páginas do YouTube, numa zona cinzenta dos termos. **Não recomendo** | — |
| yt-dlp e semelhantes | — | — | — | **Excluídos pela tua regra** (contornam as proteções do YouTube) | — |

---

## F. Recomendação final, por prioridade

1. **Créditos do vidIQ** (decisão tua; não comprei nada).
   - O Free (150 por mês) é o principal estrangulamento da descoberta.
   - **O Boost (2 000 por mês) cobre ~10 rondas completas por mês.**
   - Alternativa sem custo: esperar por 19/12 e usar os 150 só em outliers e trending.
2. **YouTube Data API v3** (grátis).
   - Tu crias uma chave de API na Google Cloud e eu peço-a através do formulário seguro da sessão.
   - Substitui a minha pesquisa improvisada e dá comentários e estatísticas sem gastar créditos do vidIQ.
3. **Mudar o uso dos créditos:** acabar com as análises de perfis de TikTok e Instagram que gastaram os 150. Usar outliers, trending e comentários das fontes do Mic Drop.
4. **Via de direitos:**
   - avaliar 2–3 programas de clipping de podcasts e comediantes que encaixem nos 4 pilares;
   - eu pesquiso as condições e tu decides se aderes. Nenhuma inscrição sem ti.

   É a única via que resolve direitos e qualidade ao mesmo tempo.
5. **Manter o conector do diretório.** Não mudar para o personalizado agora.
6. **Manter a cadeia local:** Whisper, pipeline de edição e controlo de qualidade. Funciona, é grátis e foi validada nas Rondas 1–3.

**Riscos a registar:**
- A importação de vídeos de terceiros pelo vidIQ funciona, mas os termos da ferramenta limitam-na a vídeos que podemos reutilizar.
- Até haver material autorizado, todo o conteúdo continua "por verificar".

---

### Fontes
- [vidIQ Help Center — vidIQ MCP](https://support.vidiq.com/en/articles/15082430-vidiq-mcp) (lido diretamente nesta sessão)
- [vidIQ — YouTube MCP Server](https://vidiq.com/mcp/) (lido)
- [vidIQ — Claude](https://vidiq.com/claude/) (lido)
- [vidIQ — How to Use vidIQ in Claude](https://vidiq.com/how-to-use-vidiq-in-claude/) (lido)
- [vidIQ Pricing & Plans](https://vidiq.com/pricing) e [Help — credits by plan](https://support.vidiq.com/en/articles/13928456) (resultados de pesquisa)
- [GitHub — vid-io/vidiq-mcp](https://github.com/vid-io/vidiq-mcp) (resultado de pesquisa)
- Guias de terceiros (Activepieces, Composio), usados só como contexto e não como fonte de preços
