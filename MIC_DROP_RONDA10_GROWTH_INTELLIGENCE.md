# MIC DROP — Ronda 10: Growth Intelligence, acesso ao TikTok e Creator Search Insights

Data: 01-12-2026 · Conta: @themicdrop.tv · Ramo: `claude/awesome-cerf-puz0s5`

Etiquetas: [IMPLEMENTED] código feito · [TESTED] verificado com dados reais · [PROPOSED] · [BLOCKED] precisa de aprovação ou ação externa · [UNAVAILABLE] não acessível neste momento

---

## 1. Resumo executivo

- **Acesso oficial aos dados reais da conta: a funcionar.** [TESTED] Ligaste o conector **TikTok Social MCP Server**, que é oficial e público, e li os dados da conta e dos **58 vídeos** por ele.
- **O que já está acessível:**
  - curva de retenção segundo a segundo;
  - tempo médio visto e percentagem de visualização completa;
  - origem do tráfego;
  - países;
  - espectadores novos vs recorrentes;
  - novos seguidores e visitas ao perfil por vídeo;
  - métricas diárias da conta.
- **Diagnóstico com dados reais (CONFIRMED):**
  - Os vídeos **continuam a ser distribuídos no Para Ti**: cerca de 97% das visualizações vêm de lá. A minha hipótese anterior (ter deixado de ser recomendado) **foi refutada**.
  - O problema é a **retenção**:
    - só ~50% dos espectadores ainda estão a ver aos 3 s;
    - a mediana do tempo visto é 20% da duração;
    - só 3–17% veem até ao fim.
  - Com estes sinais, o TikTok não alarga a distribuição para lá do primeiro grupo de ~150–250 pessoas.
  - **Conversão:** 1 novo seguidor em 18 957 visualizações e 0 visitas ao perfil vindas dos vídeos.
- **Original TOP 5 "Celebs who met the Queen":** produzido e entregue. [TESTED]
- **Automação do TikTok Studio por browser:** [UNAVAILABLE] por política. Os Termos do TikTok proíbem extração automatizada não aprovada, e já não é necessária.
- **Monetização:** o Luxemburgo **não é elegível** para o Creator Rewards Program.

## 2. Auditoria do repositório e do ambiente

**O que já existia:**
- `metrics.py`, que importava dados do Metricool e CSVs, mas sem ingestão regular.
- O conector Metricool, que só devolvia o nível público: views, likes, comments e shares; o resto vinha a `null`.
- O vidIQ, com escopos de Display API, a 5–10 créditos por chamada e um saldo de 20 créditos.
- Playwright e Chromium disponíveis, e os domínios TikTok acessíveis.

**O que faltava:** insights reais, histórico, bases de pesquisa e de concorrentes, e um relatório semanal.

**O que foi criado:** um módulo separado em `tools/growth/`. A produção não foi tocada.

## 3. Viabilidade das APIs TikTok

| Via | Resultado |
|---|---|
| **TikTok Social MCP Server** (`account_user_get`, `account_user_post_list_get`) | **[TESTED]** Funciona com a conta pessoal, sem Advanced Access (`has_advanced_access=false`, `is_business_account=false`). Paginação por cursor testada: 20+20+18 = 58 vídeos |
| `account_user_get`: demografia da conta (idades, géneros, países, cidades) | [UNAVAILABLE] por agora: o TikTok só a disponibiliza a partir de 100 seguidores (documentação oficial do endpoint) |
| `account_user_get`: `daily_new_followers` | Devolve 0 em todos os dias, embora `followers_count` tenha subido de 1 para 7. **Inconsistência da fonte**: uso o `followers_count` diário |
| `discovery_search` (pesquisas em tendência) | **[TESTED → vazio]** Devolve `data:{}` para a nossa conta. Provavelmente exige Advanced Access ou Business (não confirmado) |
| `discovery_search_recommend_get` (palavras recomendadas) | **[TESTED]** Funciona: 20 sugestões por pesquisa, **sem números de volume** |
| Accounts API própria (app de developer) | [PROPOSED] Desnecessária enquanto o MCP funcionar. Exige formulário desde 20-03-2026 |
| Display API | Só contadores públicos; é o que o vidIQ e o Metricool têm hoje |
| Metricool | [TESTED] Nível público apenas. Fica como fonte redundante |

**Tipo de conta:** **não mudar para Business.** Tudo o que precisamos funciona com a conta pessoal. Só as pesquisas em tendência poderiam beneficiar, e não justificam perder a biblioteca de música completa.

## 4. Creator Search Insights

- **[UNAVAILABLE] por API:** não existe endpoint oficial do Creator Search Insights.
- **Alternativa testada [TESTED]:** as palavras recomendadas do Social MCP. Fiz uma recolha em 8 temas dos 4 pilares e registei **16 oportunidades** na base, como EVERGREEN com confiança baixa porque não há volume. Exemplos:
  - "funny podcast moments uk"
  - "funny podcast moments theo von"
  - "best stand up comedy uk"
  - "awkward celebrity interview moments"
  - "graham norton funny moments"
  - "graham norton miriam margolyes"
  - "crazy stories podcast"
- **Popularidade, crescimento e lacunas de conteúdo:** só no Creator Search Insights da app. É **manual**; regista-se com `growth.py add-opportunity`.

## 5. Acesso ao TikTok Studio

- **Já não é preciso browser.** O Social MCP devolve as mesmas métricas do Studio. A documentação oficial diz que os dados disponíveis dependem do que aparece em TikTok Analytics.
- **Automação por browser: não construída.** Os Termos do TikTok para o EEE proíbem extração "using any automated system or software that is not provided by TikTok or approved in writing by TikTok".
- **O que continua a exigir o Studio (manual):**
  - o **Account check** (estado da conta, strikes);
  - o Creator Search Insights.

## 6. Métricas obtidas em teste (reais, 01-12-2026)

**Conta:** 10 seguidores, 58 vídeos, 955 gostos no total.

**Visualizações diárias:**

| Dia | Views |
|---|---|
| 21-11 | 3 777 |
| 22-11 | 3 747 |
| 23-11 | 2 094 |
| 24-11 | 2 535 |
| 25-11 | 1 449 |
| 26-11 | 2 293 |
| 27-11 | 778 |
| 28-11 | 638 |
| 29-11 | 1 343 |
| 30-11 | 643 |

**Por vídeo (medianas):**

| | ≤ 23 nov (n=21, sobretudo conteúdos musicais de campanhas) | ≥ 24 nov (n=37, clips Mic Drop) |
|---|---|---|
| Visualizações | 503 | 193 |
| Quota Para Ti | 98% | 97% |
| Tempo médio visto | 3,9 s | 13,2 s |
| Retenção aos 3 s | 34% | 50% |
| Tempo visto em % da duração | 16% | 20% |

**Melhores na retenção:**
- 27 s: 52% do vídeo visto em média, 31% veem até ao fim.
- 47 s: 42%.
- 38 s: 40%.

Os vídeos longos (100–200 s) ficam em 9–25%.

**Origem do tráfego:** a Pesquisa só pesou num vídeo, "CMA / Zach Top", com 61% das visualizações vindas de pesquisas. **Isto confirma que temas pesquisados geram tráfego de Pesquisa.**

**Países:** o Reino Unido domina (40–85%), seguido da Irlanda, dos EUA e da Austrália.

**Relatório semanal gerado com estes dados:** `reports/growth/semana_2026-12-01.md`.

## 7. Métricas ainda inacessíveis

- Demografia dos seguidores: só a partir de 100 seguidores.
- Pesquisas em tendência: `discovery_search` vem vazio para a nossa conta.
- Popularidade e lacunas do Creator Search Insights: manual.
- Estado da conta e strikes: só no Account check, manual.
- `daily_new_followers`: inconsistente na origem.
- Retenção e países dos 18 vídeos mais antigos: foram lidos, mas só persisti as métricas principais.

## 8. Concorrentes (30 contas, fontes públicas datadas)

Os dados estão em `research_notes/Mic Drop growth intelligence/competitors.md` e `.csv` e foram importados para a base.

**Conclusões:**
- **Espaço livre** para TOP 5, RANKED e WHO WINS? de comédia e podcasts.
- **Risco de marca:** @mic.drop.clips0 tem um nome e uma bio quase iguais aos nossos.
- **Modelo para P3:** no Graham Norton, cerca de 2/3 dos clips ligam-se à atualidade e 1/3 a momentos intemporais.
- **Comediantes emergentes** com muitas mais visualizações do que seguidores: Finn Feeney e Jeff Leeson.
- **O Reino Unido está menos saturado** do que os EUA.

## 9. Investigação de crescimento

Detalhe em `growth_monetisation.md` e no relatório anterior, `reports/Crescer seguidores no TikTok.md`.

- **Pedir seguidores de forma forçada ("follow-bait")** torna o vídeo inelegível para o Para Ti. O melhor é um apelo específico e uma série.
- **O comentário próprio deve ser "the majority of your video"** segundo as páginas oficiais do TikTok sobre filmes, TV e comentário.
- **Uma licença resolve os direitos de autor, mas não a elegibilidade para o Para Ti.**
- **A grelha de 7 critérios de gancho** é uma HIPÓTESE que agora pode ser calibrada com a nossa retenção aos 3 s.

## 10. Monetização a partir do Luxemburgo

- **Creator Rewards Program:** **não elegível.** Exige estar baseado e ter a conta registada nos EUA, Reino Unido, Alemanha, Japão, Coreia, França, México ou Brasil.
- **Presentes em LIVE:** prováveis no EEE para maiores de 18.
- **Subscrições e Series:** exigem 10 mil seguidores; não há lista de países publicada.
- **TikTok One:** a confirmar no Luxemburgo.
- **TikTok Shop:** indisponível no Luxemburgo.
- **Campanhas de clipping (Content Rewards/Whop):** prováveis, a ~1 $ por mil visualizações, com licença do titular.

**Conclusão:** a primeira receita realista vem de **campanhas de clipping autorizadas e parcerias diretas**.

## 11. Arquitetura e ficheiros

```
tools/growth/
  growth.py         ingest-metricool | ingest-social | add-opportunity | import-competitors | report | availability
  test_growth.py    testes offline
  FEASIBILITY.md    matriz de acesso, ativação, segurança
  data/metricool_posts_2026-12-01.json      (real)
  data/social_video_list_2026-12-01.json    (real, 58 vídeos)
  data/social_account_2026-12-01.json       (real, diário)
reports/growth/semana_2026-12-01.md
research_notes/Mic Drop growth intelligence/  competitors.md/.csv, growth_monetisation.md
tools/discovery/autopilot/originals_specs/orig02_top5_queen.json
```

**Base de dados:**
- Snapshots append-only, com fonte, `snapshot_ts` e idade do vídeo em horas.
- Ausente fica `NULL`, nunca 0.
- Retenção guardada como lista [segundo, fração]; países e origens do tráfego normalizados.

**Segurança:**
- A autorização vive no conector claude.ai.
- Nenhuma credencial em código, logs ou Git.
- Só leitura: nenhuma ferramenta de escrita foi chamada.

## 12. Testes e resultados

| Teste | Resultado |
|---|---|
| Social MCP: conta e diário | [TESTED] |
| Social MCP: 58 vídeos, paginação por cursor (3 páginas) | [TESTED] |
| Social MCP: retenção, origens, países, tipos de público, seguidores e visitas ao perfil por vídeo | [TESTED] presentes; ingeridos (40 vídeos completos, 18 com as métricas principais) |
| Recomendações de pesquisa | [TESTED] 8 temas, 16 oportunidades registadas |
| Pesquisas em tendência | [TESTED] → vazio (limitação da conta) |
| Ingestão Metricool, 30 concorrentes, histórico/idempotência/24 h/48 h/ausentes | [TESTED] |
| Relatório semanal com seguidores/1 000 views, retenção aos 3 s, % visto e quota Para Ti | [TESTED] |
| Sessão expirada no MCP | Não testável hoje (autorização válida 1 ano); o conector pede nova autorização |
| Original TOP 5 (QC técnico e visual) | [TESTED] |

## 13. O que preciso de ti

1. **Account check** no TikTok Studio. Continua útil para confirmar que não há strikes, mas deixou de ser urgente: a distribuição no Para Ti está confirmada pelos dados.
2. **Créditos vidIQ:** autorizas gastá-los em concorrentes? Os 20 que existem não chegam.
3. **Creator Search Insights (manual, ~5 min por semana):** envia-me os 5–10 temas com mais procura ou lacunas nas tuas categorias, e eu registo-os.
4. **Social Blade (opcional):** permitir `socialblade.com` na rede, para atualizar os números dos concorrentes.

## 14. Próximos passos

1. **Corrigir a retenção, a prioridade número 1.** São TESTES, porque os dados atuais mostram correlação, não causa:
   - **Formato de imagem:** hoje o enquadramento com faixas pretas e imagem pequena é o padrão. Testar o clip cortado para ecrã cheio vertical, com o mesmo momento, em 5 vídeos de cada formato. Medir retenção aos 3 s e % visto.
   - **Começo do clip:** começar na frase-gancho, sem setup. Hoje perdemos ~50% nos primeiros 3 s.
   - **Duração:** os 27–48 s retêm 40–52%; os 100–200 s retêm 9–25%. Testar versões curtas (30–60 s) vs as atuais em 3 temas.
2. **Conversão:** 0 visitas ao perfil vindas dos vídeos. Testar séries com nome fixo ("Part 2" já existe, mas com 179 s) e um apelo específico (sem follow-bait).
3. **Pesquisa:** usar os termos registados no título e na legenda, por exemplo "UK", o nome do comediante e "funny podcast moments". O caso CMA mostra que a Pesquisa pode valer 61% das visualizações.
4. **Rotina diária, numa sessão:**
   - `account_user_get` (últimos 7 dias) e `account_user_post_list_get` (todas as páginas), guardados em JSON;
   - `growth.py ingest-social`;
   - `growth.py report` ao domingo.
5. **Originals:** WHO WINS? Sainz vs Piastri. O material já está obtido.
6. **Plano 30/60/90 (sem prometer números):**
   - **Dias 1–30:** base de referência e os 3 testes de retenção.
   - **Dias 31–60:** formatos com mais seguidores por 1 000 visualizações.
   - **Dias 61–90:** escalar o que se repetir.
