# Estudo de virais, 25-12-2026 (Radar, sessão da noite)

**Método:** 6 pesquisas de tema com o vidIQ `instagram_tiktok_outlier_search` (30 créditos), com IG + TikTok, publicações de 25-11 a 25-12, ordenadas pela relação com a mediana da conta, com filtro de público UK/US 45+. Mais 1 pesquisa por `creatorHandles` (10 contas, 5 cr) e 3 `tiktok_profile_videos` (15 cr). **Total: 50 créditos** (saldo 154 → 104). Também 15 pesquisas na YouTube API (originais) e 4 WebSearch (algoritmo).
**Limites:** só se veem os que rebentaram (viés de sobrevivência). "×" = views ÷ mediana da própria conta. Muitos outliers são do Instagram e podem não se transferir para o TikTok. Tudo [HIPÓTESE].

## 10 padrões (com n e contas) e o que testar
| # | Padrão | Evidência (n exemplos / contas) | O que testar nos nossos clips |
|---|---|---|---|
| 1 | **Onda de tributo:** quando morre uma lenda, as histórias contadas POR ela rebentam durante 1–3 semanas | Caine (morreu 01-12): 8 posts / 8 contas (realpaulkahn 7 M, c4news 2,7 M, ninecomau 1,5 M, bbcbreakfast 658 k, elainatiktok7 373 k 1154×, aint_it_funneh 261 k 243×, vadym 231 k 935×, sahilbloom 186 k). Eastwood (22-12): 7 / 7 (fetchinglyhandsome 1,5 M 360×, mostlysheenius 1 M, petekoch 763 k 248×, kjersti_flaa 441 k, elaina 258 k 703×, heyloa 65 k). Patrick Stewart (out.): elaina 487 k 1190× | TRIBUTE com uma história engraçada da lenda (não uma montagem triste), com outra lenda, publicado em ≤72 h, e o texto "Clint Eastwood" / "Michael Caine" na 1.ª linha (T-BUSCA). A onda Caine ainda rende 3 semanas depois (shorts YT do Caine × O'Toole 8–10 M) |
| 2 | **Título no ecrã "[Nome] [verbo] [gancho]" + emoji** | contextclubmedia 5/5 de 4,4–6,8 M ("Jamie Foxx Was Blown Away by Christoph Waltz 😳"); greatcelebs 5/5 de 3–7,6 M; noglobalcontext 5/5 de 0,67–1,1 M = 15 posts / 3 contas | A 1.ª linha da caption e o hook a seguir esta estrutura, com os 2 nomes (já é a regra 6). Variante a testar: o verbo "Reveals / Was Blown Away / Realized" vs reticências |
| 3 | **Desastre de rodagem com um objeto concreto** | Paxton/sopa do Titanic 2,8 M (214×), Bale "Fat Man or Batman" 287 k (656×), Renner/Villeneuve 638 k, Julie Bowen 66 k (165×), Billy Boyd/LOTR 4,4 M, Rock+Reynolds/guião 7,6 M = 6 / 6 contas | ON SET: o remate tem de ser um objeto ou uma frase física (sopa, fato, cena). Combina com o nosso Crowe/LOTR 116 k |
| 4 | **Histórias de balneário do futebol inglês 70–00, contadas por ex-jogadores em podcasts** | Gazza × Robson 755 k (310×), Campbell × Rooney 14 anos 633 k (107×), Crouch 856 k, Man Utd 99 festa de Natal 424 k, Gazza × Gallagher 400 k, Parlour 120 k, Saunders × Atkinson 143 k, Dyer × Bowyer 150 k, Clough/Sunday league 93 k (79×), Zola 193 k = 10 / 9 contas | Contradiz o "desporto sem suporte" (o nosso n=3). Testar 2 clips SPORT TALES de lenda × lenda (treinador × jogador: Clough, Ferguson, Atkinson, Gazza) com nomes muito conhecidos no UK 45+. Público destas contas: homens 25–55 |
| 5 | **Origem ou encontro no rock** (como X conheceu Y, porque recusaram Z) | Van Halen × Hagar/mecânico 339 k (561×), Jethro Tull/Woodstock 187 k, McCartney/"Jesus" à porta 618 k, Patti Smith/namorados 464 k (73×), Daltrey × Krays 147 k (62×), soprano do Bach Choir × Jagger 504 k (109×) = 6 / 6 | ROCK & ROLL TALES: abrir pela coincidência ("um carro avariado deu ao Van Halen o vocalista") |
| 6 | **Pessoa comum mais velha × lenda** | Bach Choir × Jagger 504 k, Peter Koch × Eastwood 763 k, maquilhadora × Eastwood 65 k (62×), Scott Grimes 871 k = 4 / 4 | 1 clip de exploração/semana: o figurante/duplo/maquilhador que trabalhou com a lenda (só com fonte real; nada de IA) |
| 7 | **Corte com a reação do apresentador/ouvinte** | Damon/GN, Paxton/Larry King, Caine/Conan, Debbie Allen × Aretha (36×), Kudrow, Dave Matthews (54×) = 6 / 6 | Dentro do C3: não cortar os planos do apresentador a rir nos momentos-chave (dá ritmo sem mudar o formato) |
| 8 | **B-roll do filme de que se fala, intercalado** | Brolin/No Country 230 k, Renner 638 k, Crowe "Massimo" 670 k (111×), Van Halen 339 k, Parlour 120 k = 5 / 5 | NÃO mudar o formato sem aprovação. Fica registado como hipótese para o utilizador decidir |
| 9 | **A duração não trava** | TikTok outliers: 26–275 s, mediana ~80 s; futebol 65–275 s; tributos 47–160 s | Confirma o Crítico (sem desconto até 95 s). Cortar a palha, não o remate |
| 10 | **Contas pequenas fazem 100–1000× a mediana; a distribuição é por tema** | 1,5–30 k seguidores com 0,2–7 M (elaina, vadym, scarfside, noglobalcontext 2,9 k seg.). Scarfside é bimodal: 3 fixados 176–659 k vs 4,6–5,6 k nos outros | Fixar no perfil os 3 maiores (Crowe/LOTR, Hardy/Bane, ...). Na caption, terminar com pergunta + promessa de série ("a new legend story every night") |

Extra (não copiar): tributos com voz/cara de IA (falso Morgan Freeman sobre o Eastwood 537 k; "jantar no céu" IA 538 k) rendem, mas são proibidos para nós (sem caras de IA, risco de desinformação).

## 5 contas a crescer depressa e o que fazem diferente
| Conta | Tamanho | Resultados | Diferença |
|---|---|---|---|
| IG @contextclubmedia | 35,7 k seg. | 5 posts de 4,4–6,8 M entre 21 e 24-12 (230–478×) | Várias publicações por dia; título fixo no topo "Nome + verbo + 😳"; ecrã dividido apresentador/convidado; legendas dinâmicas; atores atuais + clássicos (Depp, Damon, Foxx, LOTR) |
| IG @greatcelebs | 14,2 k seg. | 3–7,6 M (58–286×) em dez. | Legendas cinéticas de alto contraste com efeitos sonoros; títulos "X Tells/Reveals Y"; anedota de um só nome também funciona (Ford/brócolo 995 k) |
| IG @noglobalcontext | 2,9 k seg. (nova) | 0,67–1,1 M (37–61×) entre 21 e 24-12 | Mistura talk shows US/UK e TV alemã (ARD); B-roll do filme; um tema por dia em rajada |
| TikTok @scarfsidefootball | 2,4 k seg. | 659 k, 574 k, 176 k fixados; resto 4,6–143 k | Série com promessa diária ("a new football story every day"); caption = citação entre aspas + reviravolta + pergunta ("Right call or poor?"); 65–275 s; fixa os virais |
| IG @thetalesofrichardhoffman | 18,5 k seg. | 4 M e 2,8 M (215–305×) | Título com trocadilho ("TITANIC: SILENCE OF THE CLAMS"); arquivo de Larry King; caption com pergunta de debate ("Who do you think spiked...?") |
Nota: @elainatiktok7 (28 k) só acerta nos tributos (373–580 k, 700–1700×); o resto (perfumes, EastEnders) faz 200–3 k. Isto confirma que o pico vem do tema, não da conta.

## Algoritmo (dez-2026)
Ver `tools/growth/conhecimento_tiktok.md`, entrada de 25-12 (noite): não há mudança oficial em dezembro; nos EUA o modelo está a ser retreinado (USDS JV); "qualified retention"; teste do "Search card" no FYP; conteúdo não original fica fora do FYF.

## 15 pistas novas
Estão em `tools/growth/backlog_historias.json` (faixa "radar 25-12 noite") e no quadro.

---

# Estudo de virais (TikTok), 10-12-2026

**Método:** 4 pesquisas de outliers do vidIQ (20 créditos, aprovados pelo utilizador a 10-12), TikTok, últimos ~30 dias. Um outlier é um clip com muito mais views do que a mediana da própria conta (indicado como "×mediana").
**Limites:** só se veem os que funcionaram (viés de sobrevivência); não vimos os clips falhados das mesmas contas. Tudo o que está aqui é **[HIPÓTESE]** até ser testado nos nossos clips (REGRAS §3.8).

## Resumo
1. **Bastidores de lendas contados por quem lá esteve** dominam o nosso nicho: Michael Caine, Brad Pitt, Johnny Carson, Benny Hill, Only Fools. É o mesmo padrão dos nossos vencedores (Connery, Clooney, Phil Collins).
2. **Nostalgia da TV britânica** rebenta em contas pequenas (170× a 450× a mediana).
3. **Ondas reativas:** a morte de uma lenda (Michael Caine) gera várias publicações virais em poucos dias.
4. **Histórias reais na 1.ª pessoa com uma frase-choque como título** chegam a 1M+.
5. **Primeiro frame com título grande centrado** e legendas dinâmicas aparecem em quase todos.

## Outliers por pesquisa
| Pesquisa | Conta / clip | Views | ×mediana |
|---|---|---|---|
| Bastidores de Hollywood | @farina.films, histórias de Michael Caine | 665k | 29× |
| | @the_trotters.2, bastidores de Only Fools and Horses | 272k | — |
| | Brad Pitt, história de figurante | 489k | 112× |
| | @clubshayshayclips, George Wallace sobre Johnny Carson | 273k | 268× |
| | @gq, Dustin Hoffman | 98k | — |
| | Homenagens a Michael Caine (@militaryhumortok, @sliceoflife505) | 72k / 82k | — |
| Histórias reais | @thismorning, sobrevivente de ataque de tubarão | 394k | — |
| | @thetelegraph, "I killed the man who abused my sons" | 1M | 135× |
| | @dueduema, história de um veredicto | 1,5M | 126× |
| | @dhooood11, descoberta de adoção | 169k | 24× |
| | @tiktokauto11, história de podcast britânico | 364k | 466× |
| | Fuga da Coreia do Norte | 100k | — |
| | Soft White Underbelly | 1,5M | — |
| TV clássica | @247.karen, Jane Leeves sobre Benny Hill | 158k | 170× |
| | @celebritytrenches, vingança de David Walliams | 611k | 450× |
| | @bobbydavro, Freddie Starr | 270k | — |
| | @aquamiss73, Michael Caine e Billy Connolly | 111k | — |
| | GMB, Leigh Francis | 615k | — |
| | @caughtmyeye1, Walliams / Alan Carr | 101k | — |
| Música | @cinsiree, Patti Smith | 456k | 72× |
| | Audição de Eddie Van Halen (narração TTS: não é o nosso formato) | 234k | 43× |
| | @newlyparents, Stacey Solomon | 622k | — |
| | @tompetty | 54k | — |

## Padrões (≥3 clips de ≥2 contas), todos [HIPÓTESE]
| # | Padrão | Evidência | O que aprender / teste |
|---|---|---|---|
| V1 | Anedota de bastidores de uma lenda, contada por quem lá esteve, com um pormenor concreto e absurdo | ≥8 clips, ≥6 contas | Já é a nossa A8. Prioridade na linha "padrão vencedor" (70%) da descoberta |
| V2 | Nostalgia da TV britânica dos anos 70–90 (Benny Hill, Freddie Starr, Only Fools, Parkinson) | 5 clips, 5 contas | Mais fontes de TV britânica clássica; casa com o nosso público (68% Reino Unido, 82% 45+) |
| V3 | Onda reativa quando morre uma lenda | 3 clips, 3 contas (Caine) | Michael Caine agora: anedotas dele contadas por outros ou por ele. Rapidez importa mais do que perfeição |
| V4 | História real na 1.ª pessoa, título = a frase mais chocante dita | 4 clips, 4 contas | Teste de hook: frase-choque da própria pessoa vs descrição do acontecimento (só um teste de cada vez) |
| V5 | Primeiro frame com título grande centrado + legendas dinâmicas | maioria dos clips vistos | Já fazemos hook no topo; **não mudar** a identidade sem aprovação |

## Comparação com os nossos clips
- **Igual:** V1 (Connery 49,7k, Clooney 27k, Phil Collins 23,7k) e V5 (hook no topo).
- **Diferente:** quase não usamos TV britânica clássica além de Parkinson; nunca fomos reativos a uma notícia.
- **Nunca testado:** V3 (reativo) e V4 (título com frase-choque).

## Oportunidades
- **Agora:** Michael Caine (V3), TV britânica clássica (V2), bastidores de rock e pop dos anos 70–80 (V1).
- **Dezembro:** histórias de Natal de lendas (talk shows de Natal britânicos).
- **Exploração (30%):** histórias de justiça na 1.ª pessoa (sem glorificar crime), descobertas de adoção e ADN.

## Riscos
- Direitos: todos os clips continuam **POR VERIFICAR**; estar num canal oficial não é autorização.
- Crime: focar nas consequências, nunca glorificar (N0).
- Formatos com narração TTS ficam fora (sem narração nem voz de IA).
