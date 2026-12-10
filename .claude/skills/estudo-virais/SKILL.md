---
name: estudo-virais
description: Estuda concorrentes, tendências e formatos virais relevantes para o Mic Drop (histórias reais com potencial de retenção e crescimento, lendas da TV, entrevistas de rua, podcasts) e transforma-os em padrões, hipóteses e propostas de teste para o ciclo de aprendizagem, sem mudar regras. Usar mensalmente ou quando o utilizador pede um estudo de virais, de concorrentes ou de tendências.
---

# estudo-virais: concorrentes, tendências e formatos

## Passo 0: regras
1. Ler `.claude/skills/ronda/REGRAS.md`: N0, o protocolo de conflitos e N6, porque tudo o que sai daqui é hipótese.
2. Ler `tools/growth/LEARNINGS.md`: "o que funcionou", a secção "Ciclo de aprendizagem" (padrões de virais já vistos, testes ativos) e as hipóteses a testar.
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

## Como analisar (o objetivo é aprender, não listar virais)
Para cada clip viral relevante (que tenha muitas mais views do que a mediana da própria conta, não só muitas views):

| Dimensão | O que observar |
|---|---|
| História | Tipo, tema, quem conta, onde está a surpresa, desfecho |
| Hook | Primeira frase ou imagem, texto no ecrã, o que promete |
| Estrutura | Onde abre (acontecimento, tensão, pergunta), como sobe, onde está o payoff |
| Duração | Total, e em que segundo chega o payoff |
| Ritmo | Cortes por minuto, pausas, silêncios e reações mantidos ou cortados |
| Edição | Legendas, zoom, enquadramento, partes |
| Apresentação | Capa, título e caption |

Depois:
- **Agrupar em padrões:** um padrão exige **≥3 clips de ≥2 contas**. Um caso isolado é só um exemplo.
- **Comparar com os nossos clips:** o que fazemos igual, o que fazemos diferente e o que nunca testámos.
- **Converter em aprendizagem:** cada padrão dá uma **[HIPÓTESE] com uma proposta de teste** (uma variável, os clips, a métrica). **Nunca [CONFIRMADO]:** um padrão de virais só se confirma com um teste nos nossos clips (REGRAS §3.8). Antes de propor, confirmar no "Registo" e no "Histórico" do LEARNINGS que não foi já testado; se for repetição, justificar. Se cair num parâmetro livre (REGRAS §3.8), testa-se na ronda seguinte. Se não cair, é uma proposta para aprovação.
- **Cuidado com o enviesamento:** só se veem os virais que funcionaram (viés de sobrevivência). Procurar também clips da mesma conta e do mesmo formato que não funcionaram.

**Cadência:** de 4 em 4 semanas, dentro da análise semanal agendada (REGRAS 3.7.1), ou quando a `ronda` ou o utilizador pedirem. Na tarefa agendada, só ferramentas grátis.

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
  - padrões, cada um com [HIPÓTESE], a evidência (n de clips e de contas) e o que aprender;
  - oportunidades por categoria oficial e categoria de história, e ideias para os **30% de exploração** (temas, formatos e fontes novos, REGRAS 3.0);
  - fontes candidatas;
  - riscos (direitos, políticas).
- Atualizar `competitors.csv` quando entram concorrentes novos.
- **LEARNINGS, "Ciclo de aprendizagem":**
  - acrescentar os padrões em "Padrões de virais" (resumo curto e o link para o estudo);
  - acrescentar as hipóteses com o teste proposto em "Hipóteses a testar";
  - acrescentar as mudanças fora dos parâmetros livres em "Propostas para aprovação".
- **Oportunidades:**
  ```bash
  python3 tools/growth/growth.py add-opportunity --term "..." --kind ... --pillar <categoria> --sources "..." --angle "..." --confidence low|medium|high
  ```
- **Propostas de mudança** de formato, duração, capas, categorias de histórias ou **conceitos de Originals** (TOP 5, WHO WINS?, THE MIC DROP LIST, RANKED; com valor editorial próprio, sem narração; REGRAS 3.0, C15): secção "Propostas para aprovação". **Nunca aplicar sem autorização.**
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
- Mudar regras, categorias de histórias ativas, formatos Originals, a identidade visual, a bio ou o nome.
- Pôr dados pessoais do utilizador em pesquisas externas.
- Criar tarefas automáticas (a análise recorrente de 10-12 já está agendada, REGRAS 3.7.1; não criar outras).
