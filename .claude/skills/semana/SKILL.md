---
name: semana
description: Lê os números da conta TikTok do Mic Drop (só leitura), analisa a semana por clip, categoria, categoria de história, fonte e duração, lê os testes, atualiza as aprendizagens do LEARNINGS (com etiquetas de evidência) e prepara o plano e os testes da semana seguinte, sem mudar regras nem volume. Usar quando o utilizador pede "números da semana", "como correu", "plano da semana" ou uma análise de resultados.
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
   - **Nunca** chamar as ferramentas de escrita: publish, authorize, hashtag add/delete, visibility. Respostas a comentários: permitidas sem aprovação prévia desde 19-12 (REGRAS «Atualização 19-12») (antes: texto aprovado pelo utilizador antes de publicar).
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
0. **Os 3 números da página, sempre no topo do relatório (utilizador, 26-12):** `python3 tools/growth/porteiro.py kpis [FIM]` → seguidores ganhos na semana, nº de clips ≥50k e % ≥5k às 48 h, comparados com a semana anterior. Mostrar também quantos clips ficaram fracos (<500). Se o comando der um intervalo ou [PENDENTE], mostrar assim, nunca arredondar para uma taxa certa.
1. **Por clip:**
   - views;
   - retenção aos 3 s e aos 10 s, quando houver;
   - tempo médio e % visto;
   - conclusão;
   - partilhas, favoritos e seguidores ganhos.
2. **Agregar por:**
   - **categoria oficial** (1/2/3);
   - **categoria de história** (classificação, ver `series.json`; um clip pode ter várias ou nenhuma);
   - fonte;
   - duração (≤75 s, 75–120 s, >120 s, partes);
   - tipo de pessoa (lenda, desconhecido, rua).
3. **Público:** idade, país e género, e se está a mudar em relação à semana anterior. É **informação e hipótese**, não regra editorial (C11): serve para formular testes, não para limitar a descoberta.
4. **Top 5 e bottom 5,** com uma hipótese para cada um: abertura, história, hook, duração, ritmo ou capa. Indicar os fatores que confundem a leitura (nome famoso, tema, hora, dia).
5. **Comparar com a semana anterior,** dizendo o que melhorou e o que piorou.
6. **Ler os testes** do "Registo de experiências" com ≥7 dias:
   - teste vs comparação na métrica principal, com mediana e n de cada grupo;
   - decidir o estado: *mantido*, *rejeitado*, *inconclusivo* (repetir com mais n) ou *reavaliar*.
7. **Reavaliar as aprendizagens (REGRAS §3.8):**
   - **a cada 4 semanas**, verificar todas as aprendizagens ativas contra os dados recentes e atualizar a coluna "Última verificação";
   - contrariada em 2 leituras seguidas, ou sem verificação há >8 semanas: passa a *reavaliar* e propõe-se um teste;
   - depois da reavaliação: volta a **ativa**, ou passa a **ultrapassada** ou **rejeitada** e muda-se para o "Histórico", com a data, o motivo e os números.

## Atualizar a aprendizagem (REGRAS §3.8)
No `tools/growth/LEARNINGS.md`, secção "Ciclo de aprendizagem":
- **Registo de experiências:** estado e resultado de cada teste lido, com os números.
- **Aplicar na próxima ronda:**
  - acrescentar, promover ou retirar aprendizagens, cada uma com etiqueta e evidência;
  - **só parâmetros livres** (histórias, hooks, cortes, ritmo, duração sem cortar o essencial, frame e título da capa dentro do v2);
  - máximo ~10 linhas: as antigas e superadas saem para o histórico.
- **Hipóteses a testar:** acrescentar as que os dados sugerem, com a proposta de teste (variável, clips, métrica). Antes de propor, confirmar no "Registo" e no "Histórico" que o teste não foi já concluído. Se for uma repetição, escrever a justificação.
- **Etiquetas:**
  - [CONFIRMADO] só com ≥2 leituras independentes e n ≥5 por grupo, ou um teste isolado;
  - um caso isolado é [HIPÓTESE];
  - **padrões de virais só passam a [CONFIRMADO] depois de um teste nos nossos clips;**
  - sem dados suficientes, [PENDENTE].

## Plano da semana seguinte
- **Volume:** manter o volume atual de produção (C9). Sugestões para mudar o volume vão em "Propostas", nunca no plano.
- **Distribuição:**
  - pelas **3 categorias oficiais**, com as histórias como prioridade clara. As Categorias 1 e 2 só entram com momentos genuinamente fortes, **sem quotas mínimas** (N1 10-12);
  - pelas **4 categorias de histórias**, só como classificação e pista de pesquisa (sem quotas, C17).
- **Vencedores de referência:** atualizar no LEARNINGS a lista dos clips vencedores (pela mediana e pelos seguidores por 1 000, não só por views) e as suas **características narrativas** (tipo de história, abertura, revelação, payoff), com etiqueta de evidência, para a `descoberta` usar na parte "padrão vencedor" da orientação 70/30 (REGRAS 3.0).
- **Temas e fontes a procurar,** com base no que funcionou, para a skill `descoberta` usar na próxima ronda.
- **Testes propostos para a próxima ronda:** no máximo 2, cada um com uma variável, os clips e a métrica, sem repetir testes concluídos sem justificação.
- **Histórias candidatas a Parte 1/2.**
- **Não incluir:**
  - LIVE, mudança de nome ou bio, nem novas plataformas. Estão em standby (N1 3.7) até o utilizador decidir.
  - Datas de publicação: a publicação é manual e do utilizador.

## Saídas
- `reports/growth/semana_AAAA-MM-DD.md`: o relatório e o plano.
- **`tools/growth/LEARNINGS.md`:**
  - resultados, padrões, experiências e aprendizagens, com data e etiqueta (ver "Atualizar a aprendizagem");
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
- Criar tarefas automáticas novas (as aprovadas estão em OBJETIVOS.md).
- Publicar ou agendar (é o passo do Maestro, via vidIQ) ou usar as ferramentas de escrita do Metricool.
- Pôr zeros em dados em falta.
- Mudar regras editoriais ou o volume sem autorização.
