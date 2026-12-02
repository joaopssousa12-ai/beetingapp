# Mic Drop — aprendizagem acumulada (atualizar a cada ronda; não criar outros ficheiros)

Etiquetas: [CONFIRMADO] dados reais com n suficiente · [HIPÓTESE] · [TESTE] em curso · [PENDENTE]

## Qualidade dos dados (TikTok Social MCP)
- [CONFIRMADO] Por vídeo há dados fiáveis de: views, gostos, comentários, partilhas, favoritos, tempo médio visto, % visto até ao fim, curva de retenção segundo a segundo, origem do tráfego e novos seguidores.
- [CONFIRMADO] As **visitas ao perfil por vídeo vêm sempre a 0**, mesmo quando o vídeo dá seguidores (Phil Collins: 5 seguidores e 0 visitas). A conta regista 3–10 visitas ao perfil por dia. → Tratar como **inconsistente**, não como zero.
- [CONFIRMADO] O `daily_new_followers` da conta vem sempre a 0. Usar a diferença diária de `followers_count`.
- [CONFIRMADO] Com menos de 24 h, `reach`, países e tipos de público podem vir a 0 ou vazios: é **atraso** da fonte, não zero. Os dados diários da conta só existem até D-1 (`end_date` tem de ser anterior a hoje).
- [CONFIRMADO] A demografia dos seguidores só aparece a partir de 100 seguidores.
- [CONFIRMADO] As pesquisas em tendência (`discovery_search`) vêm vazias para esta conta. As palavras recomendadas funcionam, mas sem volume.

## O que funcionou
- [CONFIRMADO, n=1] **Phil Collins / Modern Wisdom** (187 s, publicado a 01-12 às 20:52).
  - Em 14 h: 1 594 views, 100% Para Ti, 5 seguidores (3,1 por 1 000 views), 8 partilhas, 5 favoritos.
  - Retenção: 79% aos 3 s, 55% aos 10 s, 38% aos 30 s, 21% aos 180 s; 28% veem até ao fim.
  - É o único vídeo, entre os 37 publicados desde 24-11, a passar claramente das ~200 views.
  - **Ingredientes observáveis** (não provados como causa):
    - nome mundialmente conhecido;
    - curiosidade na legenda ("A tour, a phone call, and a song everyone knows");
    - história com desfecho.
- [CONFIRMADO, n=6] Todos os 6 seguidores atribuídos a vídeos desde 24-11 vieram de vídeos **>120 s do tipo história**.

## O que não funcionou
- [CONFIRMADO] Os conteúdos musicais e de campanhas (até 24-11) têm a pior retenção: 34% aos 3 s e 10% aos 10 s.
- [CONFIRMADO] Os vídeos de 100–130 s com início lento perdem mais de 75% do público aos 10 s (por exemplo "Part 2: one guitar…", "Long before Two and a Half Men…": 9–11% aos 10 s).
- [CONFIRMADO] As "Part 2" isoladas retêm pior do que a média das histórias.

## O que ainda não sabemos
- [PENDENTE] Se as histórias convertem melhor do que a comédia **em geral**. Com 15 histórias, a mediana de retenção não é melhor do que a do stand-up (aos 3 s: 46% contra 54%). Só o Phil Collins se destaca.
- [PENDENTE] Porque é que quase todos os vídeos ficam entre 150 e 300 views. É um facto observado; a causa é desconhecida.
- [PENDENTE] Se o enquadramento com faixas pretas ou o corte vertical em ecrã cheio muda a retenção nos primeiros segundos.

## Hipóteses a testar
- [HIPÓTESE H1] Histórias com **nome muito conhecido + mistério no início + desfecho** retêm e convertem acima da média da conta.
- [HIPÓTESE H2] Começar o clip na frase mais intrigante (sem setup) sobe a retenção aos 3 s.
- [HIPÓTESE H3] Vídeos curtos de comédia (30–60 s) retêm mais em % visto, mas convertem menos do que histórias longas.

## Testes em curso
- [TESTE T1 — dez 2026] 5 histórias "nome famoso + mistério", 1,5–3 min, de fontes variadas. Comparação com a mediana das histórias (ret. 3 s 46%; seguidores/1 000 ~0).
- [TESTE T2 — dez 2026] Abertura direta na frase-gancho em 5 clips de comédia vs os 5 anteriores do mesmo tipo.

## Fontes (Ronda 11)
- 25 novas fontes UK/US em research_notes/Mic Drop growth intelligence/fontes_ronda11.csv; 16 verificadas e acrescentadas a sources_p24.json (status: em prova).
- Prioritárias para T1: Would I Lie To You?, Fly on the Wall, Howard Stern, Dinner's On Me, The Rosebud, Jonathan Ross.

## Correção de rumo
- Ronda 10: afirmei como certo que o TikTok mostra cada vídeo a um primeiro grupo fixo de ~150–250 pessoas. Os dados não o provam — fica [PENDENTE].

## Alterações editoriais a considerar (não aplicadas)
- Aumentar moderadamente as histórias com convidados famosos, dentro do P4 e de histórias contadas em podcasts P2. Os pesos dos pilares mantêm-se até haver n ≥ 10 por grupo.
