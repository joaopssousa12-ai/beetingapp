---
name: estudo-virais
description: Estuda concorrentes, tendências e formatos virais relevantes para o Mic Drop (histórias reais com potencial de retenção e crescimento, lendas da TV, entrevistas de rua, podcasts) e transforma-os em oportunidades e hipóteses, sem mudar regras. Usar mensalmente ou quando o utilizador pede um estudo de virais, de concorrentes ou de tendências.
---

# estudo-virais: concorrentes, tendências e formatos

## Passo 0: regras
1. Ler `.claude/skills/ronda/REGRAS.md`: N0, o protocolo de conflitos e N6, porque tudo o que sai daqui é hipótese.
2. Ler `tools/growth/LEARNINGS.md`: "o que funcionou" e os padrões já vistos.
3. Ler `research_notes/Mic Drop growth intelligence/competitors.md` e `.csv`, e `research_notes/Crescer seguidores no TikTok/*.md` (algoritmo, conversão, regras das páginas de clips, riscos).
4. Ler o último relatório semanal, para cruzar com os nossos números.

## O que estudar
1. **Concorrentes:** páginas de clips de talk shows, histórias reais e entrevistas de rua. Para cada um:
   - formatos;
   - duração;
   - hooks;
   - capas;
   - frequência;
   - temas com mais views;
   - como fazem as partes.
2. **Tendências e temas com potencial de retenção e crescimento, sem limitar o público.** Os dados demográficos atuais (45+, Reino Unido e Irlanda) são hipótese a testar, não limite (C11). Exemplos:
   - lendas dos anos 70–90;
   - reencontros;
   - burlas;
   - dinheiro;
   - nostalgia de TV.
3. **Formatos que estão a resultar:**
   - abertura no evento;
   - texto no ecrã;
   - partes;
   - séries com nome;
   - capas com pessoa de meio corpo.
4. **Novas fontes candidatas,** que depois passam pela validação da skill `descoberta`.

## Ferramentas
- **YouTube Data API (grátis, dentro das quotas):**
  ```bash
  env -u YT_API_KEY YT_API_ENABLED=1 python3 tools/yt_api/yt_api_search.py ...
  ```
  A chave é injetada pelo proxy: **nunca a mostrar nem a ler**.
- **vidIQ:**
  - leituras gratuitas, como `youtube_search` e `trending_videos`, quando estão disponíveis;
  - ferramentas que **gastam créditos** (outliers, por exemplo, custa 5) **só com créditos disponíveis e aprovação do utilizador**. Ver o saldo com `vidiq_balance` primeiro.
- **TikTok Social MCP:** só leitura (`discovery_search`, benchmark).
- **WebSearch:** artigos e estudos sobre tendências, sempre com fontes.

## Saídas
- `research_notes/Mic Drop growth intelligence/estudo_virais_AAAA-MM.md`, com:
  - resumo;
  - tabela de concorrentes;
  - padrões, cada um com [HIPÓTESE] e a evidência;
  - oportunidades por categoria e série;
  - fontes candidatas;
  - riscos (direitos, políticas).
- Atualizar `competitors.csv` quando entram concorrentes novos.
- **Oportunidades:**
  ```bash
  python3 tools/growth/growth.py add-opportunity --term "..." --kind ... --pillar <categoria> --sources "..." --angle "..." --confidence low|medium|high
  ```
- **Propostas de mudança** de formato, duração, capas ou séries: secção "Propostas para aprovação". **Nunca aplicar sem autorização.**
- Commit e push.

## Mensagem ao utilizador (PT-PT)
1. 5 descobertas principais.
2. O que testar nas próximas rondas.
3. Propostas para aprovação.
4. Conflitos com regras aprovadas, se houver.

## Nunca
- Repostar ou copiar vídeos dos concorrentes. O estudo é só informação.
- Fazer scraping, usar yt-dlp ou circunvenção.
- Gastar créditos pagos sem aprovação, ou comprar planos.
- Mudar regras, séries ativas, a identidade visual, a bio ou o nome.
- Pôr dados pessoais do utilizador em pesquisas externas.
- Criar tarefas automáticas.
