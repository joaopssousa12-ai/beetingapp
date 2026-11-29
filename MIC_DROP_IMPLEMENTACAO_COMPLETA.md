# MIC DROP: implementação controlada (documento único)

*29/11/2026. Junta os 5 entregáveis e, no anexo, o código preparado.*

## Índice
1. Decisões de implementação
2. Modelo de pedido de autorização
3. Lista inicial de contactos
4. Registo central de direitos
5. Plano de implementação da YouTube Data API
6. Anexo: código (tools/yt_api)


---

<!-- PARTE 1: MIC_DROP_IMPLEMENTATION_DECISIONS.md -->
# 1. MIC DROP: decisões de implementação

**Data:** 29/11/2026

**Âmbito:**
- direitos;
- YouTube Data API;
- Content Rewards;
- fluxo de produção.

**Nesta tarefa não fiz:**
- envios nem contactos;
- compras;
- projetos Google Cloud nem chaves;
- alterações ao pipeline;
- produção;
- publicações.

### Entregáveis

| Ficheiro | Conteúdo |
|---|---|
| `MIC_DROP_YOUTUBE_API_IMPLEMENTATION_PLAN.md` + `tools/yt_api/` | Arquitetura, código, testes offline, quota |
| `MIC_DROP_CONTENT_AUTHORIZATION_TEMPLATE.md` | Email em inglês, versão para DM, pedido de confirmação, campos a preencher |
| `MIC_DROP_INITIAL_CONTACT_LIST.md` | 14 contactos: 10 com email confirmado, 1 com formulário, 3 por confirmar |
| `MIC_DROP_RIGHTS_REGISTRY.md` | 11 vídeos R1/R2 + 6 R3 + candidatos; todos em DIREITOS POR VERIFICAR |
| este ficheiro | Decisões, dependências, custos, riscos, próximas ações |

**Correção também feita:** a quota do `search.list` no `MIC_DROP_INVESTIGACAO_ALTERNATIVAS.md`. São 100 chamadas/dia num limite próprio, a 1 unidade cada, e não 100 unidades por pesquisa.

---

### 1. O que está pronto

- **Script da API:**
  - pesquisa, canais, detalhes de vídeos, filtros, cache, sem repetidos, registo e travão de quota;
  - testado offline: `OK — offline tests passed`;
  - o `--dry-run` planeia 15 pesquisas + 6 chamadas de canal.
- **Modelo de pedido de autorização** (email, DM e confirmação).
- **Lista de contactos** com fonte verificável para cada um.
- **Registo de direitos** com estados, campos, entradas e opções de decisão.
- **Fluxo operacional**, com as 3 aprovações separadas (secção 6).
- **Checklist do Content Rewards** (secção 5).

### 2. O que depende de credenciais

| Item | O que falta | Quem |
|---|---|---|
| YouTube Data API | Projeto Google Cloud + chave de API restrita, guardada como segredo de rede do ambiente (`X-Goog-Api-Key`, `www.googleapis.com`) | Tu crias a chave; eu abro o formulário seguro, só com aprovação |
| Envio de pedidos | Decidir que conta de email envia (Gmail já ligado ao Claude, só para rascunhos) | Tu |
| Content Rewards | O teu login, para ler os briefs | Tu |

### 3. O que depende de aprovação tua

1. O texto do modelo de pedido (e o nome que assina).
2. Os primeiros 5 contactos e a ordem de envio.
3. A criação de rascunhos no Gmail. Mesmo aprovada, **o envio é sempre feito por ti** ou com uma autorização explícita a cada envio.
4. A política para os vídeos já publicados ou produzidos (registo, opções 1 a 4).
5. A ativação da API e a fase 1 do teste (2 pesquisas).
6. Uma pasta na Drive para guardar as autorizações: `Mic Drop / Direitos / <ID>`.

### 4. Custos previstos

| Item | Custo |
|---|---|
| YouTube Data API | 0 € (quota grátis) |
| Gmail e Drive | 0 € (já ligados) |
| Whisper e pipeline | 0 € |
| Licenças | **Desconhecido.** Alguns titulares (ex.: JFL Distribution, que é uma área comercial) podem pedir pagamento. Nada é aceite sem a tua aprovação. |
| OutlierKit, Podscan, transcrição paga | **Não contratar** nesta fase |

---

### 5. Content Rewards: utilização complementar

#### O que mudou face à experiência Whop (Clipadoo, novembro)

- **Plataforma:**
  - Antes, as campanhas corriam dentro do Whop.
  - Desde agosto de 2026 há uma app própria (contentrewards.com). O Whop só processa os pagamentos.
- **Termos atuais dos clippers** (lidos a 29/11):
  - **§17.1:** a marca dá uma licença *"limited, revocable, non-exclusive… only to create and post the Campaign's Clip"*. **Não serve para construir catálogo.** Não se reutilizam os ficheiros fora da campanha.
  - **§17.2:** somos nós que garantimos ter limpo **a música e todos os direitos de terceiros**.
  - **§17.3:** depois de aprovado, o nosso clip fica licenciado ao CR e à marca de forma **perpétua, mundial, sem royalties e sublicenciável**, incluindo **publicidade paga**, sem mais pagamento.
  - **Instruções da campanha:** cumprimento obrigatório (tags, sons, formato).
  - **Limites de submissão:** as submissões rejeitadas ou apagadas também contam.
- **Consequência:** um clip do Mic Drop, com a nossa marca, pode acabar num anúncio da marca. Antes de aderir, é preciso aceitar isso.

#### Checklist antes de recomendar uma campanha (preencho eu, decides tu)

| # | Verificação | Resultado |
|---|---|---|
| 1 | Conteúdo e marca (quem é, o que vende) | |
| 2 | Termos específicos da campanha (brief completo) | |
| 3 | Direitos concedidos: só a campanha? Prazo? | |
| 4 | Plataformas autorizadas (TT, IG, YT) | |
| 5 | Edição permitida (cortes, legendas, capa, chip, cartão final) | |
| 6 | Monetização permitida e condições | |
| 7 | Obrigações: hashtags, som oficial, branding, menções, horários | |
| 8 | Compatibilidade com o Mic Drop: comédia, 4 pilares, sem mudar a marca, sem conteúdo patrocinado dominante | |
| 9 | Consequência do §17.3, aceite por ti | |
| 10 | Pagamento (CPM, teto, mínimo de views) e comissão de 10 % | |

**Estado registado:** CAMPANHA — LICENÇA LIMITADA, só para esse clip.
**Regra:** não aderir sem a tua aprovação explícita, campanha a campanha.

---

### 6. Fluxo operacional final

| # | Passo | Quem | Resultado / porta |
|---|---|---|---|
| 1 | Descobrir conteúdos e fontes | Claude | `yt_api_search.py` (ou `ytsearch_rel.py` até haver chave) → CSV |
| 2 | Identificar momentos fortes | Claude | Lista curta |
| 3 | Transcrever e localizar (Whisper) | Claude | Tempos por palavra, cortes verificados com rms.py |
| 4 | Avaliar segundo o Master Brief e o Playbook | Claude | Ficha de 17 campos |
| | **🔵 PORTA 1: APROVAÇÃO EDITORIAL** ("o momento é bom para o Mic Drop?") | **Tu** | Aprovado / rejeitado |
| 5 | Verificar o estado no registo de direitos | Claude | Estado atual |
| 6 | Sem autorização → preparar o pedido (modelo + contacto) | Claude prepara, **tu envias** | Pedido registado |
| | **🟢 PORTA 2: AUTORIZAÇÃO DE USO** ("temos os direitos?") | **Titular** + registo | AUTORIZADO, CAMPANHA ou NÃO AUTORIZADO |
| 7 | Obter o ficheiro original por via autorizada (Drive ou campanha) | Claude | Ficheiro na pasta do ID |
| 8 | Produzir | Claude | prod.py |
| 9 | QC técnico e editorial | Claude | qc, joins, music, sheets |
| | **🟠 PORTA 3: APROVAÇÃO DE PUBLICAÇÃO** ("queres publicar este vídeo?") | **Tu** | Sim / alterações |
| 10 | Pedir alterações, se houver | Tu → Claude | Novo render |
| 11 | Publicar à mão | **Tu** | Registo: data e plataforma |

**Regras do fluxo:**
- **Nenhuma porta substitui outra.** Um vídeo aprovado editorialmente continua bloqueado sem a Porta 2. Um vídeo autorizado continua a precisar da Porta 3.
- **Exceção possível, decidida só por ti:** produzir antes da Porta 2, para testar. O vídeo fica marcado "DIREITOS POR VERIFICAR — não publicar".

---

### 7. Riscos e limitações

- **Respostas lentas ou inexistentes:** é provável que respondam menos de metade. Por isso a lista tem 14 contactos, e é preciso continuar a descobrir mais.
- **Pode responder quem não controla os direitos.** Um apresentador ou um agente pode não controlar as imagens de uma estação. O modelo pergunta isto explicitamente.
- **Licenças pagas:** as distribuidoras (JFL) podem cobrar. Decide-se caso a caso.
- **Os vídeos já publicados continuam em DIREITOS POR VERIFICAR** até haver resposta. Pode haver reivindicações de Content ID.
- **Penalização de "conteúdo não original"** (IG e TikTok): mesmo com autorização, a recomendação pode ser limitada (lição do Clipadoo). A edição própria do Mic Drop mitiga isto, mas não elimina o risco.
- **API:**
  - 100 pesquisas por dia;
  - os handles de canal ainda não foram confirmados;
  - os dados são só metadados: a API não dá ficheiros nem transcrições.
- **Contactos por confirmar:** Hamish & Andy, Jimmy Carr, Armchair Expert, Graham Norton.

---

### 8. Próximas ações, por ordem de prioridade

1. **Aprovar o modelo de pedido e os 5 primeiros contactos:**
   - Modern Wisdom;
   - Off The Kerb;
   - JFL Distribution;
   - This Past Weekend;
   - Gianmarco Soresi.
2. **Decidir que conta envia e se preparo rascunhos no Gmail.** O envio é sempre feito por ti.
3. **Criar a chave da YouTube Data API** e autorizar a fase 1 do teste (2 pesquisas).
4. **Confirmar quais dos 11 vídeos já foram publicados**, para atualizar o registo.
5. **Decidir a política** para a Ronda 3 (registo, opções 1 a 4).
6. Mandar-me briefs de campanhas CR de comédia, quando aparecerem, para avaliação com a checklist.
7. Confirmar os contactos em falta (Hamish & Andy, Jimmy Carr), abrindo os sites no teu browser.

---

### Recomendação: a primeira ação a aprovar

**Aprova o modelo de pedido e o envio ao Modern Wisdom** (jonathan@chriswillx.com).

Porquê este:
- **O R3-06 já está produzido**, com a música removida. Uma resposta positiva dá-nos o **primeiro vídeo AUTORIZADO** e valida o processo de ponta a ponta: pedido → resposta → registo → publicação.
- É um **podcast independente** e provavelmente controla os próprios direitos. Tem a maior probabilidade de dar um sim limpo.
- É do **Pilar 4**, a prioridade que definiste.

Logo a seguir:
- Off The Kerb: um só contacto cobre o Rob Beckett, o Michael McIntyre e vários outros comediantes britânicos;
- a chave da API, que é grátis e rápida e torna a descoberta estável.

Aguardo a tua aprovação antes de qualquer ação.

---

<!-- PARTE 2: MIC_DROP_CONTENT_AUTHORIZATION_TEMPLATE.md -->
# 2. MIC DROP: modelo de pedido de autorização

**Data:** 29/11/2026
**Estado:** rascunho para aprovação. **Nada foi enviado e não criei rascunhos no Gmail.**

### Como usar

- Campos entre `[colchetes]` = a personalizar em cada envio (ver a lista no fim).
- **Remetente:** a conta de email do Mic Drop. Decides tu qual.
- **Guardar todas as respostas.** O email de resposta é a prova documental que fica no registo de direitos.
- Se a resposta for curta ("sure, go ahead"), mandar o **pedido de confirmação** da secção 3. Assim a autorização fica clara sobre o que está a ser autorizado.

---

### 1. Email completo (EN)

**Subject:** Clip permission request: [Show / Creator name] × Mic Drop

> Hi [First name / team],
>
> I run **Mic Drop**, an independent comedy and entertainment page on TikTok, Instagram and YouTube Shorts ([@themicdrop.tv](https://www.tiktok.com/@themicdrop.tv) · [YouTube @themicdrop_tv](https://www.youtube.com/@themicdrop_tv)). We share the best moments from stand-up, podcasts, talk shows and great stories, always cut so the setup and the payoff land properly.
>
> We're big fans of [show/creator] and would love your permission to feature some of your moments. Specifically, we'd like to:
>
> - pick specific moments from [your episodes / specials / channel — or: "this video: [link]"];
> - edit them into short vertical clips (usually 1–3 minutes) with our own captions, title card and graphics;
> - post them on TikTok, Instagram Reels and YouTube Shorts;
> - credit [show/creator] on screen and in the caption, and tag your accounts;
> - monetise the clips through the platforms' standard programmes, **only if you're comfortable with that** (happy to agree to no monetisation instead).
>
> If you're open to it, high-quality original files (or a shared folder) would help the clips look their best, but it's not essential.
>
> So we have it clearly in writing, could you confirm:
>
> 1. that you (or your company) control the rights to this content, or point us to whoever does (network, distributor, production company);
> 2. that the permission is **non-exclusive**, for **TikTok, Instagram and YouTube**, including **editing, cutting, captions and graphics**;
> 3. whether **monetisation** is allowed;
> 4. the **territory** (we assume worldwide) and **duration** (e.g. ongoing until withdrawn);
> 5. how you'd like to be **credited**;
> 6. what happens if you withdraw permission. We'd suggest: no new clips after notice, and we remove existing ones within [7] days if you ask;
> 7. anything that needs **separate clearance**: music, guests, footage or images owned by third parties.
>
> We'll never present clips as official content or alter the meaning of what's said. If there's anything you'd rather we avoid (topics, guests, episodes), just tell us.
>
> Thanks a lot for considering it. Happy to answer any questions or jump on a quick call.
>
> Best,
> [Name]
> Mic Drop · [email] · [link to the page]

---

### 2. Versão curta para DM (primeiro contacto)

> Hi [name]! I run Mic Drop (@themicdrop.tv), an independent comedy page on TikTok, IG and YT Shorts. We'd love your permission to post short, captioned clips of [show/creator] with full credit to you. Could I email you (or your team) the details? Is there a best address for this? 🙏

**Se pedirem os detalhes logo na DM:**

> Short version: we pick a moment, cut it vertical (1–3 min), add captions and our title card, credit and tag you, and post on TikTok/IG/YT Shorts. Non-exclusive. We can skip monetisation if you prefer, and we'll remove anything on request. Do you control the rights to the footage, or should I ask someone else?

---

### 3. Pedido de confirmação (quando a resposta for vaga)

> Thanks so much! Just so we have it on record, could you reply "confirmed" to the following?
> Non-exclusive permission for Mic Drop to edit and post clips of [content] on TikTok, Instagram and YouTube (incl. captions/graphics), [with / without] monetisation, worldwide, until withdrawn. Credit as "[credit]". If permission is withdrawn, we stop new clips and remove existing ones within [7] days on request. This covers the rights you control; [music / guests / third-party footage] are excluded unless stated.

---

### 4. Campos a personalizar

| Campo | Exemplo | Notas |
|---|---|---|
| `[Show / Creator name]` | Modern Wisdom | — |
| `[First name / team]` | Jonathan | Só quando o nome está confirmado no site oficial |
| `[your episodes / specials / channel]` ou `[link]` | link do episódio | **Recomendado: pedir para o catálogo e citar 1 ou 2 exemplos concretos** |
| `[7]` | 7 | Prazo para retirar os clips |
| `[Name]`, `[email]` | — | Decides tu o remetente |
| Monetização | com ou sem | Pedir com, aceitar sem |
| `[credit]` | "🎙 Modern Wisdom" | — |

### 5. Cuidados

- **Quem responde pode não controlar todos os direitos.** Uma estação de TV, uma distribuidora ou uma plataforma (Netflix, BBC, ABC, JFL) pode ser a dona das imagens. O ponto 1 do email serve para isso. Uma resposta do apresentador **não cobre** imagens de uma estação.
- **Elementos de terceiros:** música (ex.: Phil Collins no R3-06), excertos de filmes, convidados. Uma autorização geral pode excluí-los. Registar sempre o que fica excluído.
- **Não prometer** visualizações, promoção paga nem exclusividade.
- **Não enviar em massa.** Personalizar cada email (1 ou 2 frases sobre o momento concreto).
- **Na Europa (RGPD):** contactamos endereços profissionais publicados para este fim. Não guardamos mais do que o necessário (nome, email e resposta) no registo de direitos.

---

<!-- PARTE 3: MIC_DROP_INITIAL_CONTACT_LIST.md -->
# 3. MIC DROP: lista inicial de contactos para autorização

**Data:** 29/11/2026

**Como foi verificada:**
- Cada contacto marcado com ✅ foi lido por mim **no site oficial**, na página indicada, nesta data.
- Não inventei nenhum endereço.
- Os que não consegui confirmar estão marcados com ⚠️.

**Estado:** para aprovação. **Nada foi enviado.**

**Importante:** quase todos os emails públicos são de **booking, imprensa ou parcerias**, não de licenciamento. O primeiro email serve para chegar à pessoa certa, e o modelo de pedido já pergunta quem controla os direitos.

---

### Resumo por prioridade

| # | Nome | País | Pilar | Contacto | Verificado | Prioridade |
|---|---|---|---|---|---|---|
| 1 | Just For Laughs Distribution | 🇨🇦 | 1 | Carlos.Pacheco@hahaha.com | ✅ | **Alta** |
| 2 | Off The Kerb Productions | 🇬🇧 | 1 / 2 | info@offthekerb.co.uk | ✅ | **Alta** |
| 3 | Modern Wisdom (Chris Williamson) | 🇬🇧 | 4 | jonathan@chriswillx.com | ✅ (parcerias) | **Alta** |
| 4 | Gianmarco Soresi | 🇺🇸 | 1 (crowd work) | Mosaic: tsilbermann@mosaicny.com · mmandel@mosaicla.com | ✅ | **Alta** |
| 5 | This Past Weekend (Theo Von) | 🇺🇸 | 2 / 3 | tpwproducer@gmail.com | ✅ | **Alta** |
| 6 | Don't Tell Comedy | 🇺🇸 | 1 | support@donttellcomedy.com | ✅ (apoio geral) | Média |
| 7 | Louis Theroux (podcast) | 🇬🇧 | 4 | KBJ Management: general@kbjmanagement.co.uk | ✅ | Média |
| 8 | Mindhouse (produtora do Louis Theroux) | 🇬🇧 | 4 | info@mindhouse.co.uk | ✅ | Média |
| 9 | Nate Bargatze / Nateland | 🇺🇸 | 1 | questions@natebargatze.com | ✅ (geral) | Média |
| 10 | Dry Bar Comedy | 🇺🇸 | 1 | support@drybarcomedy.com | ✅ (apoio) | Média |
| 11 | Off Menu (Plosive) | 🇬🇧 | 2 | Só formulário | ✅ formulário | Média |
| 12 | Sam Morril | 🇺🇸 | 1 (crowd work) | WME: MBerkowitz@WMEAgency.com (bookings) | ✅ (booking) | Baixa |
| 13 | Hamish & Andy | 🇦🇺 | 2 | ⚠️ Não confirmado: o site bloqueia o acesso automático | ⚠️ | Média |
| 14 | Jimmy Carr | 🇬🇧 | 1 | ⚠️ Não confirmado: o site não mostra um email de contacto | ⚠️ | Média |

10 contactos têm email confirmado no site oficial, 1 tem apenas formulário oficial e 3 não foram confirmados.

---

### Fichas

#### 1. Just For Laughs Distribution
- **País:** Canadá.
- **Categoria:** Pilar 1 (stand-up). É a fonte do R3-04 (Nate Bargatze).
- **Site:** https://justforlaughsdistribution.com/contact/. A ligação vem do site oficial hahaha.com.
- **Contacto:** Carlos.Pacheco@hahaha.com ✅
- **Pessoa:** Carlos Pacheco, *Director, Digital media and distribution*.
  - Alternativa: Nicolas Holst-Roy, *International & Domestic Sales*, Nicolas.Holst-Roy@hahaha.com.
  - Geral: info@justforlaughsdistribution.com.
- **Porquê:** é a divisão que **licencia** o catálogo do JFL (stand-up, galas, sketches). É o melhor contacto da lista para obter uma licença verdadeira, mas pode ser **paga**.
- **Prioridade:** Alta.

#### 2. Off The Kerb Productions
- **País:** Reino Unido.
- **Categoria:** Pilar 1 e Pilar 2.
- **Site:** https://www.offthekerb.com. O email aparece no rodapé.
- **Contacto:** info@offthekerb.co.uk ✅
- **Pessoa:** equipa geral.
- **Porquê:**
  - Agencia o **Rob Beckett** (R3-02), o **Michael McIntyre** (R1-C02) e o **Josh Widdicombe**, e também Romesh Ranganathan, Russell Kane, Rosie Jones e Tom Allen. Todos aparecem na lista de artistas do site.
  - Um só contacto cobre vários comediantes britânicos.
- **Atenção:** as imagens de *Live at the Apollo* são provavelmente da **BBC**. A agência pode autorizar o material do próprio comediante, mas não as gravações da BBC.
- **Prioridade:** Alta.

#### 3. Modern Wisdom
- **País:** Reino Unido.
- **Categoria:** Pilar 4 (histórias e conversas). É a fonte do R3-06.
- **Site:** https://chriswillx.com/contact/
- **Contacto:** jonathan@chriswillx.com ✅. O site indica-o para *"brands interested in partnering"*. Há também um formulário.
- **Pessoa:** Jonathan, da equipa de parcerias.
- **Porquê:** o R3-06 já está produzido, e o podcast é independente, por isso o próprio canal deve controlar os direitos. A música do Phil Collins já foi removida.
- **Prioridade:** Alta.

#### 4. Gianmarco Soresi
- **País:** EUA.
- **Categoria:** Pilar 1 (crowd work).
- **Site:** https://gianmarcosoresi.com
- **Contacto (agência de management, Mosaic):** ✅
  - Tovah Silbermann, tsilbermann@mosaicny.com;
  - Molly Mandel, mmandel@mosaicla.com.

  Também há agentes de digressão na WME e assessoria de imprensa (Sechel PR), mas não são os contactos certos para isto.
- **Porquê:**
  - Comediante de crowd work que **publica e controla os próprios clips** no YouTube. É provável que seja dono do material.
  - Tem um especial na Netflix a 3/12. O material da Netflix fica **excluído**.
- **Prioridade:** Alta.

#### 5. This Past Weekend (Theo Von)
- **País:** EUA.
- **Categoria:** Pilar 2 e Pilar 3. É a fonte do R2-01 (Gretzky).
- **Site:** https://www.theovon.com
- **Contacto:** tpwproducer@gmail.com ✅, indicado como *"Podcast Inquiries"*.
- **Pessoa:** produtor do podcast.
- **Porquê:**
  - Podcast independente com um volume enorme de histórias de convidados.
  - O R2-01 já foi produzido com material do canal Theo Von Clips.
- **Prioridade:** Alta.

#### 6. Don't Tell Comedy
- **País:** EUA.
- **Categoria:** Pilar 1. É a fonte do R1-C01 (Lucas Connolly) e do R1-C06 (Gary Simons).
- **Site:** https://www.donttellcomedy.com/contact/
- **Contacto:** support@donttellcomedy.com ✅. É um email de apoio geral; o formulário não tem nenhuma categoria de licenciamento.
- **Porquê:**
  - Produtora dos sets.
  - Dois vídeos já produzidos dependem dela.
- **Prioridade:** Média. O canal é de apoio ao cliente e a resposta pode demorar.

#### 7. Louis Theroux
- **País:** Reino Unido.
- **Categoria:** Pilar 4 (prioridade de investigação definida a 29/11).
- **Site:** https://www.louistheroux.com/contact
- **Contacto:** general@kbjmanagement.co.uk ✅, indicado como *"Broadcast Agent: KBJ Management"*.
- **Prioridade:** Média.

#### 8. Mindhouse
- **País:** Reino Unido.
- **Categoria:** Pilar 4.
- **Site:** https://mindhouse.co.uk
- **Contacto:** info@mindhouse.co.uk ✅
- **Porquê:** é a produtora do Louis Theroux e a provável dona das gravações do podcast. Contactar em paralelo com a KBJ, ou depois de ela responder.
- **Prioridade:** Média.

#### 9. Nate Bargatze / Nateland
- **País:** EUA.
- **Categoria:** Pilar 1.
- **Site:** https://nateland.com
- **Contacto:** questions@natebargatze.com ✅ (*"Contact Us"*).
- **Porquê:**
  - Tem conteúdo próprio (o podcast Nateland e os especiais).
  - O clip do R3-04 é do JFL, por isso esse vídeo depende do contacto n.º 1.
- **Prioridade:** Média.

#### 10. Dry Bar Comedy
- **País:** EUA.
- **Categoria:** Pilar 1.
- **Site:** https://www.drybarcomedy.com/contact/support
- **Contacto:** support@drybarcomedy.com ✅
- **Porquê:**
  - Catálogo enorme de stand-up limpo, em alta qualidade.
  - Não confirmei a existência de um programa de licenciamento: o endereço /licensing reencaminha para o catálogo.
- **Prioridade:** Média.

#### 11. Off Menu (Plosive)
- **País:** Reino Unido.
- **Categoria:** Pilar 2. É a fonte do R2-05.
- **Site:** https://www.offmenupodcast.co.uk/contact
- **Contacto:** só o formulário ✅. Não encontrei email público.
  - Na página da Plosive (https://www.plosive.co.uk/contact) também não aparece email no código-fonte.
- **Porquê:** o R2-05 já está produzido.
- **Atenção:** a página da Plosive diz que não aceitam ideias de podcast não solicitadas. Isso não se aplica a um pedido de licença, mas indica que a resposta é incerta.
- **Prioridade:** Média.

#### 12. Sam Morril
- **País:** EUA.
- **Categoria:** Pilar 1 (crowd work).
- **Site:** https://www.sammorril.com/contact
- **Contacto:** ✅ apenas da WME:
  - bookings: Mike Berkowitz, MBerkowitz@WMEAgency.com;
  - TV/Film: Allysa Bauer, ABauer@WMEAgency.com.

  Nenhum dos dois é de licenciamento digital.
- **Prioridade:** Baixa, até encontrarmos o contacto do management.

#### 13. Hamish & Andy ⚠️
- **País:** Austrália.
- **Categoria:** Pilar 2 (rádio). É a fonte do R3-03.
- **Site:** https://www.hamishandandy.com. O acesso automático devolve 403.
- **Contacto:** **não confirmado.**
- **O que falta:** abrires o site no teu browser e ver a página de contacto. Alternativa: uma DM à conta oficial, com a versão curta do modelo.
- **Prioridade:** Média.

#### 14. Jimmy Carr ⚠️
- **País:** Reino Unido.
- **Categoria:** Pilar 1. É a fonte do R1-C03 e do C05.
- **Site:** https://www.jimmycarr.com. Só tem um formulário de newsletter.
- **Contacto:** **não confirmado.**
- **O que falta:** encontrar o agente ou o management no site oficial ou nas redes oficiais.
- **Prioridade:** Média.

---

### Fontes já usadas e ainda sem contacto (para o registo de direitos)

- **Armchair Expert** (R2-04): armchairexpertpod.com não tem página de contacto (404). ⚠️
- **The Graham Norton Show** (R3-01): o site oficial não respondeu. Fica a hipótese BBC / So Television. ⚠️
- **Jimmy Kimmel Live** (R2-03): ABC / Disney. Não procurei contacto: a probabilidade de conseguir uma autorização é baixa.
- **Netflix Is A Joke / I Think You Should Leave** (R3-05): Netflix. Não procurei contacto, pela mesma razão.

**Ordem sugerida para os primeiros envios** (depois da tua aprovação):
1. Modern Wisdom (R3-06 já produzido);
2. Off The Kerb (Beckett e McIntyre);
3. JFL Distribution;
4. This Past Weekend;
5. Gianmarco Soresi.

---

<!-- PARTE 4: MIC_DROP_RIGHTS_REGISTRY.md -->
# 4. MIC DROP: registo central de direitos

**Criado a:** 29/11/2026
**Regra:** sem evidência documental de autorização, o estado é sempre **DIREITOS POR VERIFICAR**.
- Aprovação editorial ≠ autorização de uso ≠ aprovação de publicação.
- Conseguir o ficheiro ≠ ter autorização.
- Estar num canal oficial ≠ ter autorização para republicar.

### Estados possíveis

| Estado | Quando se usa |
|---|---|
| **AUTORIZADO** | Existe autorização documentada e suficientemente clara para o uso pretendido |
| **CAMPANHA — LICENÇA LIMITADA** | Autorização válida só dentro dos termos de uma campanha específica |
| **DIREITOS POR VERIFICAR** | Não existe evidência suficiente de autorização |
| **NÃO AUTORIZADO** | Uso expressamente recusado ou não permitido |

### Campos de cada entrada

ID · Ficheiro · Criador/programa · Link da fonte · Pilar · Concedido por · Evidência (link do email ou documento) · Plataformas · Edição · Monetização · Território · Duração · Atribuição · Música e terceiros · Data da autorização · Revogação ou expiração · Observações · **Estado** · Publicado? (data e plataforma)

> A evidência fica guardada como email arquivado ou PDF na Drive (pasta proposta: `Mic Drop / Direitos / <ID>`). Neste ficheiro só fica o link.

---

### Registo (estado a 29/11/2026)

**Nas tabelas seguintes**, as colunas *Concedido por, Evidência, Plataformas, Edição, Monetização, Território, Duração* e *Data da autorização* estão todas como **"—"**, porque **não existe nenhuma autorização**.
- Para todos os vídeos, *Atribuição* = chip no ecrã com o nome do criador ou programa.
- *Publicado?* = **desconhecido.** Tu publicas à mão. Confirma quais já saíram para eu atualizar.

#### Rondas 1 e 2 (11 vídeos)

| ID | Ficheiro | Criador/programa | Fonte | Pilar | Titular provável (a confirmar) | Música e terceiros | Estado |
|---|---|---|---|---|---|---|---|
| R1-C01 | R1_C01_LucasConnolly_MagicCards.mp4 | Lucas Connolly × Don't Tell Comedy | https://www.youtube.com/watch?v=XMcscgQcB14 | 1 | Don't Tell Comedy (produtora) + o comediante | Nada identificado | **DIREITOS POR VERIFICAR** |
| R1-C02 P1 | R1_C02_McIntyre_SilentLetterDay_P1.mp4 | Michael McIntyre | https://www.youtube.com/watch?v=sOUqHr9tcVY | 1 | **BBC** (há grafismo da BBC no vídeo) e/ou McIntyre (agência: Off The Kerb) | Grafismo da BBC | **DIREITOS POR VERIFICAR** |
| R1-C02 P2 | R1_C02_McIntyre_SilentLetterDay_P2.mp4 | Michael McIntyre | idem | 1 | idem | idem; há passagens [NC] por rever | **DIREITOS POR VERIFICAR** |
| R1-C03 | R1_C03_JimmyCarr_SpareAThought.mp4 | Jimmy Carr | https://www.youtube.com/watch?v=Zj8VtU1XyIY | 1 | Jimmy Carr / produtora do especial | Nada identificado | **DIREITOS POR VERIFICAR** |
| R1-C06 | R1_C06_GarySimons_TipToTip.mp4 | Gary Simons × Don't Tell Comedy | https://www.youtube.com/watch?v=u0M0FpOHxNk | 1 | Don't Tell Comedy + o comediante | NC por rever (Selma/Montgomery) | **DIREITOS POR VERIFICAR** |
| R2-01 | R2_01_Gretzky_HulkHogan.mp4 | Wayne Gretzky × This Past Weekend (Theo Von) | https://www.youtube.com/watch?v=BP8Lwcra2Oc (canal Theo Von Clips) | 3 | This Past Weekend | Nada identificado | **DIREITOS POR VERIFICAR** |
| R2-03 P1 | R2_03_NathanFielder_P1.mp4 | Nathan Fielder × Jimmy Kimmel Live | https://www.youtube.com/watch?v=bJbXsnFKGaU | 3 | **ABC / Jimmy Kimmel Live** | — | **DIREITOS POR VERIFICAR** |
| R2-03 P2 | R2_03_NathanFielder_P2.mp4 | idem | idem | 3 | idem | A frase final ("a human remains") está por confirmar | **DIREITOS POR VERIFICAR** |
| R2-04 P1 | R2_04_ChuckLorre_RandyNewman_P1.mp4 | Chuck Lorre × Armchair Expert | https://www.youtube.com/watch?v=CIfzb3dIIk8 | 3 | Armchair Expert (distribuidor por confirmar) | Menções a canções do Randy Newman, faladas e não tocadas (a confirmar) | **DIREITOS POR VERIFICAR** |
| R2-04 P2 | R2_04_ChuckLorre_RandyNewman_P2.mp4 | idem | idem | 3 | idem | idem | **DIREITOS POR VERIFICAR** |
| R2-05 | R2_05_OffMenu_BornInABubble.mp4 | Off Menu | https://www.youtube.com/watch?v=r2NxhVc11so | 2 | Plosive Ltd | Nada identificado | **DIREITOS POR VERIFICAR** |

#### Ronda 3 (6 produzidos, não publicados)

| ID | Ficheiro | Criador/programa | Fonte | Pilar | Titular provável (a confirmar) | Música e terceiros | Estado |
|---|---|---|---|---|---|---|---|
| R3-01 | R3_01_GregDavies_WorstSchoolDay.mp4 | Greg Davies × The Graham Norton Show | https://www.youtube.com/watch?v=yuXGpUR7fXA | 3 | **BBC / So Television** | Outros convidados (Ryan Gosling) aparecem em imagem | **DIREITOS POR VERIFICAR** |
| R3-02 | R3_02_RobBeckett_FourFingers.mp4 | Rob Beckett × Live at the Apollo | https://www.youtube.com/watch?v=3ptARukPDOA | 1 | **BBC** (gravações); Beckett é agenciado pela Off The Kerb | Público identificável (crowd work) | **DIREITOS POR VERIFICAR** |
| R3-03 | R3_03_HamishAndy_FakeReference.mp4 | Hamish & Andy | https://www.youtube.com/watch?v=SoZ41i2dSIw | 2 | Hamish & Andy (empresa própria, a confirmar) | **Terceiros em chamada** (o "James" e o empregador); uma partida telefónica envolve pessoas reais | **DIREITOS POR VERIFICAR** |
| R3-04 | R3_04_NateBargatze_WorstTimeTraveler.mp4 | Nate Bargatze × Just For Laughs | https://www.youtube.com/watch?v=o5X1m16-Jvc | 1 | **Just For Laughs** (JFL Distribution) | Nada identificado | **DIREITOS POR VERIFICAR** |
| R3-05 | R3_05_ITYSL_HotDogCar.mp4 | I Think You Should Leave (Tim Robinson) | https://www.youtube.com/watch?v=WLfAf8oHrMo (Netflix Is A Joke) | 3 | **Netflix** | — | **DIREITOS POR VERIFICAR** |
| R3-06 | R3_06_ModernWisdom_PhilCollins.mp4 | Modern Wisdom | https://www.youtube.com/watch?v=CREP7tthbhk | 4 | Modern Wisdom (Chris Williamson) | **A música do Phil Collins foi removida** (classificador: máx. 0,07). A história fala de terceiros reais. | **DIREITOS POR VERIFICAR** |

#### Candidatos da Ronda 3 não produzidos (para referência)

| ID | Candidato | Estado de direitos | Estado editorial |
|---|---|---|---|
| R3-07 | Key & Peele, "Judge Jessie" | DIREITOS POR VERIFICAR (provavelmente Comedy Central / Paramount) | Alternativa do Pilar 3, não autorizada para produção |
| C05 | Jimmy Carr, "wells in Africa" | DIREITOS POR VERIFICAR | Alternativa aprovável, ≥ 5/12, não autorizada |
| R3-08 … R3-17 | ver `MIC_DROP_CANDIDATOS_RONDA_3.md` | DIREITOS POR VERIFICAR | Alternativas |

---

### Leitura do risco (para decisão, sem alterar nada)

**Risco mais alto** (as imagens são de uma estação ou plataforma grande, que costuma reclamar direitos através do Content ID):
- R3-01 (BBC/So TV);
- R3-02 (BBC);
- R1-C02 (BBC);
- R2-03 (ABC);
- R3-05 (Netflix).

**Risco médio** (produtora independente, mais aberta a pedidos):
- R1-C01 e R1-C06 (DTC);
- R3-04 (JFL);
- R2-04 (Armchair).

**Risco mais baixo / pedido mais viável** (criador independente que controla o próprio material):
- R3-06 (Modern Wisdom);
- R2-01 (This Past Weekend);
- R2-05 (Off Menu);
- R3-03 (Hamish & Andy);
- R1-C03 (Jimmy Carr, canal próprio).

#### Opções para os vídeos já produzidos ou publicados (decisão tua; não fiz nada)

1. **Pedir autorização com efeito retroativo** aos titulares dos vídeos já publicados, usando o modelo. Não se retira nada entretanto.
2. **Não publicar** os vídeos da Ronda 3 de risco alto até haver autorização. Publicar primeiro os de risco mais baixo, já com o pedido feito.
3. **Aceitar o risco** em vídeos concretos. Fica registado aqui como decisão tua, e o estado mantém-se "DIREITOS POR VERIFICAR".
4. **Reação a reclamações** (Content ID, denúncia): se chegar uma reclamação, regista-se aqui e decide-se caso a caso: retirar, contestar com autorização ou aceitar a reivindicação.

---

### Histórico de alterações

| Data | ID | Alteração | Evidência |
|---|---|---|---|
| 29/11/2026 | todos | Registo criado; todos os vídeos em DIREITOS POR VERIFICAR | — |

---

<!-- PARTE 5: MIC_DROP_YOUTUBE_API_IMPLEMENTATION_PLAN.md -->
# 5. MIC DROP: plano de implementação da YouTube Data API

**Data:** 29/11/2026
**Estado:** código preparado e testado só offline. Não fiz nenhum pedido à API, não há chave e o sistema atual não foi alterado.

**Código:**
- `tools/yt_api/yt_api_search.py`: o script.
- `tools/yt_api/presets.json`: as pesquisas pré-definidas.
- `tools/yt_api/test_offline.py`: o teste com respostas simuladas.

---

### 1. Quota: valores oficiais (confirmados a 29/11/2026)

Fontes: [determine_quota_cost](https://developers.google.com/youtube/v3/determine_quota_cost) e [search.list](https://developers.google.com/youtube/v3/docs/search/list). As duas páginas dizem "Last updated 2026-11-12 UTC".

| Método | Onde conta | Custo | Limite |
|---|---|---|---|
| **search.list** | Limite próprio ("Search Queries") | **1 por chamada** | **100 chamadas/dia.** Cada página adicional é uma chamada. |
| videos.list | Quota geral | 1 | 10 000 unidades/dia, partilhadas por todos os outros métodos |
| channels.list | Quota geral | 1 | idem |
| playlistItems.list | Quota geral | 1 | idem |
| captions.list | Quota geral | 50 | Não é usado |

- A quota é reposta à meia-noite, hora do Pacífico.
- Pedidos inválidos também consomem quota.
- **Correção:** o relatório anterior (`MIC_DROP_INVESTIGACAO_ALTERNATIVAS.md`) dizia "100 unidades por pesquisa". Estava errado e já está corrigido no próprio ficheiro.

**O que isto dá na prática:**
- até 100 pesquisas por dia;
- uma pesquisa típica = 1 chamada de pesquisa + 1 chamada de videos.list por cada 50 resultados.

---

### 2. Sistema atual: o que temos e onde falha

| Script | O que faz | Limitações |
|---|---|---|
| `scratchpad/tools/ytsearch_rel.py` | Faz curl à página de resultados do YouTube e lê o `ytInitialData` | **Frágil:** depende do HTML interno, que muda sem aviso. **Metadados pobres:** views e datas em texto ("2.3M views", "3 weeks ago"), sem gostos nem comentários e com a duração só em texto. **Sem filtros reais** além do parâmetro `SP` da página. **Só ~20 resultados**, sem paginação. Pode esbarrar em verificações anti-bot, que **não contornamos**. Sem registo nem cache. |
| `ytsearch.py` | O mesmo, ordenado por data | Idem |
| `ytchan.py` | Lê o separador "videos" de um canal | Idem. O formato `lockupViewModel` já mudou uma vez. |
| `ytshorts.py` | Shorts de um canal | Idem |

**O que vale a pena manter:**
- o formato de saída (id | título | canal | views | data | duração), que lemos rapidamente;
- a pesquisa por canal;
- a ordenação por data;
- a rapidez.

Tudo isto é preservado no script novo.

---

### 3. Arquitetura do script novo

```
presets.json ─┐
              ├─> search.list (1 chamada por página) ─────────┐
              └─> channels.list ─> playlistItems.list ────────┤  (lista de vídeos, sem repetidos)
                                                              v
                     state/seen_ids.json (vídeos já vistos noutras execuções são ignorados)
                                                              v
                     videos.list (até 50 vídeos por chamada, 1 unidade)
                                                              v
                     filtros (duração, views, views/dia, data, termos excluídos, HD)
                                                              v
                     state/results_<UTC>.jsonl + .csv   (ordenados por views/dia)
     state/quota_log.jsonl ← uma linha por chamada · state/cache/ ← resultados guardados
```

**Decisões de desenho:**

1. **Canais sem gastar pesquisas.**
   - Para os vídeos recentes de um canal, a documentação oficial recomenda não usar search.list.
   - Em vez disso, uso `channels.list` (pelo @handle) + `playlistItems.list` da playlist de uploads.
   - Custa 1 + 1 unidade da quota geral. As 100 pesquisas diárias ficam livres.
2. **Sem repetições:**
   - uma cache de 72 h para pesquisas iguais e de 24 h para canais;
   - `seen_ids.json` impede pedir de novo os detalhes de vídeos já vistos;
   - os IDs repetidos entre pesquisas são removidos antes de pedir detalhes.
3. **Travão de quota:**
   - por defeito, o script para aos 90 pedidos de pesquisa e às 9000 unidades (variáveis `YT_CAP_SEARCH` e `YT_CAP_GENERAL`);
   - verifica o limite **antes** de cada chamada.
4. **Registo de quota (`quota_log.jsonl`):**
   - cada linha regista a hora, o dia (hora do Pacífico), o método, o limite usado, as unidades, o código HTTP, o número de resultados e os parâmetros;
   - os parâmetros nunca incluem a chave;
   - `--quota` mostra o total gasto no dia.
5. **Autenticação:**
   - a chave vai no cabeçalho `X-Goog-Api-Key`;
   - a forma recomendada é guardá-la como **segredo de rede do ambiente** (host `www.googleapis.com`, cabeçalho `X-Goog-Api-Key`), e o proxy injeta-a;
   - assim a chave nunca aparece no chat, no código nem no git.
6. **Direitos:**
   - cada resultado sai com `rights_status = "DIREITOS POR VERIFICAR"` e `editorial_status = "POR AVALIAR"`;
   - os campos `license` (`youtube` ou `creativeCommon`) e `licensed_content` são **apenas metadados, não autorização**.
7. **O que o script não faz:** não descarrega vídeos, áudio nem legendas; não obtém ficheiros; não contorna nada. A API **não** dá ficheiros originais nem transcrições de vídeos de terceiros.

**Filtros disponíveis:**

| Tipo | Filtros |
|---|---|
| Na pesquisa (API) | `videoDuration` (short < 4 min, medium 4–20 min, long > 20 min), `publishedAfter`/`Before`, `regionCode`, `relevanceLanguage`, `order` (relevance, date, viewCount, rating), `channelId`, `videoLicense=creativeCommon` |
| Locais | duração mínima e máxima em segundos, views mínimas, views/dia, termos excluídos, só HD |

**Campos de saída (CSV/JSONL):**
- video_id, url, title, channel, channel_id, published, duration_s, definition;
- has_captions, licensed_content, license, embeddable;
- views, likes, comments, views_per_day;
- default_audio_lang, tags, preset, pillar, country, query;
- rights_status, editorial_status.

**Pesquisas pré-definidas (`presets.json`):**
- standup_us, standup_uk, standup_ie, standup_au, standup_ca;
- crowdwork, talkshow_stories, sketch, podcast_stories;
- channels_watchlist: Modern Wisdom, Don't Tell Comedy, Just For Laughs, Theo Von, Off Menu e Hamish & Andy.

Os @handles da watchlist **ainda não foram confirmados pela API**. Um handle errado devolve uma lista vazia, sem erro e com custo de 1 unidade.

---

### 4. Comparação com o sistema atual

| | ytsearch_rel.py (atual) | yt_api_search.py (novo) |
|---|---|---|
| Estabilidade | Depende do HTML do YouTube | API oficial com versão |
| Metadados | Texto aproximado | Números exatos: views, gostos, comentários, duração ISO, HD, legendas |
| Filtros | Quase nenhuns | Duração, data, região, língua, ordem, views, views/dia, termos |
| Resultados por pesquisa | ~20 | Até 50 por página, com paginação |
| Canais | Raspagem do separador | channels + playlistItems, sem gastar pesquisas |
| Custo | 0 | 0, dentro da quota grátis |
| Limite | Bloqueio anti-bot imprevisível | 100 pesquisas/dia + 10 000 unidades |
| Registo e cache | Não | Sim |
| Precisa de credencial | Não | Sim: chave de API (grátis) |

**Proposta:** manter os dois em paralelo durante 1 a 2 semanas e só depois decidir se o script atual passa a reserva. **Não substituo nada sem a tua aprovação.**

---

### 5. Plano de teste

| Fase | O que | Estado |
|---|---|---|
| 0 | Compilação + teste offline com respostas simuladas: filtros, paginação, cache, sem repetidos, registo e travão de quota | ✅ **Feito a 29/11.** Resultado: `OK — offline tests passed: {"search": 2, "general": 3}`. Sem rede e sem chave. |
| 0b | `--dry-run` com os presets reais: mostra as chamadas planeadas, sem rede | ✅ **Feito.** 15 pesquisas + 6 chamadas de canais planeadas. |
| 1 | **Precisa da tua aprovação e da chave.** 1 pesquisa (`--preset crowdwork`, 2 chamadas) + 1 canal. Confirmar a resposta 200, os campos e o registo de quota. | ⏳ |
| 2 | Comparação lado a lado: 5 pesquisas iguais nos 2 sistemas. Medir a sobreposição, a qualidade dos candidatos para o Mic Drop e o tempo. | ⏳ |
| 3 | Uma semana de uso real em paralelo, com até ~30 pesquisas por dia. Rever o registo de quota. | ⏳ |
| 4 | Decisão: adotar como principal, manter os dois, ou abandonar. | ⏳ |

**Para correr os testes offline:**
```
YT_API_STATE=$(mktemp -d) python3 -I tools/yt_api/test_offline.py
YT_API_STATE=$(mktemp -d) python3 -I tools/yt_api/yt_api_search.py --dry-run
```

---

### 6. O que é preciso para ativar (e quem faz)

1. **Tu:**
   - crias um projeto no Google Cloud;
   - ativas a "YouTube Data API v3";
   - crias uma **chave de API** restrita a essa API. Não é preciso OAuth.
2. **Tu aprovas e eu abro o formulário seguro** para guardar a chave como segredo de rede, com host `www.googleapis.com` e cabeçalho `X-Goog-Api-Key`. Não a escreves no chat.
3. **Eu** corro a fase 1 e mostro-te os resultados e a quota gasta.

**Custo:** 0 €. A quota grátis chega para o nosso volume. Pedir mais quota exige uma auditoria da Google e não é necessário.

**Termos:** o uso fica sujeito aos [Termos dos Serviços da API do YouTube](https://developers.google.com/youtube/terms/api-services-terms-of-service). Usamos a API só para pesquisa e metadados internos, sem mostrar nem redistribuir os dados.

---

# 6. Anexo: código (tools/yt_api)

## `tools/yt_api/yt_api_search.py`

```python
#!/usr/bin/env python3
"""Mic Drop: discovery search via the YouTube Data API v3 (metadata only).

PREPARED, NOT YET ENABLED. It does not replace tools/ytsearch_rel.py.

What it does
- search.list (bucket "search": 100 calls/day, 1 per call, every page counts)
- channels.list + playlistItems.list for channel recents (general quota, 1 unit each).
  The official search.list docs recommend this instead of search for a channel's latest uploads.
- videos.list in batches of up to 50 IDs (general quota, 1 unit per call)
- Filters, deduplication, a result cache and a quota ledger
- Output as JSONL + CSV, ready for editorial evaluation

What it does NOT do (on purpose)
- download videos, audio or captions; get files; get around any YouTube restriction.
  The API is used for search and metadata only.

Authentication
- API key in the X-Goog-Api-Key header. Value read from the YT_API_KEY env variable.
- In this cloud environment the key can be stored as an environment network secret
  (header X-Goog-Api-Key, host www.googleapis.com). The proxy then injects it and
  YT_API_KEY can stay as a placeholder. Never put the key in code or in chat.

Quotas (official docs, checked 29/11/2026, pages "Last updated 2026-11-12"):
  https://developers.google.com/youtube/v3/determine_quota_cost
  https://developers.google.com/youtube/v3/docs/search/list
  - search.list: own bucket, 100 calls/day, cost 1 per call; extra pages count.
  - other endpoints: 10,000 units/day combined; videos/channels/playlistItems.list = 1.
  - reset at midnight Pacific Time.
"""
import argparse, csv, datetime as dt, hashlib, json, os, re, sys, time
import urllib.parse, urllib.request
from zoneinfo import ZoneInfo

API = "https://www.googleapis.com/youtube/v3/"
HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.environ.get("YT_API_STATE", os.path.join(HERE, "state"))
COST = {"search": ("search", 1), "videos": ("general", 1), "channels": ("general", 1),
        "playlistItems": ("general", 1)}
# Safety caps below the official limits (configurable).
CAPS = {"search": int(os.environ.get("YT_CAP_SEARCH", 90)),
        "general": int(os.environ.get("YT_CAP_GENERAL", 9000))}
PT = ZoneInfo("America/Los_Angeles")


# ---------------- quota ledger ----------------
def _ledger_path(): return os.path.join(STATE, "quota_log.jsonl")

def quota_used_today():
    today = dt.datetime.now(PT).date().isoformat(); used = {"search": 0, "general": 0}
    try:
        for line in open(_ledger_path()):
            r = json.loads(line)
            if r["pt_day"] == today: used[r["bucket"]] += r["units"]
    except FileNotFoundError: pass
    return used

def log_call(method, params, status, n_items):
    bucket, units = COST[method]; os.makedirs(STATE, exist_ok=True)
    rec = {"ts": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
           "pt_day": dt.datetime.now(PT).date().isoformat(), "method": method + ".list",
           "bucket": bucket, "units": units, "status": status, "items": n_items,
           "params": {k: v for k, v in params.items() if k != "key"}}
    with open(_ledger_path(), "a") as f: f.write(json.dumps(rec) + "\n")


class QuotaGuard(Exception): pass


# ---------------- transport (replaceable in tests) ----------------
def http_get(method, params):
    url = API + method + "?" + urllib.parse.urlencode(params, doseq=True)
    req = urllib.request.Request(url, headers={"X-Goog-Api-Key": os.environ.get("YT_API_KEY", "PROXY_INJECTED"),
                                               "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=40) as r: return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        try: body = json.loads(e.read())
        except Exception: body = {}
        return e.code, body


class Client:
    def __init__(self, transport=http_get, dry_run=False):
        self.t, self.dry, self.plan = transport, dry_run, []

    def call(self, method, params):
        bucket, units = COST[method]; used = quota_used_today()
        if used[bucket] + units > CAPS[bucket]:
            raise QuotaGuard(f"{bucket} cap reached ({used[bucket]}/{CAPS[bucket]}) — stopping before {method}.list")
        if self.dry:
            self.plan.append((method, params)); return {"items": [], "_dry": True}
        status, body = self.t(method, params)
        log_call(method, params, status, len(body.get("items", [])))
        if status != 200:
            err = body.get("error", {}); reason = (err.get("errors") or [{}])[0].get("reason", "")
            raise RuntimeError(f"{method}.list HTTP {status} {reason}: {err.get('message','')}")
        return body


# ---------------- cache (avoids repeating identical searches) ----------------
def cache_get(key, ttl_h):
    p = os.path.join(STATE, "cache", key + ".json")
    if os.path.exists(p) and time.time() - os.path.getmtime(p) < ttl_h * 3600: return json.load(open(p))
def cache_put(key, data):
    d = os.path.join(STATE, "cache"); os.makedirs(d, exist_ok=True); json.dump(data, open(os.path.join(d, key + ".json"), "w"))
def ckey(*parts): return hashlib.sha1(json.dumps(parts, sort_keys=True).encode()).hexdigest()[:16]


# ---------------- API operations ----------------
def search_ids(cl, q, *, pages=1, order="relevance", region=None, lang="en", duration=None,
               after=None, before=None, channel_id=None, cc_only=False, ttl_h=72):
    """search.list type=video. 1 search call per page. Returns video IDs."""
    params = {"part": "snippet", "type": "video", "q": q, "maxResults": 50, "order": order,
              "relevanceLanguage": lang, "safeSearch": "none"}
    if region: params["regionCode"] = region
    if duration: params["videoDuration"] = duration            # short <4m, medium 4–20m, long >20m
    if after: params["publishedAfter"] = after                 # RFC3339
    if before: params["publishedBefore"] = before
    if channel_id: params["channelId"] = channel_id
    if cc_only: params["videoLicense"] = "creativeCommon"
    key = ckey("search", params, pages); hit = cache_get(key, ttl_h)
    if hit is not None: return hit
    ids, tok = [], None
    for _ in range(pages):
        p = dict(params); p.update({"pageToken": tok} if tok else {})
        b = cl.call("search", p)
        ids += [i["id"]["videoId"] for i in b.get("items", []) if i.get("id", {}).get("videoId")]
        tok = b.get("nextPageToken")
        if not tok: break
    if not cl.dry: cache_put(key, ids)
    return ids


def channel_uploads(cl, handle_or_id, max_items=50, ttl_h=24):
    """Channel recents without search.list: channels.list (1) + playlistItems.list (1/page)."""
    key = ckey("chan", handle_or_id, max_items); hit = cache_get(key, ttl_h)
    if hit is not None: return hit
    p = {"part": "contentDetails,snippet"}
    if handle_or_id.startswith("UC"): p["id"] = handle_or_id
    else: p["forHandle"] = handle_or_id.lstrip("@")
    b = cl.call("channels", p); items = b.get("items", [])
    if not items: return []
    up = items[0]["contentDetails"]["relatedPlaylists"]["uploads"]; ids, tok = [], None
    while len(ids) < max_items:
        q = {"part": "contentDetails", "playlistId": up, "maxResults": 50}
        if tok: q["pageToken"] = tok
        b = cl.call("playlistItems", q)
        ids += [i["contentDetails"]["videoId"] for i in b.get("items", [])]
        tok = b.get("nextPageToken")
        if not tok: break
    ids = ids[:max_items]
    if not cl.dry: cache_put(key, ids)
    return ids


def video_details(cl, ids):
    """videos.list in batches of 50 (1 unit per call)."""
    out = []
    for i in range(0, len(ids), 50):
        b = cl.call("videos", {"part": "snippet,contentDetails,statistics,status", "id": ",".join(ids[i:i+50]), "maxResults": 50})
        out += b.get("items", [])
    return out


# ---------------- normalisation and filters ----------------
def iso_dur(s):
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", s or "")
    if not m: return None
    d, h, mi, se = (int(x) if x else 0 for x in m.groups()); return d*86400 + h*3600 + mi*60 + se

def row(v, meta):
    sn, cd, st, stt = v["snippet"], v["contentDetails"], v.get("statistics", {}), v.get("status", {})
    pub = dt.datetime.fromisoformat(sn["publishedAt"].replace("Z", "+00:00"))
    age_d = max((dt.datetime.now(dt.timezone.utc) - pub).total_seconds() / 86400, 0.5)
    views = int(st.get("viewCount", 0))
    return {"video_id": v["id"], "url": f"https://www.youtube.com/watch?v={v['id']}", "title": sn["title"],
            "channel": sn["channelTitle"], "channel_id": sn["channelId"], "published": sn["publishedAt"],
            "duration_s": iso_dur(cd.get("duration")), "definition": cd.get("definition"),
            "has_captions": cd.get("caption") == "true", "licensed_content": cd.get("licensedContent"),
            "license": stt.get("license"),                 # "youtube" | "creativeCommon" (metadata, NOT authorisation)
            "embeddable": stt.get("embeddable"), "views": views, "likes": int(st.get("likeCount", 0) or 0),
            "comments": int(st.get("commentCount", 0) or 0), "views_per_day": round(views / age_d),
            "default_audio_lang": sn.get("defaultAudioLanguage"), "tags": "|".join(sn.get("tags", [])[:15]),
            "preset": meta.get("preset"), "pillar": meta.get("pillar"), "country": meta.get("country"),
            "query": meta.get("query"),
            "rights_status": "DIREITOS POR VERIFICAR",     # never automatic: see MIC_DROP_RIGHTS_REGISTRY.md
            "editorial_status": "POR AVALIAR"}

def keep(r, f):
    d = r["duration_s"] or 0
    if d < f.get("min_dur_s", 0) or d > f.get("max_dur_s", 10**9): return False
    if r["views"] < f.get("min_views", 0) or r["views_per_day"] < f.get("min_views_per_day", 0): return False
    if f.get("after") and r["published"] < f["after"]: return False
    t = (r["title"] + " " + r["channel"]).lower()
    if any(x.lower() in t for x in f.get("exclude_terms", [])): return False
    if f.get("hd_only") and r["definition"] != "hd": return False
    return True


# ---------------- run ----------------
def run(cfg, presets, cl, out_prefix, seen_path):
    seen = set(json.load(open(seen_path))) if os.path.exists(seen_path) else set()
    rows, pending = {}, {}
    for name in presets:
        p = cfg["presets"][name]; meta = {"preset": name, "pillar": p.get("pillar"), "country": p.get("country")}
        for q in p.get("queries", []):
            for vid in search_ids(cl, q, pages=p.get("pages", 1), order=p.get("order", "relevance"),
                                  region=p.get("region"), duration=p.get("duration"), after=p.get("after"),
                                  cc_only=p.get("cc_only", False)):
                pending.setdefault(vid, dict(meta, query=q))
        for ch in p.get("channels", []):
            for vid in channel_uploads(cl, ch, p.get("channel_max", 50)):
                pending.setdefault(vid, dict(meta, query="channel:" + ch))
    new_ids = [v for v in pending if v not in seen]                         # dedup across runs
    for v in video_details(cl, new_ids):
        r = row(v, pending[v["id"]]); f = dict(cfg.get("filters", {}), **cfg["presets"][r["preset"]].get("filters", {}))
        if keep(r, f): rows[r["video_id"]] = r
    if cl.dry: return [], len(new_ids)
    out = sorted(rows.values(), key=lambda r: -r["views_per_day"])
    with open(out_prefix + ".jsonl", "w") as fj:
        for r in out: fj.write(json.dumps(r, ensure_ascii=False) + "\n")
    if out:
        with open(out_prefix + ".csv", "w", newline="") as fc:
            w = csv.DictWriter(fc, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    json.dump(sorted(seen | set(new_ids)), open(seen_path, "w"))
    return out, len(new_ids)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", default=os.path.join(HERE, "presets.json"))
    ap.add_argument("--preset", action="append", help="preset name (repeatable); default = all")
    ap.add_argument("--out", default=None, help="output prefix (default state/results_<UTC>)")
    ap.add_argument("--dry-run", action="store_true", help="show planned calls and quota; no network")
    ap.add_argument("--quota", action="store_true", help="show quota used today (PT) from the ledger")
    a = ap.parse_args()
    if a.quota:
        print(json.dumps({"used_today_PT": quota_used_today(), "caps": CAPS}, indent=1)); return
    cfg = json.load(open(a.config)); presets = a.preset or list(cfg["presets"])
    cl = Client(dry_run=a.dry_run); os.makedirs(STATE, exist_ok=True)
    out = a.out or os.path.join(STATE, "results_" + dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M"))
    try:
        rows, n = run(cfg, presets, cl, out, os.path.join(STATE, "seen_ids.json"))
    except QuotaGuard as e:
        print("STOP:", e); sys.exit(2)
    if a.dry_run:
        s = sum(1 for m, _ in cl.plan if m == "search"); g = sum(1 for m, _ in cl.plan if m != "search")
        print(f"DRY RUN: {s} search.list calls (bucket 100/day) + {g} channels/playlistItems calls "
              f"(+ ~1 videos.list per 50 new IDs). Quota used today: {quota_used_today()}")
        for m, p in cl.plan: print(" ", m + ".list", {k: p[k] for k in ("q", "forHandle", "id", "playlistId", "regionCode", "videoDuration") if k in p})
        return
    print(f"{len(rows)} results kept from {n} new IDs -> {out}.jsonl / .csv | quota today: {quota_used_today()}")


if __name__ == "__main__":
    main()
```

## `tools/yt_api/presets.json`

```json
{
  "_note": "Mic Drop discovery presets. Every query = 1 search.list call per page (bucket 100/day). Channels use channels.list + playlistItems.list (general quota) and do not spend the search bucket.",
  "filters": {
    "min_dur_s": 60,
    "min_views": 50000,
    "min_views_per_day": 0,
    "exclude_terms": ["#shorts", "reaction", "reacts", "full episode compilation", "1 hour", "sleep"],
    "hd_only": false
  },
  "presets": {
    "standup_us": {"pillar": 1, "country": "US", "region": "US", "duration": "medium", "order": "relevance",
      "queries": ["stand up comedy best story", "comedian crowd work"]},
    "standup_uk": {"pillar": 1, "country": "UK", "region": "GB", "duration": "medium",
      "queries": ["british stand up comedy"]},
    "standup_ie": {"pillar": 1, "country": "IE", "region": "IE", "duration": "medium",
      "queries": ["irish comedian stand up"]},
    "standup_au": {"pillar": 1, "country": "AU", "region": "AU", "duration": "medium",
      "queries": ["australian comedian stand up"]},
    "standup_ca": {"pillar": 1, "country": "CA", "region": "CA", "duration": "medium",
      "queries": ["canadian comedian stand up"]},
    "crowdwork": {"pillar": 1, "country": "INT", "duration": "medium",
      "queries": ["crowd work comedy", "comedian roasts front row"]},
    "talkshow_stories": {"pillar": 3, "country": "US/UK", "duration": "medium",
      "queries": ["talk show funniest story", "graham norton best story", "late night guest hilarious story"]},
    "sketch": {"pillar": 3, "country": "US/UK", "duration": "short",
      "queries": ["sketch comedy", "british sketch comedy classic"]},
    "podcast_stories": {"pillar": 4, "country": "INT", "duration": "medium",
      "queries": ["podcast funniest story", "podcast clip crazy story"]},
    "channels_watchlist": {"pillar": null, "country": "INT", "channel_max": 25,
      "channels": ["@ModernWisdomPodcast", "@donttellcomedy", "@justforlaughs", "@theovon", "@OffMenuPodcast", "@HamishandAndy"],
      "filters": {"min_views": 20000}}
  }
}
```

## `tools/yt_api/test_offline.py`

```python
#!/usr/bin/env python3
"""Offline test: simulated API responses. No network, no key, no quota spent.
Run: YT_API_STATE=$(mktemp -d) python3 -I tools/yt_api/test_offline.py
"""
import json, os, sys, tempfile
os.environ.setdefault("YT_API_STATE", tempfile.mkdtemp())
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yt_api_search as y

calls = []
def fake(method, params):
    calls.append(method)
    if method == "search":
        if params.get("pageToken"): return 200, {"items": [{"id": {"videoId": "vid3"}}]}
        return 200, {"items": [{"id": {"videoId": "vid1"}}, {"id": {"videoId": "vid2"}}], "nextPageToken": "P2"}
    if method == "channels":
        return 200, {"items": [{"contentDetails": {"relatedPlaylists": {"uploads": "UUx"}}}]}
    if method == "playlistItems":
        return 200, {"items": [{"contentDetails": {"videoId": "vid2"}}, {"contentDetails": {"videoId": "vid4"}}]}
    if method == "videos":
        mk = lambda i, d, v, t: {"id": i, "snippet": {"title": t, "channelTitle": "Chan", "channelId": "UC1",
             "publishedAt": "2026-10-01T00:00:00Z"}, "contentDetails": {"duration": d, "definition": "hd",
             "caption": "true", "licensedContent": True}, "statistics": {"viewCount": str(v), "likeCount": "10"},
             "status": {"license": "youtube", "embeddable": True}}
        db = {"vid1": mk("vid1", "PT8M3S", 900000, "Great crowd work"), "vid2": mk("vid2", "PT45S", 2000000, "Too short"),
              "vid3": mk("vid3", "PT1H2M", 30000, "Low views"), "vid4": mk("vid4", "PT12M", 70000, "Comedian #shorts reaction")}
        return 200, {"items": [db[i] for i in params["id"].split(",")]}
    return 404, {}

cfg = {"filters": {"min_dur_s": 60, "min_views": 50000, "exclude_terms": ["reaction"]},
       "presets": {"t": {"pillar": 1, "country": "US", "pages": 2, "queries": ["crowd work"], "channels": ["@x"]}}}
cl = y.Client(transport=fake)
out, n = y.run(cfg, ["t"], cl, os.path.join(os.environ["YT_API_STATE"], "res"), os.path.join(os.environ["YT_API_STATE"], "seen.json"))
assert n == 4, n
assert [r["video_id"] for r in out] == ["vid1"], out                       # filters: duration, views, terms
assert out[0]["rights_status"] == "DIREITOS POR VERIFICAR" and out[0]["duration_s"] == 483
assert calls == ["search", "search", "channels", "playlistItems", "videos"], calls
u = y.quota_used_today(); assert u == {"search": 2, "general": 3}, u       # 2 pages = 2 search calls
calls.clear(); y.run(cfg, ["t"], cl, os.path.join(os.environ["YT_API_STATE"], "res2"), os.path.join(os.environ["YT_API_STATE"], "seen.json"))
assert calls == [], calls                                                   # cache + seen avoid repeats
os.environ["YT_CAP_SEARCH"] = "0"; y.CAPS["search"] = 0
try: y.search_ids(y.Client(transport=fake), "new query"); assert False
except y.QuotaGuard: pass                                                    # cap stops before spending
assert y.iso_dur("PT1H2M3S") == 3723 and y.iso_dur("P1DT1S") == 86401
print("OK — offline tests passed:", json.dumps(u))
```
