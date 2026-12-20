# Diário — oraculo
Ler as últimas 10 entradas no início. No fim de cada execução, acrescentar no topo: data, o que fiz, o que encontrei (com números), o que funcionou/falhou, o que passo a fazer diferente.

## 2026-12-20 (manhã)
- Fiz: score.py train (n=120, R² 0,57, CV 0,42, top-20% 58%); rank do backlog; hourly.py (T-ESP vazio); resíduos dos 20 vídeos da leitura 09:50 UTC (665 seguidores).
- Encontrei: o fator "sport ×8,4" = 3 clips da mesma história Connery/golfe (duplicados → o leave-one-out não o apanha); "on_set" n=6 (2 duplicados Caine + Hardy/Bane). O rank punha 10 histórias de futebol no topo por isso, e usava a duração do vídeo-fonte (534 s → ×1,4) em vez da do clip, e incluía histórias já feitas.
- Mudei score.py: rank só 'por fazer', duração-alvo 60 s, ignora fatores com n<5; train guarda e mostra n por fator.
- Top 8 (corrigido): M. Douglas/Kirk (Club Random, esperar 48 h da 1.ª), Scorsese/De Niro, O'Toole, Gene Wilder, Springsteen/Elvis, Brian May/Freddie, Ringo, Theroux/Harrison Ford.
- Testes: nada para ADOTAR; T-VIDIQ resíduos mistos (mediana −0,70 vs +0,03, n=4/4, <24 h).
- Fazer diferente: validação cruzada agrupada por história (os duplicados inflacionam o CV); verificar o suporte (n) de cada fator antes de passar um "×N" ao quadro.

