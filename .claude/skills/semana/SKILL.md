---
name: semana
description: Lê os números da conta TikTok do Mic Drop (só leitura), analisa a semana por clip, categoria, série, fonte e duração, e prepara o plano da semana seguinte sem mudar regras nem volume. Usar quando o utilizador pede "números da semana", "como correu", "plano da semana" ou uma análise de resultados.
---

# semana: métricas e plano semanal

## Passo 0: regras
1. Ler `.claude/skills/ronda/REGRAS.md`, em particular N0, o protocolo de conflitos e C9 (volume).
2. Ler as Diretrizes §8 (Análise e aprendizagem) e §9 (Limites).
3. Ler `tools/growth/LEARNINGS.md`: as "peculiaridades dos dados" e o que já funcionou.
4. Ler o último relatório em `reports/growth/semana_*.md`, para comparar com a semana anterior.

## Recolher dados (só leitura)
1. **Ferramentas de leitura do TikTok Social MCP**, e só estas:
   - `account_user_get`: seguidores, gostos e público. Pedir os campos de audiência: idade, país e género.
   - `account_user_post_list_get`: vídeos com as métricas. É paginado pelo cursor: seguir até não haver mais.
   - `end_date` = ontem (D-1), porque o dia corrente ainda não fechou.
   - `account_user_benchmark_get`: opcional, para comparar com contas parecidas.
   - **Nunca** chamar as ferramentas de escrita: publish, comment, authorize, hashtag add/delete, visibility.
2. **Guardar os JSON brutos** em `tools/growth/data/social_account_AAAA-MM-DD.json` e `social_video_list_AAAA-MM-DD.json`.
3. **Ingerir os dados e gerar o relatório:**
   ```bash
   python3 tools/growth/growth.py ingest-social tools/growth/data/social_video_list_AAAA-MM-DD.json
   python3 tools/growth/growth.py tag tools/growth/data/video_tags.csv   # etiquetas manuais, se houver novas
   python3 tools/growth/growth.py analyze --since AAAA-MM-DD
   python3 tools/growth/growth.py report --days 7 --out reports/growth/semana_AAAA-MM-DD.md
   ```
4. **Metricool:** só leitura de analytics, e só se for preciso. **Nunca** criar nem alterar posts agendados.

## Peculiaridades dos dados (não esquecer)
- `profile_views` vem sempre a 0. Não usar.
- `daily_new_followers` vem a 0. Calcular os seguidores novos pela diferença de `followers_count` entre leituras.
- **Dados em falta = [PENDENTE], nunca zero.**
- **Idade dos vídeos:** indicar a idade de cada vídeo em cada leitura (24 h, 48 h, 72 h, 7 d). Não julgar pelas primeiras horas.
- **Amostras pequenas** (a conta é pequena): marcar as conclusões como **[HIPÓTESE]**. Só é **[CONFIRMADO]** um padrão que se repete em várias semanas.

## Análise (Diretrizes §8)
1. **Por clip:**
   - views;
   - retenção aos 3 s e aos 10 s, quando houver;
   - tempo médio e % visto;
   - conclusão;
   - partilhas, favoritos e seguidores ganhos.
2. **Agregar por:**
   - **categoria oficial** (1/2/3);
   - **série** (camada editorial, ver `series.json`);
   - fonte;
   - duração (≤75 s, 75–120 s, >120 s, partes);
   - tipo de pessoa (lenda, desconhecido, rua).
3. **Público:** idade, país e género, e se está a mudar em relação à semana anterior. É **informação e hipótese**, não regra editorial (C11): serve para formular testes, não para limitar a descoberta.
4. **Top 5 e bottom 5,** com uma hipótese para cada um: abertura, história, duração ou capa.
5. **Comparar com a semana anterior,** dizendo o que melhorou e o que piorou.

## Plano da semana seguinte
- **Volume:** manter o volume atual de produção (C9). Sugestões para mudar o volume vão em "Propostas", nunca no plano.
- **Distribuição:**
  - pelas **3 categorias oficiais**, com as histórias como prioridade clara. As Categorias 1 e 2 só entram com momentos genuinamente fortes, **sem quotas mínimas** (N1 10-12);
  - pelas **4 séries ativas** como camada editorial: dizer que histórias encaixam em cada série.
- **Temas e fontes a procurar,** com base no que funcionou, para a skill `descoberta` usar na próxima ronda.
- **Histórias candidatas a Parte 1/2.**
- **Não incluir:**
  - LIVE, mudança de nome ou bio, nem novas plataformas. Estão em standby (N1 3.9) até o utilizador decidir.
  - Datas de publicação: a publicação é manual e do utilizador.

## Saídas
- `reports/growth/semana_AAAA-MM-DD.md`: o relatório e o plano.
- **`tools/growth/LEARNINGS.md`:**
  - só **dados e observações** (com data, [HIPÓTESE] ou [CONFIRMADO]);
  - **nunca alterar regras aprovadas** neste ficheiro.
- **Propostas de mudança de regras:** secção à parte, "Propostas para aprovação", no relatório e na mensagem ao utilizador. Só passam a regra quando o utilizador aprovar (atualiza-se então o REGRAS.md com a data).
- Commit e push do relatório e dos dados.

## Mensagem ao utilizador (PT-PT)
1. Resumo em 3–5 linhas.
2. Tabela do top e do bottom.
3. O que aprendemos ([HIPÓTESE] ou [CONFIRMADO]).
4. Plano da semana.
5. Propostas para aprovação.
6. Conflitos encontrados, se houver.

## Nunca
- Criar tarefas automáticas ou agendadas.
- Publicar, agendar ou usar as ferramentas de escrita do TikTok ou do Metricool.
- Pôr zeros em dados em falta.
- Mudar regras editoriais ou o volume sem autorização.
