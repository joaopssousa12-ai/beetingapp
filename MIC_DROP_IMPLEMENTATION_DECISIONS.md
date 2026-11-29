# MIC DROP: decisões de implementação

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

## Entregáveis

| Ficheiro | Conteúdo |
|---|---|
| `MIC_DROP_YOUTUBE_API_IMPLEMENTATION_PLAN.md` + `tools/yt_api/` | Arquitetura, código, testes offline, quota |
| `MIC_DROP_CONTENT_AUTHORIZATION_TEMPLATE.md` | Email em inglês, versão para DM, pedido de confirmação, campos a preencher |
| `MIC_DROP_INITIAL_CONTACT_LIST.md` | 14 contactos: 10 com email confirmado, 1 com formulário, 3 por confirmar |
| `MIC_DROP_RIGHTS_REGISTRY.md` | 11 vídeos R1/R2 + 6 R3 + candidatos; todos em DIREITOS POR VERIFICAR |
| este ficheiro | Decisões, dependências, custos, riscos, próximas ações |

**Correção também feita:** a quota do `search.list` no `MIC_DROP_INVESTIGACAO_ALTERNATIVAS.md`. São 100 chamadas/dia num limite próprio, a 1 unidade cada, e não 100 unidades por pesquisa.

---

## 1. O que está pronto

- **Script da API:**
  - pesquisa, canais, detalhes de vídeos, filtros, cache, sem repetidos, registo e travão de quota;
  - testado offline: `OK — offline tests passed`;
  - o `--dry-run` planeia 15 pesquisas + 6 chamadas de canal.
- **Modelo de pedido de autorização** (email, DM e confirmação).
- **Lista de contactos** com fonte verificável para cada um.
- **Registo de direitos** com estados, campos, entradas e opções de decisão.
- **Fluxo operacional**, com as 3 aprovações separadas (secção 6).
- **Checklist do Content Rewards** (secção 5).

## 2. O que depende de credenciais

| Item | O que falta | Quem |
|---|---|---|
| YouTube Data API | Projeto Google Cloud + chave de API restrita, guardada como segredo de rede do ambiente (`X-Goog-Api-Key`, `www.googleapis.com`) | Tu crias a chave; eu abro o formulário seguro, só com aprovação |
| Envio de pedidos | Decidir que conta de email envia (Gmail já ligado ao Claude, só para rascunhos) | Tu |
| Content Rewards | O teu login, para ler os briefs | Tu |

## 3. O que depende de aprovação tua

1. O texto do modelo de pedido (e o nome que assina).
2. Os primeiros 5 contactos e a ordem de envio.
3. A criação de rascunhos no Gmail. Mesmo aprovada, **o envio é sempre feito por ti** ou com uma autorização explícita a cada envio.
4. A política para os vídeos já publicados ou produzidos (registo, opções 1 a 4).
5. A ativação da API e a fase 1 do teste (2 pesquisas).
6. Uma pasta na Drive para guardar as autorizações: `Mic Drop / Direitos / <ID>`.

## 4. Custos previstos

| Item | Custo |
|---|---|
| YouTube Data API | 0 € (quota grátis) |
| Gmail e Drive | 0 € (já ligados) |
| Whisper e pipeline | 0 € |
| Licenças | **Desconhecido.** Alguns titulares (ex.: JFL Distribution, que é uma área comercial) podem pedir pagamento. Nada é aceite sem a tua aprovação. |
| OutlierKit, Podscan, transcrição paga | **Não contratar** nesta fase |

---

## 5. Content Rewards: utilização complementar

### O que mudou face à experiência Whop (Clipadoo, novembro)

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

### Checklist antes de recomendar uma campanha (preencho eu, decides tu)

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

## 6. Fluxo operacional final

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

## 7. Riscos e limitações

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

## 8. Próximas ações, por ordem de prioridade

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

## Recomendação: a primeira ação a aprovar

**Aprova o modelo de pedido e o envio ao Modern Wisdom** (jonathan@chriswillx.com).

Porquê este:
- **O R3-06 já está produzido**, com a música removida. Uma resposta positiva dá-nos o **primeiro vídeo AUTORIZADO** e valida o processo de ponta a ponta: pedido → resposta → registo → publicação.
- É um **podcast independente** e provavelmente controla os próprios direitos. Tem a maior probabilidade de dar um sim limpo.
- É do **Pilar 4**, a prioridade que definiste.

Logo a seguir:
- Off The Kerb: um só contacto cobre o Rob Beckett, o Michael McIntyre e vários outros comediantes britânicos;
- a chave da API, que é grátis e rápida e torna a descoberta estável.

Aguardo a tua aprovação antes de qualquer ação.
