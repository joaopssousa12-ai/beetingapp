---
name: descoberta
description: Procura e valida fontes e histórias para clips do Mic Drop (podcasts, talk shows, street interviews, histórias reais), confirma a qualidade (horizontal, HD, sem legendas gravadas), o encaixe nas 3 categorias e nas 4 séries, o potencial de retenção e o estado de direitos. Usar no início de uma ronda ou quando é preciso encontrar conteúdo novo.
---

# descoberta: fontes, histórias e direitos

## Passo 0: regras
1. Ler `.claude/skills/ronda/REGRAS.md`: prioridades, protocolo de conflitos, N0 e N1.
2. Ler as Diretrizes §3 (descoberta), §4 (histórias) e §6 (qualidade e direitos) em `MIC_DROP_DIRETRIZES.md`.
3. Ler "Ferramentas e descoberta" e "Fontes" em `tools/growth/LEARNINGS.md`, e o `series.json`.
4. **Aprendizagens (REGRAS §3.8):** ler no LEARNINGS "Aplicar na próxima ronda" (marcadas `descoberta`), "Padrões de virais" e o top e bottom do último relatório semanal.
   - Procurar mais histórias com os ingredientes dos clips que funcionaram.
   - Evitar os padrões dos que falharam.
   - Respeitar as etiquetas: uma [HIPÓTESE] orienta, não exclui.

## O que procurar
- **Prioridade editorial: histórias genuinamente interessantes.** Se as 5 melhores forem histórias, são 5 histórias.
- **Categorias oficiais (apenas classificação):** 1 Podcasts & Entertainment · 2 Street Interviews & Public Entertainment · 3 Interesting & Unbelievable Stories.
  - **As histórias (Categoria 3) são a prioridade clara.**
  - **As Categorias 1 e 2 são secundárias:** só entram quando há momentos genuinamente fortes.
  - **Sem quotas mínimas por categoria** e sem obrigação de street interview por ronda (N1 10-12, C8).
- **Séries ativas (camada editorial):**
  - SEPARATED & REUNITED: gémeos, ADN, reencontros;
  - SCAM STORIES: burlas e burlões enganados; nunca glorificar;
  - TV LEGENDS: ícones dos anos 70–90;
  - MONEY TWISTS: fortunas ganhas ou perdidas; sempre história, nunca conselho financeiro.
- **Critério principal: potencial de retenção e crescimento** da história (abertura forte, tensão, desfecho), para qualquer público.
- **Público** (N1 10-12, C11):
  - **preferência ligeira** por histórias que possam interessar ao público mais maduro que temos (dados de 10-12: 83% com 45+, Reino Unido);
  - **objetivo: ≥50% dos clips com "40+ appeal"**: temas, referências e experiências com ressonância para quem tem 40 ou mais anos. Conta o público da história, não a idade de quem aparece. Classificar cada candidato como 40+ / Broad / Younger appeal. É um objetivo, nunca uma razão para escolher uma história inferior (C14);
  - os 45+ **não são requisito nem limite**: **não excluir** histórias com potencial para públicos mais jovens;
  - nesses dados, comediantes americanos recentes e conteúdo jovem ficaram nas ~200 views. Usar como pista para testar, nunca para excluir.
- **Abertura em acontecimento ou tensão, e um desfecho memorável** (LEARNINGS R12). O nome famoso, sozinho, não chega.
- **Diversidade obrigatória:**
  - alternar temas (mar, sobrevivência, profissões, vícios e recuperação, emoção, coincidências, celebridades, desconhecidos, viagens);
  - nunca uma sequência só de crime ou prisão;
  - variar programas e pessoas;
  - Graham Norton só ocasionalmente;
  - não depender da LADbible nem de uma só fonte.

## Onde procurar (lista aberta; as fontes são ponto de partida, nunca limite)
- **Ficheiros de fontes:**
  - `tools/discovery/autopilot/sources*.json`;
  - `research_notes/Mic Drop growth intelligence/fontes_ronda11.csv` e `fontes_ronda13.md`;
  - a lista de fontes novas no LEARNINGS.
- **YouTube Data API** (grátis, oficial):
  ```bash
  cd <scratchpad> && env -u YT_API_KEY YT_API_ENABLED=1 YT_CAP_SEARCH=80 YT_CAP_GENERAL=9000 YT_API_STATE=$PWD/yt_api_state python3 script.py
  # no script: sys.path.insert(0,'/home/user/beetingapp/tools/yt_api'); import yt_api_search as Y; cl=Y.Client()
  # Y.search_ids(cl,q,pages=1) · Y.video_details(...) · Y.iso_dur(...) · Y.quota_used_today()
  ```
  Usar para localizar o **original completo** de cada achado: episódio, entrevista ou outras versões.
- **vidIQ:**
  - A pesquisa de outliers custa 5 créditos: **só com créditos disponíveis e dentro do uso aprovado** (≈1 por ronda). Com 0 créditos, não usar.
  - A importação (`vidiq_video_upload`) é grátis.

## Validação de cada candidato (todas obrigatórias)
1. **Formato da fonte:** horizontal, **sem legendas gravadas**, sem logótipo de terceiros, que não seja compilação.
   - Shorts verticais com legendas gravadas: rejeitar e procurar o original.
2. **Resolução:** HD.
   - O vidIQ importa até ~8 min em 1080p e até ~15 min em 720p; acima disso, só em 360p.
   - Preferir fontes ou excertos curtos.
   - 360p só em último recurso, para uma história excelente com imagem aceitável.
3. **Importar e confirmar:** `vidiq_video_upload` (URL do YouTube) → `vidiq_job_poll` até haver `videoUrl` → `curl -sS --fail -o <S>/engine/src/r{N}_<id>.mp4 "<url>"` → `ffprobe` para confirmar a resolução real (o vidIQ às vezes entrega cópias de baixa resolução).
4. **História completa no intervalo escolhido:** transcrever e confirmar que o essencial está todo lá (a transcrição é feita na skill `edicao`).
5. **Direitos:** sem evidência documental, o estado é **DIREITOS POR VERIFICAR** (Rights Registry).
   - Estar num canal oficial não é autorização.
   - Conteúdo de campanhas (Content Rewards) só com aprovação explícita, campanha a campanha.
6. **Conteúdo sensível:** crime e prisão focados nas consequências; sem instruções operacionais.

## Saída (interna, para a skill `edicao`)
Por candidato:
- fonte e programa;
- pessoa;
- link;
- ficheiro local e resolução;
- intervalo aproximado da história;
- categoria e série;
- motivo da escolha (acontecimento, tensão, desfecho), e a aprendizagem ou o padrão viral que a apoia, se houver;
- se serve um teste da ronda (ID), sem nunca baixar a qualidade da história por isso;
- appeal: 40+ / Broad / Younger;
- direitos.

Não entregar listas de ideias ao utilizador: a ronda entrega clips produzidos.

## Nunca
- Scraping, yt-dlp ou circunvenção.
- Gastar créditos pagos sem aprovação.
- Usar ferramentas de escrita do TikTok Social MCP.
