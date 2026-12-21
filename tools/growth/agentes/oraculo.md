# Diário — oraculo
Ler as últimas 10 entradas no início. No fim de cada execução, acrescentar no topo: data, o que fiz, o que encontrei (com números), o que funcionou/falhou, o que passo a fazer diferente.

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

