# Diário — oraculo
Ler as últimas 10 entradas no início. No fim de cada execução, acrescentar no topo: data, o que fiz, o que encontrei (com números), o que funcionou/falhou, o que passo a fazer diferente.

## 2026-12-26 (manhã)
- Fiz: score.py train + rank; porteiro validar; hourly.py; resíduos; leitura da conta (25-12 ainda a 0 = latência); análise dos 3 clips do Natal com as views às 12 h e a retenção.
- Encontrei: ML estável (LOO 0,48; temporal 0,43; top 20% 52%/53%). Natal: Elton na mediana às 12 h; Culkin e Steve Martin abaixo; retenção normal (10 s 0,40–0,43) → não é o formato. Elvis em queda (4.º em 5 dias). 23h UTC é a pior vaga (n=3). Seguidores 1 275 (+6 em 12 h).
- Limites: n muito pequeno; as views diárias de 25-12 só chegam amanhã.
- Fazer diferente: comparar sempre os clips novos com a mesma idade (views às 12 h), não com o total; reler o Natal às 48 h.

## 2026-12-26 (teto ≥50k e KPIs semanais)
- Fiz: porteiro.py + `teto` (índice de cauda >50k e marcas do molde ≥50k) e `kpis` (seguidores/semana, clips ≥50k, % ≥5k às 48 h com limites seguros); testes; ordem por teto da seleção R44 e dos agendados 26–28-12; LEARNINGS e quadro. Cálculos leves (máquina carregada).
- Encontrei: só 5–7 casos ≥50k → não há probabilidade validável; o índice põe 3 dos 5 no top 19% (validação temporal). Os ≥50k distinguem-se pelo tipo de história (papel recusado, set, perigo com um ícone, custo em $), não pelo nº de nomes. Semana 18–24-12: +696 seguidores, 3 ≥50k, 41% ≥5k às 48 h.
- Limites: as marcas foram tiradas dos mesmos 6 casos (circular até haver dados novos); as captions dos agendados 26–28-12 só têm o início; o índice depende muito da palavra 'movie/film/set' (on_set ×7,6).
- Fazer diferente: validar as marcas de teto com os clips de 27-12 em diante (ler às 48 h e ver se os que têm ≥2 marcas passam mais vezes os 50k); garantir uma leitura entre as 40 e as 56 h de cada clip.

## 2026-12-25 (noite, 2.ª vaga: flops e porteiro)
- Fiz: juntei os vídeos TikTok aos clips (clips.json) e aos .tsv dos primeiros 10 s (72 de 77 desde 10-12; tempos da fonte convertidos com os segs); autópsia dos flops <500 vs ≥5k desde 15-12 com retenção 3 s/10 s; criei tools/growth/porteiro.py + test_porteiro.py (validação só temporal); corri-o nos agendados de 26–28-12 e em cacador_r44, pioneiro e radar; LEARNINGS (fim) e quadro.
- Encontrei: base 45% ≥5k, 23% <500 (n=44). 8 em 10 flops eram previsíveis (≤1 famoso, originais, fontes fracas, fora do pico). Porteiro: travou 7 de 10 flops e 0 virais; bate a regra simples (que travava 4–9 virais). Os sinais dos 10 s (premissa +0,45 de resíduo) ficam como razões, porque não melhoraram as duas probabilidades num teste temporal.
- Falhou/limites: acrescentar nomes à lista partiu o modelo (George Michael/Michael Caine; Tommy/Jilly Cooper): R² temporal 0,44 → 0,36 até corrigir os apelidos ambíguos. Os limiares do porteiro foram escolhidos nos mesmos 44 vídeos. Nos candidatos do backlog o texto PT inflaciona o nº de pessoas. Captions completas de R42/R43 não estão versionadas (usei o caption_inicio).
- Fazer diferente: depois de mexer em L2/L1 correr score.py train e confirmar o R² temporal; reler Culkin, Elton, Steve Martin e Carvey às 48 h; recalibrar o porteiro todas as semanas (validar) e pedir ao Maestro as captions finais em captions/r4x.json.

## 2026-12-25 (noite, sessão de melhoria)
- Fiz: leitura MCP grátis (40 vídeos, 1 269 seguidores, contas diárias até 24-12) → data/social_video_list_2026-12-25b.json e 24-12 no social_account; experiências de features com validação temporal (treino só com o passado, prever os 10 seguintes); score.py v4 (pessoas em vez de palavras, −7 features, λ=3, validação temporal no train, histórico de quem conta no rank); análise T-DENS/T-VOL; alavancas de seguidores; backlog: R43 feito, top 10 para 29-12 (prioridade_oraculo).
- Encontrei: a validação honesta (temporal) do v3 era R² 0,29 (não 0,44). Bug: a contagem de famosos usava palavras → "Robin Williams" = 2 famosos, "Costner's"/"#kevincostner" = 0. v4: temporal 0,44, top 20% 60%; LOO 0,48. Conflito/recusa, "mega-lenda", nome no início, pergunta, seguidores, hashtags: sem ganho temporal (não adotados). Seguidores: top 3 clips = 63%. 3 clips/dia não sobem o resíduo (22-12 +0,02). 24-12: 356 721 views, +169 seguidores (melhor dia).
- Falhou/limites: top 20% LOO desceu 65% → 52% (ruído; AUC igual); o ajuste de histórico no rank não foi validado; a lista de pessoas é manual (acrescentar nomes novos em L2 no score.py). Steve Martin (25-12 22:00Z) não estava na leitura.
- Fazer diferente: reportar sempre o R² TEMPORAL como número principal; ao acrescentar uma pessoa nova, pô-la em L2 (e em L1 se não for lenda para o público 55+); ler o Natal e o T-DENS às 48 h (27-12 22Z e 31-12).

## 2026-12-25 (manhã, Natal)
- Fiz: leitura MCP só de leitura (20 vídeos + contas diárias 12–23-12) guardada em data/social_video_list_2026-12-25.json e data/social_account_2026-12-25.json; score.py train + rank; hourly.py; resíduos; T-HORA, T-DENS, T-VOL; backlog: 5 histórias R42 → "feito R42 (agendado 27-12)"; LEARNINGS (linhas ML, T-HORA, T-DENS).
- Encontrei: 1 258 seguidores. ML R² CV 0,44 / top 20% 70% (n=153), sobe face a 0,42/66%. Com a leitura de 24-12 (rótulos curtos) dava 0,42/63% → o aviso do diário de 23-12 funcionou: a queda era dados. T-HORA 17h +0,67 (n=4) vs 19–23h −0,03 (n=27). T-DENS 4×2 h: +0,31 e −0,10; sem canibalização. T-VOL: taxa de clips ≥5 k 24% (≥7 clips/dia, n=41) vs 53% (≤5/dia, n=34); views diárias da conta seguem a tendência, não o nº de clips.
- Falhou/limites: contas diárias de 24-12 sem dados (latência TikTok) [PENDENTE]; o T-VOL compara períodos diferentes (as histórias melhoraram ao mesmo tempo que o volume desceu) → não é causal. O rank continua a pôr a 2.ª Douglas/Club Random no topo (o modelo não sabe que a 1.ª falhou).
- Fazer diferente: antes de treinar, se a leitura mais recente tiver rótulos curtos, fazer uma leitura MCP nova com captions completas (é grátis e só leitura). Ler o Selleck (17h) às 48 h (29-12 17:00Z) para fechar o T-HORA com n=5.

## 2026-12-23 (manhã)
- Fiz: score.py train + rank; hourly.py (leituras 22-12 18–23Z); ledger.py; resíduos T-ESP e T-VIDIQ; backlog: 4 histórias R37 "em produção" → "feito R37"; estado de T-ESP/T-VIDIQ na tabela do LEARNINGS.
- Encontrei: 972 seguidores (09:48Z; 755 a 21-12 → +217 em 2 dias). Springsteen×Elvis 71,8 k (+73 seg., 48 s médio, 30% completo), Joel SNL 38,2 k (+27 seg.), Scorsese 4,3 k em 11 h, Ringo 3,6 k/14 h, May 1,0 k/13 h, Cavill 509 (fraco), Koepcke 129 (8,3 s).
- BUG corrigido no score.py: a leitura de 23-12 traz rótulos curtos ('Kiefer', 'Ferrell Elf') e nenhuma duração, e o dataset ficava com a última leitura → apagava as captions e durações completas. R² CV tinha caído para 0,35; com a correção (caption mais longa, 1.ª duração conhecida; resid usa o publicacoes.csv a ±20 min quando a caption é curta) volta a 0,42–0,43, top 20% 66%, n=146. Fatores: dois famosos ×2,6 (n=54), reticências ×2,1, set/rodagem ×8,2 (n=14), música ×2,4 (n=7), UK ×1,8.
- T-ESP: 1 h +0,14 (n=5) vs 1 h 30 +1,01/−0,12 nas duas noites (n=3+3) → sem diferença consistente; a variância dentro do braço (±1) é maior que qualquer diferença entre braços. T-VIDIQ: 2.ª leitura sem penalização → proposto ADOTAR.
- Falhou/limites: ledger.py liga só pela caption → as publicações de 21–22-12 ficam [PENDENTE] (a leitura de 23-12 só tem rótulos). Não editei o ledger.py (fora da minha licença): proposta ao Maestro.
- Fazer diferente: verificar sempre se uma leitura nova tem captions completas antes de treinar (comparar o R² CV com o da véspera: uma queda de >0,05 é sinal de dados estragados, não de mudança real).

## 2026-12-21 (segunda: revisão semanal + manhã)
- Fiz: leitura MCP (755 seguidores, 60 vídeos 12–21-12, audiência horária 14–19-12); ledger.py, hourly.py; score.py train/rank; relatório reports/growth/semana_2026-12-21.md; LEARNINGS (Em vigor 12 linhas, T-CR na tabela, T1–T7 → Histórico); backlog: Ferrell "feito R37", May/Ringo/Springsteen-Graceland/Joel "em produção R37".
- Encontrei: +371 seguidores na semana (+90 em 24 h); mediana/vídeo 1 351 (n=40). Ferrell 9,3 k/17 h (res +1,31) e Sheen 7,7 k/10 h, ambos fora da janela e fora do publicacoes.csv. Farol (original) 83 views, 2,3 s. T-ESP 1 h: res. provisório −0,12 (n=5), canibalização n=3 sem padrão; T-VIDIQ −0,12 vs +0,05 (n=11/9). Programas: J. Ross/RTÉ/Theroux/Stern no topo; Club Shay Shay/Rogan/Modern Wisdom/Armchair em baixo; Graham Norton 700 (n=7).
- Mudei score.py: CV agrupado por história (0,45 vs LOO 0,46: os reposts pesam pouco), #latelateshow → UK/IE, +25 nomes famosos (o rank ignorava Rickles, Hendrix, Ferry, Dylan…), comando `resid`. hourly.py: captions a partir das listas completas.
- Falhou/limites: agrupamento pelo início da caption só apanhou 4 reposts (o Connery/golfe com captions diferentes escapa); T-YT sem leitura (não gastei créditos); quadro sem linhas riscadas para arquivar.
- Fazer diferente: medir a canibalização sobre todos os vídeos <48 h (proposta ao Maestro); comparar resíduos só com a mesma idade (≥48 h) — a 22-12 18–23 UTC o braço 1 h chega às 48 h; ler Koepcke às 48 h (23-12 18:00Z).

## 2026-12-20 (manhã)
- Fiz: score.py train (n=120, R² 0,57, CV 0,42, top-20% 58%); rank do backlog; hourly.py (T-ESP vazio); resíduos dos 20 vídeos da leitura 09:50 UTC (665 seguidores).
- Encontrei: o fator "sport ×8,4" = 3 clips da mesma história Connery/golfe (duplicados → o leave-one-out não o apanha); "on_set" n=6 (2 duplicados Caine + Hardy/Bane). O rank punha 10 histórias de futebol no topo por isso, e usava a duração do vídeo-fonte (534 s → ×1,4) em vez da do clip, e incluía histórias já feitas.
- Mudei score.py: rank só 'por fazer', duração-alvo 60 s, ignora fatores com n<5; train guarda e mostra n por fator.
- Top 8 (corrigido): M. Douglas/Kirk (Club Random, esperar 48 h da 1.ª), Scorsese/De Niro, O'Toole, Gene Wilder, Springsteen/Elvis, Brian May/Freddie, Ringo, Theroux/Harrison Ford.
- Testes: nada para ADOTAR; T-VIDIQ resíduos mistos (mediana −0,70 vs +0,03, n=4/4, <24 h).
- Fazer diferente: validação cruzada agrupada por história (os duplicados inflacionam o CV); verificar o suporte (n) de cada fator antes de passar um "×N" ao quadro.

