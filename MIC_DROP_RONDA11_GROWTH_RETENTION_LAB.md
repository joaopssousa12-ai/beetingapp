# MIC DROP — Ronda 11: Growth Intelligence & Retention Lab

Data: 02-12-2026 · Fonte dos dados: TikTok Social MCP (oficial, só leitura) · Etiquetas: [CONFIRMADO] [HIPÓTESE] [TESTE] [PENDENTE]

## 1. Estado da conta (02-12, dados até 01-12)

- **16 seguidores** (ontem 10), 58 vídeos, 995 gostos no total.
- Visualizações diárias:
  - 21 e 22-11: 3 777 e 3 747;
  - 27–30-11: entre 638 e 1 343;
  - 01-12: ainda sem dados (a fonte só os dá com 24–48 h de atraso).
- Desde 24-11 (37 vídeos), quase todos ficam entre 150 e 340 views. **O Phil Collins é a exceção: 1 594 views.**

## 2. Auditoria dos dados da Ronda 10

| Métrica | Estado |
|---|---|
| Views, gostos, comentários, partilhas, favoritos, tempo médio, % até ao fim, retenção por segundo (3/5/10 s), origem do tráfego, novos seguidores por vídeo | Fiáveis [CONFIRMADO] |
| Visitas ao perfil por vídeo | **Inconsistente**: sempre 0, mesmo em vídeos que deram seguidores. Ignorado |
| `daily_new_followers` da conta | **Inconsistente**: sempre 0. Uso a diferença diária de `followers_count` |
| Reach, países e tipos de público nas primeiras ~24 h | **Atrasado**, não zero (Phil Collins: reach 0 com 1 594 views) |
| Demografia dos seguidores | Indisponível abaixo de 100 seguidores |
| Pesquisas em tendência | Vazias para esta conta; só funcionam as palavras recomendadas (sem volume) |

Histórico preservado: os snapshots de 01-12 e 02-12 coexistem e nada foi sobrescrito.

**Nota sobre a explicação que dei na Ronda 10.** Apresentei como certo que o TikTok mostra cada vídeo a um primeiro grupo de ~150–250 pessoas e que não o alargava por causa da retenção. Os dados não provam isso. O que se observa é a faixa de views; a causa não é conhecida.

## 3. Vídeo do Phil Collins (Modern Wisdom, "the worst phone call")

Publicado a 01-12 às 20:52, 187 s. Números ao fim de **14 h**:

| | Phil Collins | Mediana das 37 desde 24-11 |
|---|---|---|
| Views | **1 594** (100% Para Ti) | ~200 |
| Retenção aos 3 s | **79%** | ~50% |
| Retenção aos 10 s | **55%** | ~25% |
| % do vídeo visto | 37% (69,6 s em média) | ~20% |
| Até ao fim | **28%** | ~5% |
| Partilhas | **8** (5,0 por 1 000) | 0 na maioria |
| Favoritos | 5 | 0–2 |
| Novos seguidores | **5** (3,1 por 1 000) | 0 |

A tua observação manual (~1 000 views, 3 seguidores) já subiu para 1 594 views e 5 seguidores. A curva de retenção estabiliza depois dos 30 s: 38% aos 30 s, 32% aos 60 s e 21% aos 180 s. Quem passa os primeiros 30 s fica até ao fim.

**O que se pode concluir:**
- [CONFIRMADO] É o melhor vídeo da conta em retenção inicial, partilhas e seguidores.
- [CONFIRMADO] Um vídeo de 3 min pode reter bem; a duração por si só não o impediu.
- [HIPÓTESE] Os ingredientes que se observam são:
  - nome mundialmente conhecido;
  - mistério na legenda e no início ("a tour, a phone call…");
  - história com desfecho.
- **Não está provado que sejam a causa.** É um único caso.

## 4. Retenção e conversão

| Tipo (desde 24-11) | n | Ret. 3 s | Ret. 10 s | % visto | Seguidores |
|---|---|---|---|---|---|
| História | 15 | 0,46 | 0,24 | 22,5 | **6** (todos de vídeos >120 s) |
| Stand-up | 8 | 0,54 | 0,29 | 27,1 | 0 |
| Talk show | 5 | 0,52 | 0,24 | 17,0 | 0 |
| Podcast de comédia | 4 | 0,58 | 0,35 | 23,0 | 0 |

| Duração | n | Ret. 3 s | % visto | Seguidores |
|---|---|---|---|---|
| 15–30 s | 4 | 0,42 | 31 | 0 |
| 31–45 s | 3 | 0,55 | 31 | 0 |
| 46–60 s | 6 | 0,54 | 25 | 0 |
| 61–90 s | 9 | 0,44 | 22 | 0 |
| 91–120 s | 7 | 0,53 | 14 | 0 |
| >120 s | 8 | 0,53 | 19 | **6** |

**Aprendizagens:**
- [CONFIRMADO] Os vídeos curtos têm maior % visto. Os vídeos >120 s foram os únicos a trazer seguidores, mas isso deve-se quase todo ao Phil Collins.
- [CONFIRMADO] Os vídeos de 100–130 s que começam devagar perdem mais de 75% do público aos 10 s. É aqui que a retenção mais se perde.
- [CONFIRMADO] Os conteúdos musicais e de campanhas (até 24-11) tiveram a pior retenção: 34% aos 3 s.
- [PENDENTE] As amostras são pequenas (n ≤ 15 por grupo). **Não declaro vencedores.**

## 5. Histórias vs comédia convencional

- [CONFIRMADO] **Em mediana, as histórias não retêm melhor do que o stand-up** (46% contra 54% aos 3 s).
- [CONFIRMADO] O **único vídeo que realmente cresceu e converteu é uma história.**
- **Conclusão honesta:** "as histórias convertem mais" ainda é uma HIPÓTESE. O que distingue o Phil Collins é o nome famoso e o mistério, e não apenas ser uma história. Daí a experiência T1.

## 6. Novas fontes UK/US

Encontrei 25 fontes novas, com 70 episódios concretos e links. A lista completa está em `research_notes/Mic Drop growth intelligence/fontes_ronda11.md` e `.csv`. Verifiquei 16 canais na API do YouTube e acrescentei-os à descoberta automática (`sources_p24.json`, agora com 61 canais).

**Mais promissoras para o padrão "nome famoso + história":**
- **Would I Lie To You? (UK):** celebridades a contar histórias inacreditáveis, algumas verdadeiras. Por exemplo, Bob Mortimer a fazer a própria dentisteria.
- **Fly on the Wall (Dana Carvey e David Spade, US):** anedotas de SNL com nomes famosos.
- **The Howard Stern Show (US, 2,65 M):** clips já titulados por história. Por exemplo, Bob Odenkirk sobre Chris Farley.
- **The Rosebud (UK) e Dinner's On Me (US):** canais pequenos com convidados grandes, pouco usados por outras páginas.
- **The Jonathan Ross Show (UK):** alternativa ao Graham Norton.
- **Outras:** Great Company (Jamie Laing), Steve-O's Wild Ride Clips, Hotboxin' with Mike Tyson, Live at the Apollo, Have A Word, The Rest Is Entertainment, Peter Crouch Podcast, Club Random, Good Hang, Rich Eisen.

## 7. Oportunidades para os próximos dias

1. WILTY: Bob Mortimer e a própria dentisteria (história verdadeira, nome britânico conhecido).
2. Fly on the Wall: Jim Belushi sobre Chris Farley.
3. Howard Stern: Bob Odenkirk e a última vez que viu Chris Farley.
4. Dinner's On Me: o irmão de Dane Cook que lhe roubou milhões.
5. Rosebud: Frank Gardner, espiões e sobreviver à Al-Qaeda.
6. Jonathan Ross: John Malkovich e a história de stand-up da Aisling Bea.

Também continuamos a produzir stand-up, crowd work e podcasts de comédia normalmente.

## 8. Experiências prioritárias (máximo 2)

- **[TESTE T1] Nome famoso + mistério:**
  - 5 histórias de 1,5–3 min, de fontes diferentes (por exemplo as 5 primeiras acima);
  - legenda e primeiro segundo com mistério sem revelar.
  - Comparar com a mediana das histórias: retenção aos 3 s de 46%, ~0 seguidores por 1 000.
  - **Sucesso:** pelo menos 3 de 5 acima de 60% aos 3 s e com pelo menos 1 seguidor.
- **[TESTE T2] Abertura direta:** 5 clips de comédia a começar na frase mais intrigante, sem setup, comparados com os 5 anteriores do mesmo tipo em retenção aos 3 e 10 s.

## 9. Relatório automático semanal

- **Agora [CONFIRMADO]:** `growth.py report` gera o relatório com:
  - evolução das views;
  - melhores vídeos;
  - retenção aos 3 s e % visto;
  - seguidores por vídeo;
  - comparação por tipo e duração;
  - oportunidades de pesquisa;
  - concorrentes.
- Exemplo: `reports/growth/semana_2026-12-02.md`.
- **Automático [PROPOSTA, precisa da tua aprovação]:** posso criar uma tarefa agendada semanal (por exemplo, domingo à noite) que abre uma sessão nova com o conector TikTok. A sessão:
  1. lê os dados;
  2. atualiza a base;
  3. gera o relatório com interpretação e 2–3 recomendações;
  4. envia-mo.

  Não a criei porque as tuas regras pedem aprovação para tarefas recorrentes.
- **Alternativa sem agendamento:** escreves "relatório semanal" numa sessão e eu corro tudo, em ~5 min.

## 10. Próximos passos e o que preciso de ti

1. **Produção:** começar o T1 com as 5 histórias acima, mais clips normais de P1 e P2.
2. **Pesquisas no Creator Search Insights (manual, ~5 min):** regista para cada termo a popularidade, a tendência, a lacuna de conteúdo e a região.
   - "celebrity encounter story"
   - "phil collins"
   - "would i lie to you"
   - "bob mortimer"
   - "chris farley story"
   - "funny podcast moments uk"
   - "best stand up comedy uk"
   - "crowd work"
3. **Responde sim ou não** à tarefa semanal agendada.

A aprendizagem acumulada está toda em `tools/growth/LEARNINGS.md`, um ficheiro único atualizado a cada ronda.
