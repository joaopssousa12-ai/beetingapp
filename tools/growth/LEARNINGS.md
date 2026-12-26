# Mic Drop — aprendizagem acumulada (o Maestro mantém "Em vigor" curto; arquivo em tools/growth/arquivo/)

Etiquetas: [CONFIRMADO] dados reais com n suficiente · [HIPÓTESE] · [TESTE] em curso · [PENDENTE]

**Desde 10-12, as definições das etiquetas e as regras do ciclo estão em `.claude/skills/ronda/REGRAS.md` §3.8.** Um [CONFIRMADO] exige ≥2 leituras independentes com n ≥5 por grupo, ou um teste que isolou a variável. As entradas antigas marcadas "[CONFIRMADO, n=1]" são **factos observados** (aconteceu), não padrões: a skill `semana` reclassifica-as quando houver dados.

## Em vigor (resumo; o Maestro mantém ≤15 linhas; ler isto primeiro)
1. **A história é o mais importante.** Lendas a contar bastidores de outras lendas, com pormenor concreto e remate (A8 [CONFIRMADO], A11, A12).
2. **Dois nomes famosos (lenda × lenda)** no clip/caption ≈ ×3 views; um ≈ ×1,7 [CONFIRMADO 23-12: positivo em 4 retreinos seguidos ×3,2/×3,7/×3/×2,6, n=54; todos os virais >5 k são lenda × lenda]. Regra: cada clip tem de ter 2 nomes reconhecíveis. Semana 14–21-12: os 13 vídeos >5 k são todos lenda × lenda com momento concreto.
3. **Histórias de rodagem/set/papel** são as que mais sobem no modelo (n=11); desporto não tem suporte (n=3, mesma história). Melhores programas (mediana): Jonathan Ross, Late Late RTÉ, Theroux, Stern; piores: Club Shay Shay, Rogan, Modern Wisdom, Armchair [HIPÓTESE].
4. **≤60 s quando a história aguenta** (clips; originais = 75–90 s por pedido do utilizador 19-12, a medir); 90–120 s rende ~0,7× (Hardy/Bane 59 s = 351 k, 38% até ao fim; Ferrell 89 s = 9% até ao fim).
5. **Abrir no acontecimento**, nunca em setup (A1, A2).
6. **Caption** "[Lenda] fez X… [reviravolta]" (reticências ≈ ×2) e chip PESSOA × PROGRAMA.
7. **Publicar 19:00–00:00 Luxemburgo** (pico 18–21 h UTC), espaçamento em teste (T-ESP), nunca <1 h.
8. **Publicação via vidIQ não é penalizada** [CONFIRMADO 23-12: 2 leituras; 21-12 −0,12 vs +0,05; 23-12 +0,12 (n=10) vs +0,01 (n=48), ≥48 h]. Diz "não penaliza", não "é melhor". Springsteen 71,8 k e Joel 38,2 k saíram via vidIQ.
9. Fora das lendas (DNA, lotaria, conselhos, natureza, AI Stories) ficou quase tudo <300 views (A10); o Pioneiro testa 1–2/ronda, nunca mais.
10. Fontes: `data/fontes.csv` (mediana por programa); voltar às provadas quando há material, ~40% novas.
11. Velocidade: um vídeo com >3 000 views nas primeiras 3 h é sinal de viral → preparar Parte 2 / história parecida para a noite seguinte.
12. **Originais PAUSADOS** (21-12): noir 117 views/2,9 s, Koepcke 129/8,3 s; não produzir sem nova decisão do utilizador.

## Testes ativos
| ID | O quê | Desde | Ler | Estado |
|---|---|---|---|---|
| T-ESP | Espaçamento 1 h / 1 h 30 / 2 h na janela 19–00 (ver secção no fim) | 20-12 | ≥6 vídeos/braço | ativo: 23-12 resíduo mediano 1 h = +0,14 (n=5 clips, ≥48 h) · 1 h 30 = +1,01 noite 1 (n=3, ~36 h) e −0,12 noite 2 (n=3, <15 h); canibalização mediana −5% vs −19%; seg./1000 views mediana 0,86 vs 0,86 → sem diferença; 2 h começa 23-12 |
| T-VIDIQ | Publicação via vidIQ vs manual | 19-12 | 23-12 | 23-12: 2.ª leitura igual (resíduo vidIQ +0,12, n=10 vs manual +0,01, n=48, ≥48 h) → proposto ADOTAR |
| T-ORIG | Originais (animação + voz 14a), um género de cada vez: Cooper retirado (utilizador), noir do farol 20-12 18:04Z (83 views), Koepcke 21-12 18:00Z; depois 2 partes de 60–75 s, 4 semanas vs clips | 21-12 | 48 h após cada | ativo |
| T-YT | Cross-post para YouTube Shorts (@themicdrop_tv), público, 3/dia | 20-12 | 4 semanas | ativo (sem leitura) |
| T-CR | Mesma história ≤45 s vs ~60 s (% até ao fim, views 48 h), ≥5 pares | 20-12 | por par | à espera do 1.º par |
| T9/T10/T12 | Reencontros; dois nomes vs um; hook escrito | 15-12 | 23-12 | ler |
| T-EXP | Exploração sobrevivência sem celebridade (R38_05 Captain Eric Moody × QI, 82 s) vs mediana da semana | 21-12 | 7 dias após publicação | ativo (à espera de publicação) |
| T-DENS | Espaçamento e volume são a MESMA variável (utilizador 23-12): janela fixa 17–23h Portugal → 3 clips × 3 h (17/20/23), 4 × 2 h (17/19/21/23), 5 × 1 h 30 (17/18:30/20/21:30/23). Medir views totais do dia, seguidores do dia, resíduo mediano por clip e canibalização. Braço 4×2 h a correr 23, 24 e 26-12; depois alternar 4×2 h e 5×1 h 30 (≥3 dias cada). Utilizador 23-12: mínimo 4 clips/dia; 3×3 h só entra se houver evidência forte de muitas mais views (não testar por defeito) | 23-12 | domingo semanal | ativo; 25-12: 4×2 h 23-12 resíduo mediano +0,31 (n=4, 84 seg./dia, 251 k nos 4 clips) e 24-12 −0,10 (n=4, <24 h; 118 k no Daniels); sem canibalização visível (Moody 42 v/h antes do Daniels, 37–53 depois; Crowe acelerou depois do Burt); 5×1 h 30 começa 27-12; substitui T-VOL; leituras antigas do T-ESP (1 h / 1 h 30 em 19–00) ficam como contexto · **25-12 noite (Oráculo):** dias de 3 clips não dão mais por clip: 22-12 (3 clips) resíduo mediano +0,02 vs 4 clips 23-12 +0,16; Natal 25-12 (3 clips 18/20/22Z, fora do teste) Elton 417 views às 2 h vs mediana 299 às 2 h (19–24-12, n=17) → Natal não penaliza às 2 h [HIPÓTESE, n=2]. Spearman nº clips/dia × resíduo mediano −0,40 (13 dias, confundido com o tempo). Poder: σ do resíduo por clip = 0,70 → para ver ×1,5 entre braços seriam ~270 clips/braço; ×3 ≈ 38 → o resíduo por clip NÃO decide 4 vs 5. Decidir por seguidores/semana + canibalização: 31-12 diz se há canibalização grande; resposta firme sobre seguidores só com ≥2 semanas alternadas (~10-01) |
| T-HORA | Clip das 17h vs 19–23h (resíduo) | 23-12 | domingo | 25-12: resíduo mediano 17h +0,67 (n=4: Cooper −0,01, Ferrell +1,28, Crowe +2,31, Moody +0,05 [20 h]) vs 19–23h −0,03 (n=27; ≥48 h: +0,64 n=2 vs −0,03 n=21). Dentro do dia: 17h foi o melhor em 20-12 e 23-12, o pior em 24-12 → 17h NÃO penaliza [HIPÓTESE, n=4]; falta n≥5 (Selleck 27-12 17:00) |
| ML | Re-treino diário do score.py na manhã; R² CV e acerto top 20% registados por dia (tem de subir) | 23-12 | diário | **25-12 noite: modelo v4** (conta PESSOAS famosas e lendas clássicas, não palavras; −7 características sem sinal; λ=3). Validação TEMPORAL (passado→futuro, n=78): R² **0,29 → 0,44**, top 20% 47% → 60% (média de 3 arranques 46% → 56%); LOO 0,44 → 0,48 (o top 20% LOO baixa 65% → 52%: ruído de 31 vídeos, AUC igual 0,87). Não adotadas (sem ganho temporal): conflito/recusa/perigo (+0,007), lenda 'mega' (+0,01 só com v3), nome no início da caption, pergunta, seguidores/tendência, hashtags, hora 17–23. Rank: + histórico de quem conta (resíduo médio × k/(k+1)) · 25-12 manhã: R² CV 0,44 / 70% (n=153) · 23-12: 0,42 / 66% (n=146) |
| T-SERIE | Série "THE ROLE THEY TURNED DOWN" (rótulo no vídeo + caption) vs clips sem série | 24-12 | 1 semana | ativo |
| T12b | Título da capa escrito nos primeiros 3 s (faixa de cima) vs sem; retenção 3 s e % visto | 24-12 | ≥6 por braço | ativo |
| T-CTA | Pergunta fixa "Which legend should we do next?" + "You asked for it:" (comentários/1000) | 24-12 | 1 semana | ativo |
| CAL | Calibração semanal do Crítico (nota vs views 48 h) | 21-12 | segundas | ativo |

## Pedidos do público (escrito pelo Anfitrião; usado pelos Caçadores e pelo Contador)
| Data | Vídeo | Pedido | Estado |
|---|---|---|---|
| 2026-12-25 (leitura de 3 dias) | 13 vídeos com comentários novos, 196 comentários do público (Springsteen, Hardy/Bane e Robin Williams: só os mais recentes) | **Contagem 23 a 25-12:** pedido de história 1 (Jeff Daniels × SNL, já com fonte) · "more of these" literal 0, equivalente 1 (Sheen × Cruise, 3 likes: gosta de saber quem não ficou com o papel e porquê) · "what if" literal 1 (Crowe como Frodo) · imaginar outro ator no papel ~25 (contagem à mão; Crowe/LOTR quase todos: "great Boromir" 631 likes, "brilliant Aragorn" 70). Reforça THE ROLE THEY TURNED DOWN [HIPÓTESE]. **Pistas novas:** autobiografia do Rod Stewart (partidas com o Elton, faixa "brunettes make more money"; dito por um seguidor, por verificar) e Eric Stoltz/Michael J. Fox em Back to the Future | aberto |
| 2026-12-25 | Jeff Daniels × Clint Eastwood (7722948029333982497, >30 comentários) | Pedido explícito: **"Tell the story of you and Saturday Night Live"** (Jeff Daniels; outro seguidor lembra a máscara colada à cara) → candidato Jeff Daniels × SNL. Indiretos: Kurt Russell × Elvis (7722978668556881185): o público prefere o Elvis do Kurt (filme de 1979); Crowe/LOTR: Matt Damon/Avatar pela 3.ª vez e "e se fosse o Frodo?". ~80% dos comentários do Daniels são só emojis de riso e vários em espanhol. Elton × Rod e Culkin: 0 comentários [HIPÓTESE] | aberto |
| 2026-12-24 | Crowe/LOTR (7722547379223678241, ~60 comentários) | Pedido indireto repetido 2×: **Matt Damon recusou 10% do Avatar** ("bigger than this?") → candidato natural para a série THE ROLE THEY TURNED DOWN (Damon a contar, talk show/podcast HD). Comentário mais gostado (450 likes): "he would have been a great Boromir" → o público adora "e se" de elenco. Continuam as correções sobre o Stuart Townsend/Viggo (5+). Outros: Dylan × Stones puxa conversa sobre os Black Crowes (irmãos Robinson); Jeff Daniels × Clint, Burt × Clint, Moody/QI sem texto útil [HIPÓTESE, n≈60] | aberto |
| 2026-12-23 | Russell Crowe recusou o Senhor dos Anéis (7722547379223678241) | Sem pedido explícito. Sinal forte: os fãs de LOTR corrigem e acrescentam bastidores (o Viggo entrou à última hora já com as filmagens a decorrer, depois de o Stuart Townsend sair; o estúdio terá pensado no Nicolas Cage) com respostas longas entre seguidores → mais histórias "papel recusado/recast de última hora" em franchises grandes (LOTR, Star Wars, Bond, Harry Potter); o próprio Viggo a contar a chegada ao set é candidata natural [HIPÓTESE, n=5 comentários] | aberto |
| 2026-12-23 | Burt Reynolds × Clint Eastwood (7722577186846313761, tributo) | 0 comentários ~2 h depois de sair (leitura 20:43 UTC) [PENDENTE: reler amanhã] | aberto |
| 2026-12-22 | Springsteen × Elvis/Graceland (7721865433371954465) | Sem pedido explícito. Um seguidor lembra o Jerry Lee Lewis nos mesmos portões (1976, armado) e outros contam visitas a Graceland / à casa do Bruce → mais histórias "lenda × Elvis/Graceland" e Springsteen; a do Jerry Lee é candidata natural (procurar uma lenda a contá-la em talk show HD) [HIPÓTESE, n=3 comentários] | aberto |
| 2026-12-22 | Billy Joel × SNL (7721888223877729569) | Sem pedido. 21 k views mas só 3 comentários, todos contra o Chevy Chase/Bill Murray (2 escondidos pelo TikTok) → histórias SNL dão views mas comentários tóxicos sobre o Chase [HIPÓTESE, n=3] | aberto |
| 2026-12-21 | Charlie Sheen × Tom Cruise (7721544154114706710) | Sem pedido explícito. Sinal: debate de elenco (Stone queria o Cruise como Bud Fox; Born on the 4th of July; "The Oliverisms") com 5 respostas entre seguidores → mais histórias de Oliver Stone / papéis perdidos entre lendas [HIPÓTESE, n=3 comentários] | aberto |
| 2026-12-21 | Ann Wilson × Keith Richards (7721494259454446887) | Sem pedido explícito. Keith é o nome que mais comenta (15, mais da noite); testemunha do concerto de Boulder com George Thorogood e os Stones → mais histórias de Keith/Stones contadas por outras lendas [HIPÓTESE] | aberto |
| 2026-12-20 | Kiefer × MacGowan (7721080291720219943) | Sem pedido explícito. Sinal: interesse forte no Shane MacGowan (história pessoal de um seguidor sobre a generosidade dele; 'Shane don't hold no grudge') → reforça a Springsteen sobre MacGowan (rOlAxENYtpg) no backlog [HIPÓTESE, n=2 comentários] | aberto |
| 2026-12-20 | Dreyfuss (7720771022399622422) | Sem pedido explícito. 'Rob needs to be in more movies' (pessoa por confirmar; 1 comentário) [HIPÓTESE fraca] | aberto |

## Ciclo de aprendizagem (lido pela `ronda` antes de cada ronda)

### Aplicar na próxima ronda (aprendizagens em vigor; máx. ~10, cada uma com evidência)
*Atualizado pela `semana` e pela `estudo-virais`. Só parâmetros livres (REGRAS §3.8). Mudanças de regras vão para "Propostas para aprovação".*

| # | Aprendizagem | Etiqueta | Estado | Evidência | Aplica-se a | Última verificação |
|---|---|---|---|---|---|---|
| A1 | Abrir no acontecimento ou na tensão, sem setup | [HIPÓTESE] forte | ativa | Os 4 vídeos >2 000 views até 05-12 abrem num acontecimento (correlação, n=4, sem comparação controlada; ver T2) | edicao | 10-12 |
| A2 | Evitar inícios lentos em clips longos | [CONFIRMADO] | ativa | Clips de 100–130 s com início lento perderam >75% aos 10 s ("O que não funcionou", nov.) | edicao | 10-12 |
| A3 | Uma "Part 2" isolada retém pior: a Parte 2 tem de abrir num momento forte da própria história | [CONFIRMADO] (retenção) / [HIPÓTESE] (solução) | ativa | As "Part 2" retêm abaixo da média das histórias | edicao | 10-12 |
| A4 | Histórias = "tudo ou nada": a força está em acertar num vídeo grande, não na mediana | [HIPÓTESE] | ativa | Só histórias passaram as 5 000 views (Connery 35,7 k, Phil Collins 23,7 k, bombeiro ~16 k); a maioria fica nas ~200 | descoberta, ronda | 10-12 |
| A5 | A duração, por si só, não decide: houve êxitos curtos (Connery 67 s) e longos (Phil Collins 187 s) | [HIPÓTESE] | ativa | Top de 10-12 (n pequeno) | edicao | 10-12 |
| A6 | Nomes e lendas que o público atual reconhece (britânicos, TV clássica) | [HIPÓTESE] | ativa | Público 45+ e Reino Unido; Connery, Phil Collins e Vinnie Jones no top. **Preferência ligeira, nunca exclusão** | descoberta | 10-12 |
| A7 | A capa tem de mostrar a pessoa certa, nítida e de meio corpo | [CONFIRMADO] (erros de pessoa) / regra N1 | ativa | Erro Kevin Bridges / David Mitchell; Robin Williams | capas | 10-12 |
| A8 | Bastidores de lendas de Hollywood/rock contados por quem lá esteve, com pormenor concreto e remate, são o nosso formato vencedor | [CONFIRMADO] (views) / [HIPÓTESE] (seguidores) | ativa | 2.ª leitura independente (14-12): os 13 clips da semana com >2 500 views são todos lendas (Connery 64 k e 10 k, Clooney 57 k, Hoskins 34,6 k, Niven 22 k, Robin Williams/Reeve 17 k, Duvall 12 k, Keith Richards 6,6 k, Kirk Douglas 5,7 k…); n=13 vs 23 outros. Seguidores/1 000 ainda baixos (0,5–2,2) | descoberta, edicao | 14-12 |
| A9 | Nos vencedores, ≥20% veem até ao fim e a duração típica é 45–90 s; clips >110 s ficam a meio (10–14% até ao fim) | [HIPÓTESE] | ativa | Semana 14-12: % até ao fim dos 7 maiores 14–32% (mediana 26%), duração 58–110 s; Pollak/Nicholson 146 s e Tom Jones 175 s 10–14%. Correlação: não cortar o essencial; preferir histórias que cabem em ≤90 s | edicao, descoberta | 14-12 |
| A10 | Fora das lendas (DNA, lotaria, reencontros, Powerful Conversations, AI Stories) o lote desta semana ficou quase todo <300 views | [HIPÓTESE] | ativa | 14-12: 9 de 9 desses clips <300 views; tempo médio 4–12 s nos PC e AI vs ~28 s nas lendas | descoberta | 14-12 |
| A11 | Histórias sobre o Sean Connery contadas por quem trabalhou com ele são o nosso tema mais forte | [HIPÓTESE] forte | ativa | 15-12: Andy Garcia/Connery golfe 22,2 k (+17 seg.), Costner/Connery 5,1 k (+10) e repost 2,3 k; maior de sempre (64 k) também Connery. n=4 de 20 no top | descoberta | 15-12 |
| A12 | Bastidores de blockbuster com dois atores icónicos e um remate cómico curto (≤60 s) podem explodir e trazer seguidores | [HIPÓTESE] forte | ativa | 19-12: Tom Hardy/Christian Bale (Bane vs Batman, Jonathan Ross, 58,6 s) 272 k views, 38% até ao fim, 233 partilhas, 429 favoritos, **108 seguidores (0,4/1 000)**; maior de sempre. Seguem-se Cruise/Newman 34 k (+19), Robin Williams/Birdcage 19 k (+18), Sean Bean/Mr Bean 16,8 k (30 s, 33% até ao fim). n=1 para a explosão | descoberta, edicao | 19-12 |

*Estados: **ativa** (aplica-se) · **reavaliar** (contrariada em 2 leituras seguidas ou sem verificação há >8 semanas) · as **ultrapassadas** e **rejeitadas** passam para o "Histórico". Revisão a cada 4 semanas pela `semana` (REGRAS §3.8).*

### Orientação de público (desde 10-12; decisão do utilizador, ver REGRAS 3.1)
- **Leitura de 25-12 (Anfitrião; tabelas em `publico.md`, dados em `data/publico_2026-12-25.json`):**
  - Seguidores dos EUA 1,1% (21-12) → 14,8% (25-12), ~8 → ~188 pessoas; ~35% dos 517 novos. GB 42,8%. Falta a 2.ª leitura (01-01) e pode haver atraso nos dados do TikTok [HIPÓTESE].
  - Quem vê: mediana de EUA por vídeo 2,7% (até 05-12, n=45) → 4,3% (13–17-12, n=20) → 22,5% (21–24-12, n=16) [CONFIRMADO: sobe em 3 grupos independentes].
  - Rock/SNL em programa americano: mediana 52% EUA (n=7), contra 14% nos outros clips de programas americanos (n=17) e 8% nos do Reino Unido/Irlanda (n=18). O programa americano sozinho não chega [HIPÓTESE; tema definido depois de ver os dados; previsões para 27 e 28-12 em `publico.md` §4].
  - Horas: 17–23 h PT apanha o pico dos seguidores e não impede o alcance nos EUA; não mudar [HIPÓTESE]. Idade por vídeo: [PENDENTE], a API não dá.
- **Orientação de público [N1, 10-12, 4.ª decisão]:** pelo menos **50% dos clips de cada ronda com "40+ appeal"**, isto é, histórias com potencial de interesse para espectadores com 40 ou mais anos. Conta o público a quem a história pode interessar, não a idade de quem aparece no vídeo. É um **objetivo, não uma quota**: nunca se escolhe uma história inferior para chegar aos 50%. Cada clip é classificado como **40+ appeal**, **Broad appeal** ou **Younger appeal**. Histórias com potencial para públicos mais jovens continuam bem-vindas; a página não passa a ser exclusivamente para um público mais velho.
- A medir pela `semana`: a retenção e os seguidores por appeal (40+, Broad, Younger) e se os 40+ appeal confirmam a vantagem esperada. Para já é [HIPÓTESE], com base no público atual (83% com 45+).

### Registo de experiências

- **T-DUR2 (R40, 23-12, TRIBUTO Clint Eastwood)** — ativo. Curto (30–45 s): R40_01 Burt Reynolds/Conan (44,8 s). Comparação 55–80 s: R40_02 Jeff Daniels/Late Show (57,3 s), R40_03 Jeff Daniels/Tonight Show (59,5 s). Métrica: tempo total visto/view e seguidores/1000. Ler 7 dias após publicação. [TESTE]

- 21-12 revisão semanal (Oráculo): 755 seguidores (+371 na semana, +90 em 24 h). Mediana/vídeo 1 351 (n=40). T-ESP 1 h: 1 noite, resíduo provisório −0,12 (n=5), canibalização n=3 sem padrão; T-VIDIQ: −0,12 vs +0,05 (sem penalização); T-ORIG: farol 83 views (n=1); T-CR sem par; T1–T4 inconclusivos e T6/T7 rejeitados → Histórico. Relatório: reports/growth/semana_2026-12-21.md.

- 19-12 leitura (ciclo automático): R33 com 1–3 dias. Rob Schneider/Dreyfuss 5,3 k; Caine/Hanks 1,25 k; McCarthy/Streisand 791; **T12 (hook escrito) Kevin Bridges 408 e Caine/Dietrich [PENDENTE, não apareceu na pág. 1]**; Stamos 241. R34 (publicados em parte): Sean Penn 9,2 k (+11 seg.), Stephanie Mills 81 (<1 dia). Seguidores 424 (16-12) → 488 (17-12) → 598 (19-12). Ler T9/T10/T12 a 23-12.

- 16-12 R34 (8 clips, podcasts/talk shows novos: Armchair Expert, Club Shay Shay, Louis Theroux Podcast, Graham Bensinger + Jonathan Ross): sem teste de variável; comparação de fontes novas vs Graham Norton/Kimmel. Ler 7 dias após publicação.
- **T12 (hook escrito no 1.º frame, aprovado 15-12)** — ativo desde R33. Com texto: R33_01 (Caine/Dietrich) e R33_04 (Bridges/cavalo). Comparação sem texto: R33_02 (Caine/Hanks) e R33_03 (Stamos/Sinatra). Métrica: retenção 3 s/10 s e % visto. Ler 7 dias após publicação. [TESTE]
- **T9 (reencontros McIntyre's Big Show)** — ativo desde R33: R33_07 (Romesh). Comparar com a mediana das lendas. [TESTE]
- **T10 (dois nomes vs um)** — R33: dois nomes = R33_01, R33_02, R33_03, R33_05, R33_06; um nome = R33_04, R33_07. [TESTE]
- **Teste "Terra" (pedido do utilizador 15-12)** — 3 clips de paisagens (CC BY, sem música; música posta pelo utilizador na app): TERRA_01 (auroras, voz 14a), TERRA_02 (outono), TERRA_03 (Alpes). Métricas: views, seguidores/1000 views vs mediana das lendas. Fora da identidade da marca: só teste. [TESTE]
*Uma variável por teste; no máximo 2 ativos por ronda; leitura aos 7 dias. Estados: ativo · ler · mantido · rejeitado · inconclusivo · reavaliar. **Um teste concluído (mantido ou rejeitado) não se repete sem justificação escrita.***

| ID | Hipótese | Variável única | Clips de teste (ficheiro) | Comparação | Métrica principal | Estado | Resultado |
|---|---|---|---|---|---|---|---|
| — | T1–T7 movidos para o Histórico a 21-12 (Oráculo) | | | | | | |

### Histórico de aprendizagens (ultrapassadas e rejeitadas; não se apaga)
| # | Aprendizagem | Estado | Data | Motivo e evidência |
|---|---|---|---|---|
| T1 | Famoso + mistério no início retém acima da média | inconclusivo | 21-12 | Sem ret. 3 s na API e sem leitura >7 dias; arquivado 21-12 |
| T2 | Abrir direto na frase-gancho sobe a ret. 3 s | inconclusivo | 21-12 | Sem ret. 3 s na API e sem leitura >7 dias; arquivado 21-12 |
| T3 | Famoso + acontecimento > famoso sem acontecimento | inconclusivo | 21-12 | Sem ret. 3 s na API e sem leitura >7 dias; arquivado 21-12 |
| T4 | Lote variado de histórias vs comédia | inconclusivo | 21-12 | Sem ret. 3 s na API e sem leitura >7 dias; arquivado 21-12 |
| T5 | Hook com a frase do momento de maior impacto retém mais do que a frase da situação inicial | mantido | 21-12 | Teste lido 14-12: A (frase de impacto) vs B (situação inicial), % visto: mediana 36% (n=5: Niven 33, Tom Jones 27, Harris 38, Callie Rogers 36, Rachel Elwell 40) vs 27% (n=4: Caine 27, Pollak 28, D-Day 11, Ali 27). Views: A 2 690–22 258 vs B 57–4 471. Ret. 3 s [PENDENTE] (a API não dá). Confusão: nomes diferentes |
| T6 | Momentos reflexivos/emocionais de podcasts com música triste (adicionada pelo utilizador na app) atraem e retêm o público | rejeitado | 21-12 | Lido 14-12: Publicado: Huberman 178 views, 8 s de tempo médio, 4% até ao fim (mediana da semana 479 views, 12%). Restantes R23 não encontrados na conta [PENDENTE] 21-12: rejeitado (todos <200 views, n=3/1) |
| T7 | Categoria experimental **Powerful Conversations** (conselhos e reflexões de podcasts e entrevistas) atrai e retém tanto ou mais do que as histórias | rejeitado | 21-12 | Lido 14-12: Sinek 56 views (8 s, 1%), Mel Robbins 114 (9 s, 6%); Huberman PC_01 [PENDENTE]. Mediana das histórias da semana: 479 views, ~28 s, 12%. Seguidores 0. Proposta: parar a categoria (ver relatório 14-12) 21-12: rejeitado (todos <200 views, n=3/1) |

### Padrões de virais (escrito pela `estudo-virais`)
*Cada padrão com: o que se viu, em quantos clips e contas, e o que podemos aprender (→ hipótese ou proposta de teste). **Um padrão de virais fica sempre [HIPÓTESE] até ser validado por um teste nos nossos clips.***
Estudo de 10-12-2026: `research_notes/Mic Drop growth intelligence/estudo_virais_2026-12.md` (4 pesquisas vidIQ, TikTok, 30 dias).
- **V1 [HIPÓTESE]** Bastidores de lendas contados por quem lá esteve, com pormenor concreto e absurdo (≥8 clips, ≥6 contas; ex. Michael Caine 665k, Johnny Carson 273k). Reforça A8.
- **V2 [HIPÓTESE]** Nostalgia da TV britânica 70–90 (Benny Hill 158k, Walliams 611k, Freddie Starr 270k; 5 contas).
- **V3 [HIPÓTESE]** Onda reativa quando morre uma lenda (Michael Caine, 3 contas). Nunca testado por nós.
- **V4 [HIPÓTESE]** História real na 1.ª pessoa com a frase-choque como título (até 1M+; 4 contas). Nunca testado: proposta de teste de hook.
- **V5 [HIPÓTESE]** Título grande no primeiro frame + legendas dinâmicas: já fazemos; não mudar a identidade sem aprovação.
Estudo de 15-12-2026: `research_notes/Mic Drop growth intelligence/estudo_virais_2026-12-15.md` (2 pesquisas vidIQ, 61 breakouts, 30 dias).
- **V6 [HIPÓTESE forte]** Lenda conta história sobre outra lenda (dois nomes famosos): ≥12 clips, ≥10 contas, 100k–6,5M. Reforça V1/A8/A11. Teste T10.
- **V3+ [HIPÓTESE]** Onda de morte do Michael Caine (01-12): ≥4 contas, até 6,5M. Proposta: protocolo "tributo" (aprovação).
- **V7 [HIPÓTESE]** Podcasts UK de celebridades (Alan Carr, Romesh, Walliams, Life in Film) em páginas de fãs: 5 clips, 5 contas, 123k–611k. Teste T11.
- **V8 [HIPÓTESE]** Reencontros com celebridade (McIntyre's Big Show, BBC, 0,85–5,2M): teste T9.
- **V9 [HIPÓTESE]** Veteranos/gerações antigas com dignidade (4 clips, 4 contas, até 783k). O nosso D-Day fez 57 (abertura lenta): testar só com abertura de impacto (T5).

### Propostas para aprovação (não aplicadas)
*Mudanças a regras, à identidade visual, ao pipeline, às ferramentas, às séries ou ao volume que os dados sugerem. Só passam a regra com aprovação do utilizador (registo no REGRAS.md com data).*
- (25-12, Oráculo) **Em vigor 2** — reformular como "cada pessoa famosa a mais ≈ ×1,6 e cada lenda clássica (Hollywood/rock/TV UK) ≈ ×1,7" (modelo v4, validação temporal). O "dois famosos ×3" de v1–v3 estava inflacionado: "Robin Williams" ou "Keith Richards" contavam como 2 famosos (2 palavras da lista) e "#kevincostner"/"Costner's" não contavam. Mediana real por nº de pessoas (n=156): 0 → 215 · 1 → 360 · 2 → 2 845 · 3 → 9 153. A regra (2 nomes por clip) mantém-se; muda só o número.
- (25-12, Oráculo) **Volume:** 5×1 h 30 como padrão SE houver 5 clips/dia com previsão v4 ≥ mediana do backlog; se não, 4 (a 5.ª história fraca custa mais do que rende). Base: os 3 melhores clips da semana deram 63% dos seguidores (277/437, 34 clips) → seguidores ≈ nº de virais ≈ nº de bilhetes × qualidade; sem canibalização visível até agora.
- (15-12) Protocolo "tributo" e teste A/B de texto no 1.º frame: **aprovados a 15-12** (REGRAS). Teste = T12.

## Qualidade dos dados (TikTok Social MCP)
- [CONFIRMADO] Por vídeo há dados fiáveis de: views, gostos, comentários, partilhas, favoritos, tempo médio visto, % visto até ao fim, curva de retenção segundo a segundo, origem do tráfego e novos seguidores.
- [CONFIRMADO] As **visitas ao perfil por vídeo vêm sempre a 0**, mesmo quando o vídeo dá seguidores (Phil Collins: 5 seguidores e 0 visitas). A conta regista 3–10 visitas ao perfil por dia. → Tratar como **inconsistente**, não como zero.
- [CONFIRMADO] O `daily_new_followers` da conta vem sempre a 0. Usar a diferença diária de `followers_count`.
- [CONFIRMADO] Com menos de 24 h, `reach`, países e tipos de público podem vir a 0 ou vazios: é **atraso** da fonte, não zero. Os dados diários da conta só existem até D-1 (`end_date` tem de ser anterior a hoje).
- [CONFIRMADO] A demografia dos seguidores só aparece a partir de 100 seguidores.
- [CONFIRMADO] As pesquisas em tendência (`discovery_search`) vêm vazias para esta conta. As palavras recomendadas funcionam, mas sem volume.


*Secções antigas (O que funcionou, Rondas 12–13, regras de produção de 05-12, hipóteses e ferramentas antigas) foram movidas a 19-12 para `tools/growth/arquivo/LEARNINGS_ate_2026-12-19.md`. Continuam válidas como histórico.*

## 19-12 — análise avançada (modelo v2 → v3 + horas do público)
- **Modelo v3 (19-12, auditoria):** + programa (talk show UK/US, podcast) e tipo de história (set/rodagem, música, desporto). n=120: R² CV **0,26 → 0,42**, acerto top 20% 58%. Set/rodagem ×8,5 e desporto ×8,4 (n pequeno, [HIPÓTESE]); UK ×1,8, US ×0,7.
- **Modelo `score.py` v2:** novas variáveis (hora de publicação, fim de semana, nº de famosos, emoji de riso, gancho com reticências), exclui vídeos com <48 h e mede-se com validação cruzada. n=125: R²=0,40 no treino, **0,26 em validação cruzada**, acerta em **60 %** dos vídeos do top 20 %. O que pesa: dois famosos ×3,7; um famoso ×2,5; palavra de história ×1,8; ≤60 s ×1,5; pico 17–22 h UTC ×1,4; 90–120 s ×0,6. [HIPÓTESE] fim de semana ×0,6 e emoji 😂 ×0,7 — provavelmente confundidos com a época (os primeiros vídeos, mais fracos), não usar como regra ainda.
- **Atividade do público (API, 12–17-12):** pico 18–21 h UTC (19–22 h Luxemburgo / 18–21 h Reino Unido); ainda alto às 22–23 h; vale 2–6 h UTC. 56 % 55+, 27 % 45–54; 55 % Reino Unido, 8 % Irlanda.
- **Últimos 20 vídeos:** os ≤60 s têm a melhor conclusão (Hardy/Bane 59 s → 292 k views, 38 % viram até ao fim, 119 seguidores; Sean Bean 30 s → 17 k, 33 %). Os de 84–100 s ficam em 4–25 % de conclusão. [HIPÓTESE] reforçada: cortar para ≤60 s quando a história aguenta.
- **Agenda 19/20-12 (publicada por nós via vidIQ):** 19-12 UTC: Kiefer 18:15, Statham 19:17, Hardy (carros) 20:00, M. Douglas 21:00, Cavill 22:00, K. Richards 23:00; 20-12 UTC: Jackman 00:00, Daltrey 12:00, Crowe 17:00, McCoist 19:00. Ler às 24 h e às 48 h vs os manuais.
- **19-12 (tarefa diária):** 616 seguidores (+3 desde a leitura das 18h; ~+128 desde 17-12, quase tudo do Hardy/Bane). Hardy/Bane 293,5 k (+1,1 k em 20 min, a abrandar). Sem vídeos novos >5 k hoje. Kiefer (publicado via vidIQ) 158 views em 30 min, 31 s de tempo médio, 15,7% até ao fim — à frente do Costner manual (347 em ~55 min, 23,7 s). [HIPÓTESE] a publicação via vidIQ não está a ser penalizada; ler às 24 h. Modelo: n=117 (a leitura nova exclui <48 h), R² CV 0,26, acerto top 20% 57%; backlog no topo: Dave Grohl (Grammys), Springsteen (Graham Norton), Ferguson/Beckham, Hugh Grant.
- **19-12 (reagendado, 2 h de intervalo):** sábado UTC: Statham 19:17, Hardy (carros) 20:03 (saíram com 46 min, o utilizador pediu 2 h), M. Douglas 22:00, Jackman 00:00; domingo 20-12 UTC: McCoist 11:00, Crowe 13:00, Daltrey 15:00, K. Richards 17:00, Cavill 19:00.

### Teste T-ESP — espaçamento entre publicações (19-12, desenho final aprovado pelo utilizador)
- Janela fixa 19:00–00:00 Luxemburgo (18–23 h UTC). Braços: **1 h** (6/noite: 19,20,21,22,23,00), **1 h 30** (4/noite: 19:00, 20:30, 22:00, 23:30), **2 h** (3/noite: 19, 21, 23).
- 1.ª noite: 20-12 = braço 1 h. Depois rodar 1 h 30 → 2 h → repetir até ≥6 vídeos por braço (≈ 2 noites cada).
- Equilíbrio: antes de agendar, ordenar os clips por `score.py rank` e distribuir fortes e fracos por igual entre braços; rodar a posição (o clip mais forte não fica sempre às 21 h).
- Medição (a qualidade do vídeo confunde as views brutas, por isso não se comparam views diretamente):
  1. **Resíduo**: log10(views 48 h) − previsão do `score.py` (que já conta nome famoso, duração, hora). Compara-se a mediana do resíduo por braço.
  2. **Canibalização (cada vídeo é o seu próprio controlo)**: views/hora do vídeo anterior na hora antes vs na hora depois de sair o seguinte. Exige leituras de hora a hora nas noites de teste.
  3. Seguidores por 1000 views por braço.
- Decisão: só se a diferença for consistente nas duas medidas e nas duas noites de cada braço; senão = sem diferença → ficar com 1 h (mais vídeos no pico). [PENDENTE]

### 20-12 (domingo): janela alargada
- Pedido do utilizador: ao domingo começar às 17h de Portugal (= 17:00 UTC = 18h Lux). Teste: Will Ferrell (R37_04) às 17:00Z, antes do braço de 1 h (18–23Z). Comparar views/48 h com a mediana da noite. [HIPÓTESE]
- Cooper (D.B. Cooper) retirado do TikTok por decisão do utilizador; o noir do farol (A2) entrou às 18:00Z.

## Atualização 23-12 tarde (utilizador)
- **T-ESP braço 2 h passa a 4 clips/dia: 17:00, 19:00, 21:00, 23:00 (hora de Portugal = UTC).** Testa também se o horário das 17h vale a pena (comparar resíduo do clip das 17h vs 19–23h).
- **Tributo Clint Eastwood (morreu 22-12):** R40_01 Burt Reynolds 23-12 19:00 (+YouTube), R40_03 Jeff Daniels/carro 24-12 19:00, R40_02 Jeff Daniels/Dumb and Dumber 26-12 19:00.

## Marco 1 000 seguidores (23-12, captura do utilizador)
- Desbloqueado: **TikTok Shop para Criadores** (a confirmar se funciona com conta do Luxemburgo; antes estava indisponível) e **Recompensas de LIVE** (elegível ✓). LIVE continua em standby até decisão do utilizador.
- Aos 10 k: **Listas de reprodução** (usar para séries/Partes 1-2) e **Presentes de Vídeo**. Critérios extra: Verificação, Subscrição.
- Próximo passo: utilizador corre "Check eligibility" no TikTok One (projetos de marca exigem ≥1 000). Embaixador atualiza o media kit com 1 000.
- **TikTok One indisponível no Luxemburgo** (captura do utilizador 23-12: "TikTok One launched in your country or region" ✗). Junta-se a Creator Rewards e TikTok Shop. Monetização TikTok = só acordos diretos com marcas/agências (fora da plataforma, contacto feito pelo utilizador) e afiliados externos. Nunca contornar a região (VPN/morada falsa).

## 25-12 noite — modelo v4 e alavancas de seguidores (Oráculo)
- **Modelo v4** [CONFIRMADO como melhoria de previsão, validação temporal n=78]: R² temporal 0,29 → 0,44; LOO 0,44 → 0,48. Pesos (n=156, ≥48 h): cada pessoa famosa ×1,6, cada lenda clássica ×1,7 a mais, rodagem/set ×7,6 (n=14), talk show UK ×1,8, reticências ×1,6, hora de pico ×1,7, fim de semana ×0,6, música ×1,4 (n=9).
- **Seguidores concentram-se nos virais** [CONFIRMADO, 34 clips 19–24-12]: 3 clips = 63% dos seguidores, 6 clips = 78%. Seguidores/1 000 views: 0,79 nos clips ≥5 k vs 1,3 nos <5 k; dentro dos ≥5 k, rock/música converte mais (Penn 1,44 · Keith 1,37 · Dylan 1,27 · Ringo 1,21 · Springsteen 1,18) do que cinema (Crowe 0,54 · Ferrell 0,69 · Dreyfuss 0,69) [HIPÓTESE, n=13]. Tempo médio visto ~ log views r=0,79 (todos); % até ao fim r=0,69.
- **Alavancas (por efeito esperado em seguidores/semana):** (1) taxa de virais = escolha da história (lenda × lenda com rodagem/recusa/perigo; rank v4) — é onde está ~80% dos seguidores; (2) nº de bilhetes (5/dia em vez de 4 = +25% de tentativas, se a 5.ª história não for pior e não houver canibalização); (3) conversão no viral (seguidores/1 000 varia 0,5–1,4: série reconhecível + Parte 2/história parecida na noite seguinte quando um clip passa 3 k em 3 h). Próximos testes: T-SERIE com seguidores/1 000 como métrica principal; Parte 2 do viral vs história nova (seguidores/1 000 nas 48 h); rock vs cinema em seguidores/1 000.

## 25-12 noite (2.ª vaga) — autópsia dos flops, porteiro e taxa realista de ≥5k (Oráculo)
- **Base (desde 15-12, ≥48 h, n=44):** ≥5k = 20 (**45%**), ≥10k = 13 (30%), <500 = 10 (23%). Semana 19–23-12: ~42% ≥5k.
- **Autópsia dos 10 flops (<500)** [CONFIRMADO como padrão descritivo, n=10 vs 20]: **8 em 10 sabiam-se ANTES de publicar** — ≤1 pessoa famosa na caption (7/10; virais: 1,95 pessoas em média vs 0,8), originais (farol 147, Koepcke 191), géneros/fontes fracas (7/7, Barkley/Club Shay Shay, Stephanie Mills, del Toro/Armchair) e **fora do pico** (5/10 fora das 17–22 UTC vs 1/20 nos virais). Os 2 flops com 2 lendas abriam em setup: Stamos/Sinatra ("My father was my hero…", 100 s) e M. Douglas ("I remember sneaking into a studio…"). **Só DEPOIS:** retenção aos 3 s 0,52 nos flops vs 0,72 nos virais; aos 10 s 0,27 vs 0,52 (data/retencao_posts_2026-12-25.json). Provisórios (<48 h): Carvey × Keith 441 (2 lendas, 23h UTC, véspera de Natal; r10 0,43), Culkin 266 e Elton 419 (Natal, poucas horas) [PENDENTE].
- **Primeiros 10 s** (tools/pipeline/prod/caps/*.tsv): premissa dita pelo anfitrião ("Is it true…", "There's a story…", "You turned down…") → resíduo +0,45 (n=16) vs +0,05 (n=28); nome famoso dito → +0,27 vs +0,15 [HIPÓTESE: o padrão foi definido olhando para estes dados; num teste temporal não melhorou as duas probabilidades ao mesmo tempo]. Fica como razão de "melhorar", não como peso.
- **Porteiro** (`tools/growth/porteiro.py`, teste `test_porteiro.py`): P(≥5k), P(<500) e publicar/melhorar/rejeitar. Validação SÓ temporal (n=44): AUC ≥5k 0,75 (IC95 ~0,58–0,88), AUC <500 0,79; Brier 0,232 vs 0,248 de base (≥5k) e 0,123 vs 0,176 (<500). Regra "rejeitar se P(<500) ≥0,4": travou 7 de 10 flops e **0 virais**. A regra simples "≥2 pessoas" travava 8 flops mas também 4 virais; "≥2 lendas + premissa/nome nos 10 s" travava 9 virais → **o porteiro bate a regra simples no filtro de flops**; para escolher virais nenhum dos dois é bom (precisão ~60–70%). Limiares escolhidos nestes 44 vídeos (otimista).
- **Taxa realista:** hoje 45% ≥5k. Com o porteiro (sem os rejeitados): 20/34 = **59% ≥5k (IC95 42–74%) e 9% <500**. "Só virais" não é possível: com as mesmas características, o erro do modelo é σ ≈ 0,6 em log10 (×4 para cima ou para baixo), por isso até o melhor clip tem ~20–30% de ficar <5k. Meta honesta para meados de janeiro: **55–60% ≥5k e ≤10% <500**. Como subir: (1) rejeitar o que o porteiro rejeita; (2) caption com TODOS os nomes + #nomeapelido (o modelo e o algoritmo leem-nos); (3) abrir com a premissa/nome nos 10 s; (4) tudo nas 17–22 UTC; (5) o que mais sobe a taxa é **escolher de um conjunto maior**: 2–3 candidatos validados por vaga e publicar os de maior P(≥5k).
- **Cuidado com a lista de nomes:** acrescentar nomes muda o modelo. A 25-12, "George Michael" fazia "Michael Caine" contar como 2 pessoas e "Tommy Cooper" apanhava "Jilly Cooper" → o R² temporal caiu de 0,44 para 0,36 até corrigir. Depois de mexer em L2, correr `score.py train` e confirmar que o R² temporal não cai.

## 26-12 — teto (≥50k) e os 3 números da semana (Oráculo)
- **P(≥50k) não é estimável honestamente:** só 5 casos ≥50k na validação temporal (n=106 desde 10-12; 7 em todo o histórico ≥48 h). O porteiro dá um **índice de teto** (cauda da previsão acima de 50k) só para ORDENAR: os 20 primeiros do índice (19% dos vídeos) tinham 3 dos 5 ≥50k (60%; ao acaso seria ~1). A soma do índice previa 2,7 casos e houve 5 → mal calibrado, não é probabilidade. `python3 tools/growth/porteiro.py teto`.
- **O que os ≥50k têm que os 5–12k não têm** [HIPÓTESE, n=6 ≥50k com caption completa vs 15 de 5–12k; marcas definidas a olhar para estes casos, ainda sem validação]: (1) **papel trocado/recusado entre lendas** 50% vs 0% (Crowe/LOTR, Hoskins/Capone, Robin Williams/Birdcage); (2) **rodagem/set** 50% vs 7%; (3) **choque/perigo físico com um ícone** 50% vs 20% (Bane × Batman, camião × Clint, segurança de Graceland); (4) **custo concreto em dinheiro** 33% vs 0% ($100 M, cheque de $200 000); (5) partilhas/1 000 views **2,3 vs 0,6** (só se sabe depois). **Não distinguem:** nº de pessoas (1,83 vs 1,80), lendas (1,83 vs 1,73), talk show UK (17% vs 20%), hora (83% vs 100% no pico), duração (77 vs 68 s). As histórias de rock dão 5–12k com regularidade (27% dos 5–12k) mas nenhum ≥50k tem marca de música: o rock dá seguidores/1 000, não teto. → Os nomes são o **chão** (evitam o flop); o **teto** vem do TIPO de história.
- **Ordem por teto (26-12, só aviso):** 1 Ron Howard × John Wayne (30-12 21:00) · 2 Kurt Russell × Bronson (29-12 20:00) · 3 Harrison Ford × Ellen (30-12 19:00) · 4 Pollak × Nicholson (29-12 23:00) · 5 Rod Stewart (26-12 17:00) … Molde ≥50k (≥2 marcas): Damon/Avatar (29-12 17:00), McKellen/Dumbledore (28-12 21:30), Winkler/Grease (28-12 23:00). Últimos: Redknapp, Anka, Garrett × Sinatra, Daniels × Carrey, Daniels/Dumb and Dumber. Limites: os agendados de 26–28-12 só têm o início da caption (captions completas não versionadas); a característica "rodagem/set" (×7,6) pesa muito no índice e vem de uma palavra ("movie/film/set") na caption.
- **3 números do relatório semanal** (a partir de agora; `python3 tools/growth/porteiro.py kpis [FIM]`): seguidores/semana · nº de clips ≥50k · % ≥5k às 48 h (limites seguros: leitura antes das 48 h ≥5k = sim; leitura depois das 48 h <5k = não; o resto [PENDENTE], nunca 0). Semana 18–24-12: **+696 seguidores · 3 clips ≥50k (Crowe, Daniels × Clint, Springsteen) · 41% ≥5k às 48 h (13/32; 4 [PENDENTE])**. Para a % às 48 h ser fiável é preciso uma leitura de cada clip entre as 40 e as 56 h (a leitura horária/diária já chega, se não falhar).

