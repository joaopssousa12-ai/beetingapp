# MIC DROP: investigação global de acesso a plataformas, catálogos e conteúdos

**Data:** 29/11/2026. Todos os testes foram feitos nesta data, neste ambiente.

**Não fiz:**
- compras, nem gastei créditos;
- criar chaves ou contas;
- alterar o pipeline;
- produzir ou publicar.

**Protótipos isolados** (experimentais, não fazem parte do pipeline):
- `tools/discovery/catalog.py`: catálogo central com várias fontes.
- `tools/discovery/moment_finder.py`: deteção de momentos por gargalhadas + transcrição.

**Estados usados em todo o relatório:**
- ✅ **Testado com sucesso**
- 🟡 **Testado com limitações**
- 📄 **Confirmado na documentação, não testado**
- ❔ **Apenas potencialmente compatível**
- ⛔ **Não recomendado**

**Três capacidades que nunca se confundem neste relatório:**
- **URL/metadados:** sabemos que o conteúdo existe e temos os números.
- **Transcrição:** temos o texto, com ou sem tempos.
- **Ficheiro:** temos o áudio ou o vídeo para trabalhar.

E ainda: **público ≠ uso livre.** Ter acesso técnico a um ficheiro não dá direitos de reutilização. O estado de direitos segue sempre o registo (`MIC_DROP_RIGHTS_REGISTRY.md`).

---

## 0. Conclusão em 6 pontos

1. **A maior descoberta é o "áudio primeiro".** Os feeds RSS públicos dos podcasts dão os **arquivos completos em áudio**, de forma oficial, gratuita, automática e sem créditos.
   - Testei 33 podcasts de comédia dos tops da Apple (EUA, Reino Unido, Irlanda e Austrália): **20 176 episódios**, alguns desde 2009, lidos em ~15 s.
   - Um episódio de 20 min descarregou-se em **2,6 s**, em MP3 a ~195 kbps.
   - Isto permite analisar catálogos inteiros e ir buscar **só** o excerto de vídeo que interessa.
2. **Alguns podcasts publicam a transcrição oficial, com tempos e oradores** (etiqueta `podcast:transcript`).
   - Exemplo testado: Hamish & Andy, em SRT, com rótulos S1, S2...
   - No catálogo de teste, **734 de 12 300 episódios** já trazem transcrição. Custo zero de transcrição.
3. **A Wikimedia Commons tem stand-up com licença aberta, em 1080p e descarregável.**
   - Exemplo testado: um especial completo do Maz Jobrani, **CC BY 3.0**, 1920×1080, 726 MB.
   - É a única fonte testada em que o acesso ao ficheiro **e** a autorização de reutilização vêm juntos. Exige atribuição.
4. **O vidIQ é o único acesso que temos a dados de Instagram, TikTok e X** (outliers, perfis, posts em tendência). Nenhuma API gratuita dá isso: a API de investigação do TikTok é só para académicos, e a do Instagram exige app review e conta business.
   - O papel certo do vidIQ é **descoberta entre plataformas e outliers**, não pesquisa genérica nem transcrições.
5. **Vídeo de plataformas de terceiros** (YouTube, TikTok, Instagram) só chega por estas vias:
   - import do vidIQ (grátis, testado na Ronda 3; não é autorização);
   - Drive (ficheiros fornecidos pelo criador);
   - campanhas;
   - serviços de clipping pagos que aceitam URL (Vizard, Opus; 📄).

   Nenhuma API oficial de plataforma dá o ficheiro de vídeo de terceiros.
6. **O sistema recomendado tem custo de 0 € no essencial:**
   - catálogo central com adaptadores (Apple, iTunes, RSS, Commons, Dailymotion, YouTube API);
   - transcrições do editor ou Whisper sobre o áudio RSS;
   - deteção de gargalhadas para encontrar momentos;
   - avaliação editorial pelo Claude;
   - procura do vídeo correspondente;
   - aquisição pela via adequada.

   O único upgrade pago que acrescenta uma capacidade nova é o **vidIQ Boost** (IG, TikTok e X). Na auditoria foi indicado a ~19 USD/mês, por confirmar.

---

## A. Mapa de plataformas e fontes

### A1. Plataformas de vídeo

| Plataforma | Pesquisa por API | MCP | Metadados | Transcrições | Ficheiro de vídeo | Custos e limites | Teste (29/11) |
|---|---|---|---|---|---|---|---|
| **YouTube** | Data API v3: search.list tem 100 chamadas/dia num limite próprio; o resto partilha 10 000 unidades/dia | vidIQ (ligado); OutlierKit, Podscan (pagos) | Sim | Não para vídeos de terceiros (só pelo vidIQ, 5 créditos) | **Não pela API.** Import do vidIQ (grátis; não é autorização) | Chave grátis | 🟡 sem chave → 403 (pedido feito); código pronto e testado offline. Pesquisa por raspagem continua a funcionar (Rondas 1–3) |
| **YouTube, licença CC BY** | Filtro `videoLicense=creativeCommon` (já no script) | — | Sim | — | O CC permite reutilizar, mas o YouTube não dá o ficheiro; cópias na Commons | Grátis | 📄 filtro documentado pela Google |
| **Dailymotion** | API pública **sem chave** | — | Sim (views, duração, data) | Não | Não | Grátis | ✅ 200 em ~1 s. Relevância fraca para comédia em inglês (muitos resultados em francês ou fora do tema) |
| **Vimeo** | API com token (conta) | — | Sim | Legendas só do dono | Só para o dono ou quando o autor ativa o download | Token grátis com conta | 🟡 sem token → 401 |
| **Twitch** | Helix (token de app grátis, exige registo) | — | Clips e VODs | Não | Download de clips só com permissões de editor do canal | Grátis | 🟡 sem token → 401; 📄 docs. Pouca relevância (gaming/IRL) |
| **TikTok** | Research API **só para académicos sem fins lucrativos** (FAQ oficial). oEmbed público | vidIQ (outliers, perfis; créditos) | Pelo vidIQ | Não | Não | — | ✅ oEmbed devolve 200 (dá só o embed); 📄 Research API vedada |
| **Instagram** | Graph API: conta business + app review; pesquisa por hashtag limitada | vidIQ (outliers, reels, perfis; créditos) | Pelo vidIQ | Não | Não | — | 📄 |
| **Facebook Video** | Graph API só para páginas próprias | — | Só nas próprias | Não | Não | — | ⛔ sem pesquisa pública |
| **X** | API paga | vidIQ `x_trending_post_search` (5 créditos) | Pelo vidIQ | Não | Não | — | 📄 |
| **Reddit** | API OAuth (conta) | — | — | — | Links para outras plataformas | — | 🟡 o JSON sem autenticação devolve **403 "Blocked"** |
| **Internet Archive** | `advancedsearch` sem chave | — | Sim, com campo `licenseurl` | Às vezes | **Sim, descarregável** | Grátis | ✅ 4 407 itens de "stand-up comedy". ⛔ **Muitos são uploads não autorizados de especiais comerciais** (Peter Kay, "Robin Williams Megapack"), sem licença. Só usar itens com licença explícita ou em domínio público |
| **Wikimedia Commons** | API sem chave | — | Licença, autor, resolução | Às vezes | **Sim, descarregável, com licença livre** | Grátis (limite de pedidos: dá 429 se repetir depressa) | ✅ catálogo pequeno de comédia, mas com material valioso (especial do Maz Jobrani, CC BY 3.0, 1080p) |

### A2. Podcasts e áudio

| Fonte | Pesquisa | Catálogo | Transcrições | Ficheiro | Custo | Teste |
|---|---|---|---|---|---|---|
| **Apple Podcasts: tops** (`rss.marketingtools.apple.com`) | Top 50 por país e género | Tops de US/GB/IE/AU/CA | — | — | Grátis, sem chave | ✅ US, GB, IE e AU OK. 🟡 CA e AU falharam às vezes (502); resolvido com novas tentativas |
| **iTunes Search/Lookup** | Por termo, género e país; devolve o `feedUrl` | Todo o diretório Apple | — | — | Grátis, sem chave | ✅ ~0,4 s por pedido |
| **RSS dos podcasts** | Episódios, datas, duração | **Arquivo completo de cada podcast** | Etiqueta `podcast:transcript` (quando o editor a publica) | **Áudio original** (MP3/AAC) | Grátis | ✅ 33 feeds = 20 176 episódios; 0 com vídeo no feed |
| **Transcrições do editor** (Omny, Spreaker, Spotify CDN) | — | 734 de 12 300 episódios no teste | **SRT/VTT/texto, às vezes com oradores** | — | Grátis | ✅ Hamish & Andy: SRT com tempos e S1–S4; Spreaker: texto corrido |
| **Podcast Index** | API: search/byterm, episódios | ~4 M de podcasts (open source) | Etiquetas de transcrição | Enclosures | Chave grátis (conta) | 🟡 sem chave → 403; 📄 |
| **Taddy** | API GraphQL | Grande | Do editor: grátis; geradas pela Taddy: planos pagos | Enclosures | Grátis: 500 pedidos/mês; Pro 50–75 $; Business 100–150 $ (fontes divergem) | 📄 |
| **Listen Notes** | API | Grande | Não | Enclosures | Grátis: 300 pedidos/mês; PRO 200 $/mês | 🟡 sem chave → 401; 📄 |
| **Podscan** | **MCP oficial** (OAuth) + REST | 4 M de podcasts, 78 M de episódios indexados | **Pesquisa de texto em transcrições** | Não | Premium 100 $/mês (2 000 pedidos/dia); teste de 10 dias | 📄 (consultado a 29/11) |
| **Spotify** | Web API em "Development Mode" restrito desde fev/2026 (exige Premium, endpoints reduzidos) | — | Não | **Não** (sem áudio) | — | 📄 ⛔ para descoberta |
| **Amazon Music, Pocket Casts, Podbean, Buzzsprout** | Sem API pública útil para pesquisa (Podbean/Buzzsprout alojam feeds) | Os mesmos podcasts chegam pelo RSS | — | Pelo RSS | — | ❔ cobertos pelo RSS |
| **YouTube Podcasts** | Pela YouTube Data API (playlists/canais) | — | — | Ver YouTube | — | 📄 |

### A3. Comédia, talk shows e outras fontes (descoberta e direitos)

| Fonte | O que dá | Como o Claude acede | Notas |
|---|---|---|---|
| Tops de comédia da Apple por país | Fontes novas de comédia **por país** | ✅ automático | Descobriu de imediato fontes novas para nós: *Elis James and John Robins*, *Wolf & Owl*, *The Blindboy Podcast*, *Callan's Kicks*, *What Did You Do Yesterday? (Max Rushden & David O'Doherty)*, *My Therapist Ghosted Me*, *Hello Sport* |
| Feeds de stand-up e crowd work em áudio | Ex.: **"Jimmy Carr: Crowd Work"** (95 episódios de crowd work, com local e tema no título); "Comedy Central Stand-Up" (com transcrições) | ✅ RSS | O pilar 1 em áudio, pesquisável pelo título ("heckler", "roast") |
| BBC Radio 4 (*Friday Night Comedy*) | Comédia britânica | ✅ RSS (261 episódios) | Direitos da BBC |
| Distribuidoras (JFL Distribution) | Catálogo licenciável de stand-up e galas | Contacto (já na lista) | Licença, possivelmente paga |
| Content Rewards | Campanhas com ficheiros | Navegador do utilizador | Licença só para a campanha |
| Commons / Internet Archive (com licença explícita) | Vídeo com licença livre | ✅ API | Volume pequeno; verificar a licença em cada ficheiro |

---

## B. Mapa de MCPs e integrações com o Claude

| Solução | Tipo | Oficial? | Funciona com o Claude agora? | Créditos e limites | Plano pago? | Automação | Volume | Ficheiros? |
|---|---|---|---|---|---|---|---|---|
| **vidIQ** | MCP (conector ligado) | Oficial | ✅ ligado; ferramentas pagas a 0 créditos até 19/12 | Pesquisa, outliers, canais e comentários: 5 cada; TikTok discovery: 10; Watch: 25 | Free: 150/mês. Boost: 2 000/mês (~19 USD, a confirmar) | Sim | Limitado pelos créditos | Import de vídeo do YouTube (grátis) |
| **Higgsfield** | MCP (ligado) | Oficial | ✅ ligado: plano free, **10 créditos** (lido a 29/11) | `video_analysis_create` aceita **URL do YouTube** (análise cena a cena; custa créditos) | Sim, para volume | Sim | Muito baixo | `media_import_url` só aceita URLs diretos de ficheiros ≤ 50 MB, não páginas do YouTube |
| **Google Drive** | Conector (ligado) | Oficial | ✅ (usado com o Jo Koy) | — | — | Sim | — | **Sim** (ficheiros partilhados) |
| **Gmail** | Conector (ligado) | Oficial | ✅ | — | — | Rascunhos | — | Anexos |
| **Podscan** | MCP | Oficial | Precisa de conta + OAuth como conector personalizado | Quota partilhada com a API | 100 $/mês | Sim | 2 000 pedidos/dia | Não |
| **Apify** | MCP | Oficial (Apify); os actors são de terceiros | Precisa de conta e token | Pago por uso (~5 $/mês grátis segundo terceiros) | Sim, para volume | Sim | Alto | Alguns actors raspam plataformas: ⛔ **risco de termos** (raspar IG/TikTok viola os termos destas plataformas) |
| **OutlierKit** | MCP + API | Oficial | Precisa de conta Pro | Créditos | 49–79 $/mês | Sim | Médio | Não. **Sobrepõe-se ao vidIQ** |
| **Riverside, Eddie AI** | MCP | Oficial | Não instalados | — | — | — | — | Só para material **próprio** (gravações, edição) ⛔ para descoberta |
| **Windsor.ai, Zapier** | MCP | Oficial | Não instalados | — | Sim | — | — | Analítica das **nossas** contas, não descoberta ⛔ |
| **YouTube Data API** | API → script próprio | Oficial (Google) | Código pronto; falta a chave | 100 pesquisas/dia + 10 000 unidades | Não | Sim | Médio | Não |
| **Apple charts, iTunes, RSS, Commons, Dailymotion** | API pública → `catalog.py` | Oficial | ✅ **a funcionar agora** | Ritmo razoável; Commons dá 429 em rajadas | Não | Sim | **Muito alto** (RSS) | Áudio (RSS), vídeo CC (Commons) |
| **Podcast Index, Taddy, Listen Notes** | API → adaptador novo | Oficial | Falta uma chave grátis | 500 (Taddy) e 300 (Listen Notes) pedidos/mês; Podcast Index generoso | Não, para o básico | Sim | Médio | Enclosures |
| **Vizard API** | API | Oficial | Falta plano pago + chave | Por plano | Sim (API incluída nos planos pagos) | Sim | — | **Sim: devolve clips descarregáveis a partir de URL** (YouTube, Drive, Vimeo, TikTok, Twitch) 📄 |
| **Opus Clip API** | API | Oficial | Plano Business/créditos | — | Sim | Sim | — | Sim (exportação HD) 📄 |

**Pesquisa no diretório de conectores do Claude (29/11):** para "podcast", "youtube", "video search" e "tiktok", o diretório devolveu sobretudo ferramentas de reuniões (tl;dv, Granola, Fireflies), de edição de material próprio (Riverside, Eddie AI) e de publicidade. **Não há nenhum conector de diretório para descoberta de podcasts ou vídeos de terceiros além do vidIQ.** O Podscan tem MCP oficial, mas fora do diretório (entra como conector personalizado).

---

## C. Mapa de acesso audiovisual (o que dá ficheiros de verdade)

| # | Método | Fonte | Conteúdo | Completo ou excerto | Qualidade | Automático? | O Claude controla? | Manual? | Custo | Direitos | Teste |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **Enclosures RSS** | Qualquer podcast público | **Áudio** | Episódio completo | A do editor (ex.: MP3 de 195 kbps) | ✅ | ✅ | Não | 0 | Distribuído para escuta; **reutilização por verificar** | ✅ 20 min em 2,6 s |
| 2 | **Transcrições do editor** | Feeds com `podcast:transcript` | Texto (SRT com tempos e oradores) | Completo | Profissional | ✅ | ✅ | Não | 0 | Idem | ✅ |
| 3 | **Wikimedia Commons** | Uploads com licença livre | **Vídeo** | Completo | Até 1080p | ✅ | ✅ | Não | 0 | **Licença CC: reutilizável com atribuição.** Confirmar que quem licenciou tinha direitos | ✅ licença e ficheiro verificados |
| 4 | **Internet Archive** | Itens com licença ou em domínio público | Vídeo/áudio | Completo | Varia | ✅ | ✅ | Não | 0 | Só com `licenseurl` ou domínio público | 🟡 maioria sem licença ⛔ |
| 5 | **Import do vidIQ** | YouTube | **Vídeo** | Completo | Depende da duração | ✅ | ✅ (MCP) | Não | 0 | **Não é autorização** ("Only import videos the user owns or may reuse") | ✅ Ronda 3 (29 imports) |
| 6 | **Google Drive** | Criadores, campanhas | Vídeo/áudio | O que partilharem | **Original** | ✅ depois de partilhado | ✅ | Partilha pelo titular | 0 | Conforme a autorização | ✅ (Jo Koy) |
| 7 | **Campanhas (CR)** | Marcas e criadores | Vídeo | Material da campanha | Alta | Parcial | Parcial | Login teu | 0 (+10 % de comissão) | Licença só para a campanha | 🟡 (novembro) |
| 8 | **Vizard / Opus API** | URL do YouTube, Vimeo, TikTok, Twitch, Drive | **Clips de vídeo** | **Excerto** | HD | ✅ | ✅ (API) | Não | Plano pago | Não muda os direitos | 📄 |
| 9 | **vidIQ Generate Clips** | YouTube | Clips | Excerto | Estilo deles | ✅ | ✅ | Não | 9 créditos/min | Idem | 📄 |
| 10 | **Distribuidoras e licenciamento** | JFL Distribution, etc. | Vídeo | Conforme o contrato | Master | — | — | Negociação | Variável | Licença | 📄 |
| 11 | **Pedido direto** | Criadores | Vídeo | Conforme o pedido | Original | — | — | Email | 0 | Autorização | Preparado |

**O que nunca dá ficheiros:** a YouTube Data API, o oEmbed do TikTok e do YouTube, o Dailymotion, a Spotify API, o Podscan, a Listen Notes e o Taddy. Todos dão só **metadados ou texto**.

**Via nova mais útil: "áudio primeiro, vídeo depois".**
1. Encontrar e analisar o momento no **áudio RSS**: grátis, completo e automático.
2. Encontrar o **mesmo episódio em vídeo no YouTube** (pesquisa pela API: título + canal).
3. Ir buscar **só esse vídeo**, pela via adequada (import, Drive ou campanha) e com o estado de direitos registado.

---

## D. Comparação de ferramentas (resumo)

| Ferramenta | Faz bem | Não faz | Custo | Sobreposição |
|---|---|---|---|---|
| RSS + Apple/iTunes | Catálogo de podcasts enorme, áudio e transcrições do editor | Vídeo; tendências de redes sociais | 0 | — |
| YouTube Data API | Pesquisa estável, métricas, canais | Ficheiros, transcrições | 0 | Substitui a raspagem e a pesquisa do vidIQ (5 créditos por pesquisa) |
| vidIQ | **Outliers YT/IG/TikTok/X**, canais semelhantes, transcrições do YouTube, "watch" | Pesquisa barata | 150 créditos grátis/mês; Boost ~19 USD | Com o OutlierKit (não comprar os dois) |
| Commons | Vídeo com licença livre | Volume | 0 | — |
| Whisper local | Transcrição com tempos por palavra | Velocidade (CPU) | 0 | Com as transcrições do editor (usar essas primeiro) |
| Deteção de gargalhadas (AST) | Localizar punchlines sem ler tudo | Momentos sem riso (histórias sérias do Pilar 4) | 0 | — |
| Podscan | Pesquisa de texto em 78 M de episódios | Vídeo | 100 $/mês | Parcialmente com RSS + Whisper |
| Vizard / Opus | Exportar clips a partir de URL | Os nossos critérios editoriais | Pago | Com o nosso pipeline (só serviria para obter o ficheiro) |
| Higgsfield | Análise de vídeo do YouTube por URL | Volume (10 créditos) | Pago para volume | Com o vidIQ Watch |

---

## E. Resultados dos testes (29/11/2026)

| # | Solução ou combinação | Testado | Resultado | Tempo | Estado |
|---|---|---|---|---|---|
| 1 | **Apple tops** (US/GB/IE/AU/CA), filtro comédia | Pedidos às 5 lojas | 50 programas por país; 33 de comédia ao todo; fontes novas identificadas | 0,8–1,6 s por país; CA e AU com 502 intermitente | ✅ / 🟡 |
| 2 | **iTunes Search + Lookup** | "stand up" (GB), "comedy storytelling", lookup de 33 IDs | `feedUrl` em todos; encontrou "Jimmy Carr: Crowd Work" e "JFL Stand Up" | 0,4–0,7 s | ✅ |
| 3 | **RSS em massa** | 33 feeds de comédia | **20 176 episódios**, arquivo completo (desde 2009); todos em áudio; 0 com vídeo no feed | 0,2–1,4 s por feed | ✅ |
| 4 | **Ficheiro de áudio RSS** | Episódio "Jimmy Carr: Crowd Work" (20 min) | MP3 de 29 MB, 44,1 kHz estéreo, ~195 kbps | **2,6 s** | ✅ |
| 5 | **Transcrição do editor** | Spreaker (Comedy Central) e Omny (Hamish & Andy) | Texto (19 KB em 0,7 s); **SRT com tempos e oradores** (89 KB) | < 1 s | ✅ |
| 6 | **Catálogo central** (`catalog.py`) | 3 execuções: GB "stand up comedy", US "crowd work", AU "comedy podcast" | **12 300 episódios + 56 podcasts + 26 vídeos Commons + 40 Dailymotion**; sem repetidos na 2.ª execução (0 novos); pesquisa de texto ("heckler OR crowd") devolve crowd work do Jimmy Carr | **~6 s por execução** | ✅ (Commons com 429 em rajada; corrigido com novas tentativas e isolamento de falhas) |
| 7 | **Wikimedia Commons** | "comedy filetype:video" + licença | 10 vídeos; especial do Maz Jobrani **CC BY 3.0, 1080p, 726 MB**, com URL direto | 0,6 s | ✅ |
| 8 | **Internet Archive** | "stand-up comedy" em filmes | 4 407 itens; os primeiros 10 **sem licença**, muitos claramente não autorizados | 1,1 s | 🟡 / ⛔ |
| 9 | **Dailymotion** | "stand up comedy" | 20 resultados com metadados; relevância fraca | 1 s | 🟡 |
| 10 | **Reddit, Vimeo, Twitch, Podcast Index, Listen Notes, YouTube API** | Pedidos sem credenciais | 403 / 401 / 401 / 403 / 401 / 403 | < 0,3 s | 🟡 precisam de credenciais |
| 11 | **oEmbed** do TikTok e do YouTube | Um vídeo de cada | 200: só embed e título, sem ficheiro | 0,2 s | ✅ (capacidade mínima) |
| 12 | **vidIQ** | `vidiq_balance` | **0 créditos** (renova a 19/12); todas as ferramentas de descoberta custam 5–25 créditos (lido nas definições das ferramentas) | — | 🟡 não testável sem créditos |
| 13 | **Higgsfield** | `balance` | Plano free, 10 créditos. Análise de vídeo do YouTube por URL **existe**, mas não a corri (gastaria créditos) | — | 📄 |
| 14 | **Diretório de conectores do Claude** | 3 pesquisas | Nenhum conector novo de descoberta de terceiros | — | ✅ (resultado negativo) |
| 15 | **Deteção de momentos** (`moment_finder.py`: gargalhadas + Whisper) | Episódio de 20 min do Jimmy Carr | **52 eventos de riso ou aplauso** e 12 candidatos com corte sugerido e o texto do setup. Leitura dos 5 primeiros:<br>• **#3 (4:04)** e **#4 (5:16)** são punchlines de crowd work verdadeiras (o tema BDSM; "Melbourne and Sydney… you're a fucking idiot").<br>• **#1 (16:56)** e **#2 (15:32)** são **aplausos a momentos emotivos** (uma espectadora a passar por um mau momento: "You cannot have an easy life and a great character"). Servem para o Pilar 4, não são piadas.<br>• Conclusão: o detetor encontra momentos fortes, mas **tem de separar o riso do aplauso** (já vêm em colunas separadas na curva).<br>• **Gémeo em vídeo:** encontrado pela pesquisa atual em 1,25 s (vídeo oficial TU47yHtTNZs, 19:56; o áudio tem 20:01). | Áudio: 2,6 s · **Whisper turbo: 217 s para 20 min (~5,5× mais rápido que o tempo real)** · **gargalhadas: 1068 s (~1,1× o tempo real; lento, a otimizar)** | ✅ / 🟡 velocidade |

---

## F. Arquitetura recomendada

```
            ┌──────────── ADAPTADORES DE FONTES (um ficheiro cada; acrescentar = uma função) ─────────────┐
            │ Apple tops · iTunes · RSS · Commons · Dailymotion · YouTube API · (vidIQ: outliers IG/TT/X)  │
            │ · (futuro: Podcast Index, Taddy, Podscan)                                                   │
            └───────────────────────────────┬─────────────────────────────────────────────────────────────┘
                                            v
              CATÁLOGO CENTRAL (SQLite + pesquisa de texto)  ◄─ histórico de pesquisas, sem repetidos
              items: fonte, id, tipo, título, criador, país, data, duração, url, media_url,
                     transcript_url, licença, métricas, estado editorial, estado de direitos, used_in
                                            v
              ENRIQUECIMENTO (por prioridade e por custo)
              1) transcrição do editor (grátis) → 2) Whisper sobre o áudio RSS (grátis, CPU)
              3) deteção de gargalhadas, aplausos e música (AST) → curva de momentos
                                            v
              CANDIDATOS: corte sugerido (setup + punchline) → AVALIAÇÃO PELO CLAUDE (Brief/Playbook)
                                            v
              "GÉMEO EM VÍDEO": procura o mesmo episódio ou momento no YouTube (API) ou no clip oficial
                                            v
              ROUTER DE AQUISIÇÃO (regista sempre o estado de direitos):
              CC/Commons → descarga | Drive (titular) | campanha | import vidIQ (por verificar) | pedido direto
                                            v
              PRODUÇÃO (prod.py, inalterado) → QC → aprovação → publicação manual
```

**Princípios:**
- **Grátis primeiro:** a transcrição do editor antes do Whisper; o Whisper antes de créditos; os créditos do vidIQ ficam só para o que nada mais dá (outliers IG/TikTok/X).
- **Áudio primeiro:** analisa-se o catálogo em áudio e só se vai buscar o vídeo dos finalistas.
- **Estado em cada item:** `editorial_status`, `rights_status` e `used_in` evitam repetições e reavaliações.
- **Descoberta contínua:** um agendamento diário (com a tua aprovação) corre os adaptadores e põe em fila os episódios novos para enriquecer. Não precisa de pesquisas manuais.
- **Extensível:** uma plataforma nova é só uma função adaptadora. O resto não muda.

---

## G. Plano de implementação

| Fase | O quê | Dependências | Credenciais | Esforço |
|---|---|---|---|---|
| 1 | Catálogo com Apple, iTunes, RSS, Commons e Dailymotion (já prototipado) + lista de feeds-semente por pilar e país | Aprovação | Nenhuma | ~2–3 h |
| 2 | Enriquecimento: transcrições do editor + Whisper em lote sobre episódios selecionados (pelo título e pelo pilar) | Fase 1 | Nenhuma | ~2 h + tempo de CPU |
| 3 | Deteção de momentos (`moment_finder`) a correr sobre a fila; otimizar a velocidade | Fase 2 | Nenhuma | ~2 h |
| 4 | YouTube Data API como adaptador + "gémeo em vídeo" | **Chave da API** | Chave (tu crias; segredo do ambiente) | ~2 h |
| 5 | Router de aquisição ligado ao registo de direitos | Fases 1–4 | — | ~2 h |
| 6 | Agendamento diário da descoberta | **Aprovação** de uma tarefa agendada | — | ~30 min |
| 7 (opcional) | Podcast Index e Taddy (chaves grátis) | Contas | Chaves grátis | ~1 h cada |
| 8 (opcional) | vidIQ Boost para outliers IG/TikTok/X | **Pagamento** | — | — |

---

## H. Decisão final e ranking

**Como ler o ranking:** é uma ordenação por critério (Alto/Médio/Baixo), não uma pontuação numérica.
- Fontes = número de plataformas.
- Catálogo = dimensão do catálogo acessível.
- Pesquisa = capacidade de pesquisa.
- AV = acesso efetivo a vídeo e áudio.
- Integração = integração com o Claude.
- Créditos = dependência de créditos (Alto = nenhuma dependência).
- Custo = custo (Alto = mais barato).
- Automação = potencial de automatização.

| # | Solução | Fontes | Catálogo | Pesquisa | AV | Integração | Créditos | Custo | Automação |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **RSS + Apple/iTunes + transcrições do editor** (no catálogo) | Médio (todos os podcasts) | **Alto** | Médio (títulos, descrições, texto) | **Alto (áudio)** | **Alto (a funcionar)** | Alto | Alto | **Alto** |
| 2 | **Whisper + deteção de gargalhadas** (local) | — | — | **Alto (dentro do conteúdo)** | Alto (analisa o que tivermos) | Alto | Alto | Alto | Alto |
| 3 | **YouTube Data API** | Médio | **Alto** | Alto | Baixo (sem ficheiro) | Médio (falta a chave) | Alto | Alto | Alto |
| 4 | **vidIQ** (Free → Boost) | **Alto (YT, IG, TikTok, X)** | Alto | **Alto (outliers)** | Médio (import YT) | **Alto (MCP)** | **Baixo** | Médio | Médio |
| 5 | **Commons / CC** | Baixo | Baixo | Médio | **Alto (vídeo + licença)** | Alto | Alto | Alto | Alto |
| 6 | **Drive (titulares) + pedidos** | — | Depende das respostas | — | **Alto (original)** | Alto | Alto | Alto | Baixo |
| 7 | Podscan | Médio | Alto | **Alto (texto em transcrições)** | Baixo | Alto (MCP) | Médio | Baixo | Alto |
| 8 | Vizard / Opus API | Médio (vários URLs) | — | Baixo | **Alto (clips)** | Médio | Médio | Baixo | Alto |
| 9 | Dailymotion | Baixo | Médio | Baixo | Baixo | Alto | Alto | Alto | Alto |
| ⛔ | Internet Archive sem licença, Apify a raspar IG/TikTok, Spotify API, OutlierKit (sobrepõe-se ao vidIQ), Facebook | | | | | | | | |

### Cenários de custo

| | **A: grátis** | **B: baixo custo** | **C: mais completo** |
|---|---|---|---|
| Ferramentas | Catálogo (Apple, iTunes, RSS, Commons, Dailymotion) + YouTube API + Whisper + gargalhadas + vidIQ Free (150 créditos) + Drive + import vidIQ | A + **vidIQ Boost** + chaves grátis do Podcast Index e do Taddy | B + **Podscan Premium** + **Vizard** (plano com API) |
| Custo mensal | **0 €** | **~19 USD** (Boost; a confirmar no checkout) | **~120 USD + Vizard** (preço da API não confirmado) |
| Fontes | YouTube + todos os podcasts públicos + Commons + Dailymotion | + Instagram, TikTok e X (pelo vidIQ) | + pesquisa de texto em 78 M de episódios |
| Volume de pesquisa | 100 pesquisas/dia no YouTube + RSS sem limite prático | + ~400 chamadas vidIQ/mês | + 2 000 pedidos/dia no Podscan |
| Transcrição | Do editor (grátis) + Whisper (CPU) | Igual + transcrições do YouTube pelo vidIQ (5 créditos) | Igual + transcrições do Podscan |
| Análise AV | Gargalhadas + Whisper locais | + vidIQ Watch (25 créditos) | + Higgsfield/vidIQ para vídeo |
| Ficheiros | Áudio de todos os podcasts; vídeo CC; vídeo YouTube pelo import; Drive | Igual | + clips automáticos por URL (Vizard) |
| Dependência de créditos | Baixa | Média (só para redes sociais) | Média |
| Limite principal | Sem dados de IG/TikTok/X; Whisper lento na CPU | Os créditos acabam se forem usados em pesquisa genérica | Custo; o Vizard não resolve direitos |

**Recomendação de custo:** **A já, e B quando quiseres incluir o Instagram e o TikTok na descoberta.** O C só se justifica se, depois de 3–4 semanas com o A, a pesquisa de texto em transcrições (Podscan) se mostrar o fator que nos limita.

**Não pagar** por duas ferramentas com a mesma função:
- vidIQ ou OutlierKit (não os dois);
- Podscan, Listen Notes ou Taddy pagos (no máximo um);
- Vizard ou Opus (no máximo um).

---

## I. Oportunidades ainda não exploradas

1. **Comentários com timestamps** ("12:34 I'm dying"): a YouTube API dá comentários (commentThreads, 1 unidade). Isto dá os momentos preferidos do público sem analisar o vídeo.
2. **Capítulos dos vídeos** (descrição com 00:00...): os podcasts em vídeo marcam os temas. Leitura grátis pelos metadados da API.
3. **Os clips oficiais dos próprios podcasts** (canais "Clips"): o setup e o payoff já estão cortados. São ótimos para descobrir momentos.
4. **Pesquisa semântica local** nas transcrições: embeddings locais (sentence-transformers) sobre o catálogo, para "histórias sobre celebridades", "partidas", "piores empregos". Grátis, em CPU.
5. **Separação de oradores local** (pyannote): exige aceitar os termos do modelo no Hugging Face (com conta). Não o fiz.
6. **Transcrições do editor em massa**: os feeds Omny/Spreaker/Acast que as publicam entram primeiro na fila. Custo de transcrição zero.
7. **Tops por país noutras plataformas** (Spotify charts públicos, tops do YouTube Podcasts): falta verificar se são acessíveis sem raspagem.
8. **Comédia não anglófona com legendas** (fora dos 5 países): o Brief não restringe; fica para mais tarde.
9. **Velocidade:** a deteção de gargalhadas em CPU é lenta (medido: 18 min para 20 min de áudio, contra 3,6 min do Whisper). Pode-se reduzir com janelas maiores e passo de 2 s, ou fazer primeiro uma triagem pela energia do áudio e só depois correr o AST.

---

## Recomendação final

**A combinação com a maior cobertura e a melhor capacidade de trabalhar com conteúdo:**

1. **Catálogo central multi-fonte** (`catalog.py`): Apple, iTunes, **RSS**, Commons e Dailymotion já a funcionar, e **YouTube Data API** assim que houver chave. Põe à disposição dezenas de milhares de episódios e vídeos, sem créditos.
2. **"Áudio primeiro"**: transcrições do editor, ou Whisper sobre o áudio RSS, mais deteção de gargalhadas. Isto encontra momentos em arquivos completos de podcasts sem gastar créditos.
3. **"Gémeo em vídeo" + router de aquisição**: só os finalistas passam para vídeo, pela via disponível (Commons/CC, Drive, campanha, import vidIQ), com o estado de direitos sempre registado.
4. **vidIQ reposicionado**: créditos só para outliers de Instagram, TikTok e X e para canais semelhantes. O **Boost** é o único upgrade que acrescenta fontes novas.

**Primeira decisão a aprovar:**
- a fase 1 do plano (catálogo + lista de feeds-semente), que é grátis e não precisa de credenciais;
- e a criação da **chave da YouTube Data API** (fase 4).

Não avanço para a implementação definitiva sem a tua aprovação.

---

## Fontes consultadas (29/11/2026)

- YouTube Data API, quota: https://developers.google.com/youtube/v3/determine_quota_cost · search.list: https://developers.google.com/youtube/v3/docs/search/list
- Licenças no YouTube (CC BY): https://support.google.com/youtube/answer/2797468
- Apple tops: https://rss.marketingtools.apple.com · iTunes Search API: https://itunes.apple.com/search
- Wikimedia Commons API: https://commons.wikimedia.org/w/api.php · Internet Archive advancedsearch: https://archive.org/advancedsearch.php
- Dailymotion API: https://api.dailymotion.com
- TikTok Research API, FAQ: https://developers.tiktok.com/doc/research-api-faq
- Spotify, alterações de fevereiro de 2026: https://developer.spotify.com/blog/2026-02-06-update-on-developer-access-and-platform-security
- Twitch, clips: https://dev.twitch.tv/docs/api/clips/
- Podcast Index API: https://github.com/Podcastindex-org/example-code · Taddy, preços: https://taddy.org/developers/pricing · Listen Notes, preços: https://www.listennotes.com/api/pricing/
- Podscan, preços: https://podscan.fm/pricing · MCP: https://podscan.fm/docs/mcp-server
- Apify MCP: https://docs.apify.com/platform/integrations/mcp
- Vizard API, preços: https://docs.vizard.ai/docs/pricing · Opus Clip API: https://help.opus.pro/api-reference/overview
- OutlierKit: https://outlierkit.com/pricing
- vidIQ e Higgsfield: definições das ferramentas MCP e saldos lidos nesta sessão
