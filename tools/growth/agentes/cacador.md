# Diário — cacador
Ler as últimas 10 entradas no início. No fim de cada execução, acrescentar no topo: data, o que fiz, o que encontrei (com números), o que funcionou/falhou, o que passo a fazer diferente.

## 2026-12-26 — R45a faixa REINO UNIDO/IRLANDA (mapa + 5 candidatos)
- Fiz: inventário de 66 fontes UK/IE (54 nunca usadas) em data/mapa_fontes_uk.csv; listagem dos vídeos de ~48 canais oficiais pela API (0 pesquisas, ~2 300 unidades gerais); ~30 importações vidIQ grátis (0 créditos), ffprobe, triagem base.en e palavra a palavra com o turbo.
- Validados 5 (3 de fontes novas), todos 1080p 16:9, em data/cacador_r45a_2026-12-25.json: S. Graham × DiCaprio, carrinho de golfe e $150 M (J. Ross); S. Graham × Pacino, taça atirada em The Irishman (J. Ross); Whoopi × Swayze, "ou ela ou não faço o Ghost" (Loose Women); Billy Crystal × Diana na estreia (Lorraine); Petula Clark × Karen Carpenter × Elvis (Loose Women, reserva até 2-01).
- Reservas transcritas, media apagada (reimportar é grátis; intervalos aproximados em s): Chris Martin × Bowie "not one of your best" (Absolute fvMbkg1ZoFc 34-105, 720p) · Nile Rodgers barrado no Studio 54 → Le Freak (Greatest Hits Radio t10zr_zF5FI 173-254, muitos bips) · Billy Connolly × Parkinson, a piada proibida pelo agente (Virgin sI2isvv4mxQ 0-124) · Jimmy Carr entra no camarim do Springsteen (podcast Rob Brydon LexKrHEIXt0 72-209, Zoom) · Bradley Cooper × Eastwood (BAFTA q6Ed5uPYzvw 94-164 e 178-250) · Winslet × Newman, 1.ª ostra (Off Menu LOoqoTw2V9Q 21-89) · Roger Moore × Lana Turner (Late Late H_332vwxECM 28-118, 720p) · Gatiss × Cruise (Off Menu wrVUhSsmrJA 444-503) · Marc Almond × Madonna (This Morning 7M_rpT4e9lQ 307-394) · Billy Idol × Stones, Rebel Yell (Absolute NRkFWCEE3rs 15-121, moldura roxa).
- Rejeitados: Grohl × McCartney (só imagens ilustrativas), Strachan × Ferguson (desporto, sotaque), Foreman, Osman/Spielberg, Zimmer/Crowe, Stereophonics, Ronnie Wood/Hendrix, ABC/Bowie, Watson/Connery, Humperdinck/Elvis (sem remate), Donny Osmond/Kelly (fraco), Parkinson/Sellers e Axelrod/Sinatra (SD), Walliams × R. Moore (boa história, mas o contador e o Russell Brand citado são risco de imagem).
- Funcionou: ver a lista inteira de um canal (1 unidade por 50 vídeos) em vez de pesquisar (100 unidades); os títulos dos programas da manhã da ITV já dizem a história. Falhou: Rockonteurs/Rosebud (quase só episódios longos); 4 agentes a transcrever ao mesmo tempo deixou a máquina 5× mais lenta.
- Erro meu: tinha o limite local de pesquisas em 90 em vez de 80; corrigido sem ter feito nenhuma pesquisa.
- Diferente: triagem com base.en a 1 thread, ver 3 frames antes de transcrever, e verificar o cartão final da ITV antes de fechar o último segmento.

## 2026-12-26 — R45b faixa ESTADOS UNIDOS (Caçador B)
- Fiz: mapa de 70 fontes US/Canadá (51 nunca usadas) em data/mapa_fontes_us.csv; 5 candidatos validados em data/cacador_r45b_2026-12-25.json e no backlog. 0 créditos, 0 pesquisas da YouTube API (li as listas de uploads dos canais oficiais: 1 unidade por 50 vídeos, ~4 800 unidades a 25-12).
- Validados, por ordem: Costner × Hackman em No Way Out (SAG-AFTRA Foundation qTpvhG9bTWU, 79 s, 1080p); Dreyfuss × Shaw/Spielberg, o barco do Tubarão a afundar (Rachael Ray -VIobpnU1DI, 82 s, 720p); Redford × Newman, o Porsche esmagado (SAG-AFTRA 4M2npjQBRtc, 75 s, 1080p); Jeff Daniels × Carrey, o estúdio não o queria (Off Camera dIPu12KHIDo, 60 s, 720p a preto e branco); Cumming × Kubrick/Cruise (Strombo I_KA0gB13KU, 32 s, 720p). 4 em 5 de fontes nunca usadas.
- RESERVAS transcritas (media e words em engine/src/r45b_<id>, não estão no backlog; direitos por verificar): Billy Crystal × Princesa Diana (The View sIU8qdKdi94, 138,6-209,9, ~46 s) e Crystal × De Niro (mesmo vídeo, 0-4 + 59,2-132,8, ~57 s); Steve-O × Tyson (Strombo foHcZOdwsX8, 45,1-100,8, 56 s, 1080p); Bardem recusou Minority Report ao Spielberg (Off Camera hksqwJGowhM, 0-103, ~51 s); Will Ferrell × Dustin Hoffman (Off Camera bKvHx7z2ZPs, 34,5-42,8 + 105,9-141, 44 s); Aykroyd × Belushi, última chamada (AXS eXer9ctEQrU, 293-345, 57 s, tema sensível); Prince × Letterman (60 Minutes tLeoABd5FCo, 14-95,8, 61 s, narrador [PENDENTE]); McCartney, único elogio do Lennon (60 Minutes Hho-TIY1L2w, 0,9-69,5); Michael Bay × Bruce Willis na NASA (Variety 6RGuE2pwkqA, 56,9-88,7, 32 s); Eckhart × Nicholson (Strombo 7aVCSrzKeBw, 128-164, 33 s); Bill Murray × Hackman/Wes Anderson (Drew Barrymore V25SImhziKc, ~56 s); Lovitz/Miller × Jagger no SNL (Larry King Now BPP7gUrMSLY, 6,7-38,6); Pam Grier × Pryor (fjwvS8NO0Tw, ~80 s); Bill Hader × McCartney (oHU8xEfQqvw, ~48 s).
- Rejeitados: Fly on the Wall (5 clips: imagem fixa com texto gravado); Regresso ao Futuro/M. J. Fox (só verticais com legendas); Foxx × Waltz no Stern (sem remate); Rickles × Sinatra (já feito); Caine × Krays (fraco).
- Funcionou: canais que já cortam 1-4 min por história (Off Camera, SAG-AFTRA Foundation, Larry King Now, Strombo "Best Story Ever"). Falhou: 3 transcrições em paralelo entopem o CPU.
- Diferente: ler a lista de uploads e filtrar o título localmente antes de gastar pesquisas; triagem com base.en e turbo só nos finalistas.

## 2026-12-26 — R45c música e rock 60–90 (Caçador C)
- Fiz: mapa de 81 fontes (data/mapa_fontes_musica.csv: 63 nunca usadas; 65 canais confirmados na API, 16 por verificar) e 33 vídeos transcritos; 5 finalistas em data/cacador_r45c_2026-12-25.json e no backlog, +10 reservas sem segmentos finais.
- Finalistas: 30-12 Brian Johnson × Chuck Berry (Stern, 41 s) e McCormack × Ozzy/Sharon (Strombo, 51 s, 720p); 08-01 Alice Cooper × Elvis (Strombo, 52 s), Frampton × Bowie (Stern, 50 s), Joan Rivers × Elvis (Stern, 29 s, reserva).
- Funcionou: a série "BEST STORY EVER" do Strombo (CBC) = histórias de 60–100 s já fechadas, sem anfitrião por cima; fonte nova. Juntar os segmentos em áudio e voltar a transcrever antes de entregar apanha maus cortes.
- Falhou: Springfield × Elvis, Tyler/Zeppelin, Page sessões e Zeppelin × Elvis no Letterman não têm remate. 2 pesquisas YouTube no mesmo comando: a 2.ª deu 0.
- Diferente: ver o frame do início exato (o Stern mostra a data nos primeiros segundos) e nunca abrir em 0,0 nessa fonte.

## 2026-12-25 (noite) — R44 backlog 29-12 → 03-01 (pedidos do público + fontes novas)
- Fiz: 15 pesquisas YouTube API (Daniels/SNL, Damon/Avatar, Will Smith/Matrix, Neeson/Bond, Kurt Russell/Han Solo, Bensinger "turned down", Actors Studio, Daltrey/Moon, SmartLess/Nicholson, Jerry Lee/Graceland, Streep/Clint, Hot Ones/Brando, Bensinger lendas, Kelly Clarkson lendas, Seth Meyers rock). 21 importações vidIQ grátis (0 créditos, sem trim), ffprobe, transcrição local words.py.
- Validados 14 (13 + 1 reserva) em tools/growth/data/cacador_r44_2026-12-25.json e no backlog: Kurt Russell × Bronson (Kimmel), Nealon × Jeff Daniels máscara SNL (YMH, pedido do público), Pollak × Nicholson/Huston "you want to know surreal?" (Rich Eisen), Whoopi × Brando ao piano (Kelly Clarkson), Damon × Krasinski "conversation in space" (Happy Sad Confused, pedido 3×), Ron Howard × John Wayne "big shot, huh?", Brad Garrett × Sinatra "stick it to Frank", Lundgren × Michael Jackson/Grace Jones, Brolin × Denzel, Winkler × Jagger, Winkler × Hanks, Namath × Carson, Shaq × Starbucks; reserva Brolin recusou Avatar/Jurassic World.
- Fontes novas: YMH, Kelly Clarkson, Happy Sad Confused (3) + Bensinger (2.º uso; 7 candidatos — não pôr mais de 1 por noite).
- Rejeitados: Nealon × Daniels no canal do Nealon e Nicholson/Padrinho (BBC Archive) são VERTICAIS; Will Smith "Why I turned down The Matrix" é animação + texto; Damon na Extra (com o Bale) sem história; Daltrey × Moon/bateria (Stern) e Sheen × Cruise (Bensinger) JÁ FEITOS (r36, r34) — vi tarde; Jim Brown sem história; Neeson/Bond, Travolta/Gump, Connery/LOTR-Matrix, Kurt Russell/Han Solo: só canais de factos/shorts.
- Funcionou: canal Graham Bensinger = clips curtos (4–13 min) sempre 1080p com lendas a contar histórias de lendas; "<lenda> story" no Kelly Clarkson/Conan. Falhou: a série THE ROLE THEY TURNED DOWN está a esgotar-se em fontes oficiais (só Damon forte).
- Diferente: grep de pessoa+tema em clips.json ANTES de importar (perdi 2 importações e 15 min de transcrição); transcrever no máximo 2 ficheiros em paralelo (CPU).

## 2026-12-25 — R43 TRIBUTO CLINT EASTWOOD + pistas do Radar (backlog 29-12)
- Fiz: 14 pesquisas YouTube API (Schwarzenegger/Freeman/Hackman/Costner/MacLaine/Tommy Lee Jones × Clint, Arnold no Conan ×2, Gretzky × Howe, Daniels × Carrey, Richard Harris, Freeman/Letterman). 4 importações vidIQ grátis (0 créditos), ffprobe, transcrição local (words.py).
- Validados: Donald Sutherland × Clint, montanha-russa e banana em Space Cowboys, "projectile vomited bananas for 40 feet" (Late Night Conan fT2Ybkre-cY, 02:21-03:39, ~62 s com 1 corte; 1440x1080 4:3); Gretzky × Gordie Howe "Kid, don't ever take the puck from me again" (CONAN pqJVEOGYVhA, 01:05-01:55, ~50 s, 1080p); Daniels × Carrey (CONAN kxMC7g_sKjw, 1080p): A = Carrey entra de surpresa (~70 s), B = telefonema do Dustin Hoffman (04:29-05:21, ~51 s).
- Rejeitados: Hilary Swank × Clint (WWHL J4OtXI85Epw) sem história; Schwarzenegger × Clint só existe em shorts/reações de fãs (o original Team Coco não apareceu); Costner × Clint só via Scott Eastwood (já usado r34); Damon × Clint já feito (r32); Hanks "cavalos" (Kimmel) provavelmente = r22; MacLaine/Hackman/Tommy Lee Jones/Freeman: só canais de factos e IA.
- Funcionou: o canal oficial "Conan O'Brien" (Late Night antigo) tem clips de lendas que não aparecem no Team Coco. Falhou: 0/3 fontes novas (todas Conan) — a procura do tributo puxa para fontes provadas; na faixa Clint a pesquisa está inundada de vídeos de IA/"breaks his silence" pós-morte.
- Diferente: para tributos, pesquisar "<lenda> Late Night with Conan/Letterman <filme com o Clint>" (pelo filme, não pelo nome do Clint) para fugir ao lixo pós-morte.

## 2026-12-24 — R42 faixa TALK SHOWS UK (série THE ROLE THEY TURNED DOWN)
- Fiz: 12 pesquisas YouTube API (Viggo/LOTR, Connery/Gandalf, Selleck/Indiana Jones, Will Smith/Matrix, GN/J. Ross/Late Late/Parkinson "turned down", Travolta/Gump, Gibson/Gladiator, Connery entrevista, McIntyre). 8 importações vidIQ grátis (0 créditos), todas 1920x1080; transcrição local (words.py).
- Validados (HD, 16:9, sem legendas gravadas, intervalo confirmado na transcrição): Plummer recusou o Gandalf e "odeia" o McKellen (Conan RWmrjayz9Ec, 00:02-00:50); Selleck "não recusei o Indiana Jones" (Rachael Ray HYItJopLKJI, 00:06-01:08, fonte nova); Freeman teve de recusar o Hobbit e o Jackson esperou 5 meses (J. Ross 0Z4BLt1Vf4w, 01:14-02:15). Reserva: McConaughey recusou 14,5 M (GN TlQ9rPpFfN8, cortes ~67 s).
- O McKellen/Dumbledore (BBC 1hNkGkqGBR4) já tinha sido validado por outro Caçador nesta ronda (backlog): não dupliquei.
- Rejeitados: Modine/Regresso ao Futuro (J. Ross aTvgCaZ7e08) tem legendas gravadas; Corbett/Kubrick (GN wLMwHF3LMjc) caótico, sem história limpa; Jackman/Bond com a Dench (GN _fVek1uhqOs) sem remate. Connery/Gandalf, Will Smith/Matrix, Travolta/Gump, Gibson/Gladiator: só shorts/compilações de fãs, sem fonte oficial com a lenda a contar.
- Funcionou: "<programa> turned down the role" nos canais oficiais GN/J. Ross; "<lenda> turned down <papel>" acha talk shows US oficiais (Conan, Rachael Ray). Falhou: Late Late/Parkinson/McIntyre sem clips de papéis recusados.
- Diferente: outros agentes usam a mesma pasta r42/ do scratchpad (o meu s1.py foi sobrescrito a meio); passo a usar uma pasta própria por agente.

## 2026-12-24 — R42 faixa TALK SHOWS US (série THE ROLE THEY TURNED DOWN)
- Fiz: 14 pesquisas YouTube API (Winkler/Grease, Stallone/Beverly Hills Cop, Pacino/Han Solo, Murphy/Ghostbusters, Letterman/Conan/Kimmel/Colbert "turned down", Will Smith/Matrix, Travolta/Gump, McConaughey/Titanic, Walken/Han Solo, Stern e Fallon "turned down") + 2 leituras de detalhes; 6 importações vidIQ grátis (0 créditos), ffprobe, transcrição local (faster-whisper, via wav).
- Validados 1080p horizontais, sem legendas gravadas: Eddie Murphy × Ghostbusters/Roger Rabbit-Hoskins (Fallon CABVnXoe9gw 02:16-02:55), Jake Gyllenhaal × Peter Jackson/LOTR (Fallon nIVU6W3EDcU), Al Pacino × Coppola/Padrinho quase despedido (Letterman J_GAJKmn3kc 06:04-07:14). Reserva: Murphy × Brando a imitar 48 Hrs (mesmo vídeo 02:55-03:51, tem a palavra N).
- Duplicado: Murray×Eastwood e Winkler×Grease (Stern) também os importei, mas o Caçador de podcasts já os tinha validado antes → não os conto. Costner/Platoon (Stern uh6aHYUdcmI) é vertical → rejeitado.
- Funcionou: os segmentos "Confirms Rumors" do Fallon e os clips "turned down" do Stern têm vários papéis recusados num só vídeo. Falhou: pesquisas genéricas "<programa> turned down role" no Letterman/Conan/Kimmel/Colbert dão ruído (4 pesquisas quase perdidas); Will Smith/Travolta/Walken só canais de factos/shorts.
- Diferente: ler o backlog JUSTO antes de importar (outros Caçadores escrevem em paralelo); faster-whisper aqui precisa de wav (av.open falha com mp4).

## 2026-12-24 — R42 faixa PODCASTS / THE ROLE THEY TURNED DOWN
- Fiz: 8 pesquisas YouTube API (Stern turned down, Winkler/Grease, McKellen/Dumbledore, Club Random, SmartLess, Hot Ones, WTF Maron, Diary of a CEO) + 1 leitura de descrições; 4 importações vidIQ grátis (0 créditos), ffprobe, transcrição local.
- Validados (1080p horizontal, sem legendas gravadas): Henry Winkler × Travolta/Grease (Stern DSp1LNcumHI), Bill Murray × Clint Eastwood (Stern icsyXWwO0DI), Ian McKellen × Richard Harris/Dumbledore (BBC HARDtalk 1hNkGkqGBR4, fonte nova). Rejeitado: Tim Allen × Carson (Club Random) é vertical.
- Funcionou: "<programa> turned down role" no canal Stern dá uma lista inteira de papéis recusados em HD. Falhou: SmartLess, Hot Ones, WTF e DOAC não têm clips curtos de papéis recusados (só episódios longos/shorts/reuploads).
- Diferente: usar a lista Stern 'turned down' como reserva da série (ver quadro) e verificar sempre a orientação com ffprobe antes de transcrever (#Shorts na descrição = provável vertical).

## 2026-12-24 — R42 faixa MÚSICA E DESPORTO
- Fiz: 10 pesquisas YouTube API (Bruno×Ali, Botham×Richards, Fleetwood, Collins×Zeppelin, Rod×Ronnie Wood, Grohl×Bowie, Noel×McCartney, Lennox×Tyson, Seve/golfe, Sting) + oEmbed. 7 importações vidIQ grátis (0 créditos), transcrição local faster-whisper (decodificar com ffmpeg → numpy; o av.open do faster_whisper falha aqui).
- Entreguei 3 validados (1080p, horizontais, sem legendas gravadas): Gervais × Bowie (GN -mXhiZS4YeY, 00:57.5-02:08.1, ~71 s), Anka × Sinatra "My Way" (Stern FYuZd2dxGUo, ~65 s em 2 cortes), Redknapp e o adepto que joga pelo West Ham (J. Ross 6wwxfsZmQKc, ~78 s em 4 cortes). Ficheiro: data/cacador_r42_musica_2026-12-24.json.
- Falhou: as 2 fontes novas com melhores histórias não passam no formato — Noel × McCartney (BBC Radio 6 "The First Time…", é cartoon animado) e Billy Foster × Tiger Woods papel higiénico (DP World Tour, legendas gravadas). Ferry × Dalí tem remate fraco. Resultado: 0/3 fontes novas (abaixo dos 40%).
- Diferente na próxima: antes de importar, ver 1 frame do thumbnail (i.ytimg.com/vi/<id>/hqdefault.jpg, grátis) para apanhar animações e legendas gravadas; procurar a versão em vídeo do podcast DP World Tour (sem legendas).

## 2026-12-22 — R39 (feito pelo agente de produção: sem ferramenta para lançar os 4 Caçadores em paralelo)
- Fiz: 13 pesquisas YouTube API (Kurt Russell/Elvis, Plant/Elvis, Selleck/Indiana Jones ×2, Keith Richards ×3, Elvis no Late Late, Jagger no J. Ross, Oliver Stone, papéis recusados, Stern Stones). Sem créditos vidIQ.
- Para a produção (todos HD 1080p, canais oficiais): Steve Martin × Elvis (Stern qsvsT7nOKvQ), Kurt Russell × Elvis (Norton 2jY-sS6rFDc), Dana Carvey × Keith Richards e o cavalo (Conan yc8_nwAXvxo), Chris Robinson × Dylan × Stones (Stern, já no backlog), Russell Crowe recusou LOTR/Wolverine (Stern E2vEmVWslQE).
- Backlog +6 por fazer: Plant/Zeppelin × Elvis (Letterman HA1gytJDo_E, 13 min), Depp × Iggy Pop (Norton 2E6U281dpqc), Springsteen ensaiava o Jagger ao espelho (Norton nJcU5ibTixs, 60 s, confirmar horizontal), Palin × Zeppelin no Studio 54 (J. Ross sdL7U5jOyRc), Faithfull × Jagger/Richards (Letterman _XdJHS844-E), Burt Reynolds recusou Bond (TODAY C1axISP6_Bg). Estados R38 corrigidos no backlog.
- Falhou: Selleck/Indiana Jones só existe em canais de fãs; Oliver Stone não dá clips de talk show com história. Funcionou: "<lenda> met Elvis" no canal oficial Stern/Norton/Letterman dá histórias curtas com remate.

## 2026-12-21 — Reabastecer backlog (4 faixas, para 22–23-12)
- Fiz: 14 pesquisas YouTube API (Ross ×2, Theroux, Late Late ×2, Stern ×2, Rest Is Football, Craig Ferguson, WTF Maron, Bensinger, Stick to Football, Parkinson, Desert Island Discs) + 1 leitura de detalhes + oEmbed (16:9 confirmado em todos). Sem créditos vidIQ, sem downloads.
- Acrescentei 12 candidatos ao backlog (7 de fontes provadas = 58%, 5 novas): Streisand×Dylan (Stern, 52 s), Anka×Sinatra "My Way" (Stern), Leno×Henry Ford II (Bensinger, 88 s), Denzel×Mandela×Stallone (J. Ross), Larry King×Sinatra×Gleason (Stern), Redknapp e o adepto (J. Ross), Take That×MacGowan (Late Late), Vinnie Jones (Theroux), Leno×Welles/Taylor/Brando (Bensinger), Winkler×Lennon (Bensinger), Ken Dodd (Parkinson), Sir Alex chamada furiosa (Overlap).
- Reservas (não entregues): Paul Simon sobre o fim de Simon & Garfunkel (Stern, QUh64V1q5-0, 60 s); Merchant e o "fantasma" na casa do Sting (J. Ross, c0IUDHoNsdo); Kate Mulgrew×Patrick Stewart (Late Late, RdNRpVGG5C0, 71 s); Andy Cole sobre Keane/Ferguson (Late Late, oKKlr4OLt3s).
- Funcionou: canal oficial Stern tem clips curtos de lenda×lenda com remate; Bensinger tem clips curtos com 1 M+ views (Leno). Falhou: Rest Is Football, WTF Maron e Desert Island Discs só dão shorts verticais ou reuploads; Craig Ferguson quase só SD/fã; "Late Late Christmas" só dá Toy Show (crianças).
- Diferente na próxima: intervalos de clips >4 min continuam "desconhecido" — pedir ao Editor que procure a palavra-chave na transcrição (Mandela, Lennon, Brando).

## 2026-12-20 — Faixa TALK SHOWS US
- Fiz: 13 pesquisas YouTube API (Willie Nelson, Bill Murray, Nicholson, Walken, Kelly Clarkson, Drew Barrymore, Carson, Off Camera, Actors Studio, Seth Meyers/Stones, Letterman/Sinatra, Colbert/Brando).
- Encontrei 4 candidatos (backlog): Rickles×Sinatra (Letterman, 97 s, rank 603), Merchant×Jagger (Colbert, 603), Willie Nelson Casa Branca (Conan, 298), McCarthy×Liza×Sammy (Colbert, 298). Reserva: Walken×Ali (Colbert).
- Funcionou: pesquisas "<lenda> story <programa>" com 2 nomes; oEmbed confirma 16:9 de graça. Falhou: Kelly Clarkson/Drew/Actors Studio dão pouco (temas leves ou SD/compilações); canal Carson é SD.
- Diferente na próxima: guardar a saída num ficheiro (perdi parte com tail; a cache salvou a quota) e ir direto a "Letterman/Conan + 2 lendas".


## 2026-12-20 — faixa TALK SHOWS UK/IE
- Fiz: 12 pesquisas YouTube API + 2 leituras de descrições. Sem créditos vidIQ.
- Encontrei: 4 candidatos no backlog (total 56): Ferry×Dalí (J. Ross, 84 s), Springsteen sobre MacGowan (Late Late, 109 s), Bacall×Kidman (Parkinson, 15:41), pai do Robbie × Joe Dolan (Late Late, 83 s). Reservas no quadro: Cleese/Alan Carr, Berry Gordy, Wogan (WILTY).
- Funcionou: canal oficial do Late Late tem dezenas de clips HD de 1–2 min; Jonathan Ross Show tem clips curtos de lendas antigos (2015–16) ainda não usados; canal oficial Parkinson (HD).
- Falhou: pesquisas genéricas ("One Show", "Lorraine") só dão ruído; WILTY quase só compilações longas ou Bob Mortimer (não lenda).
- Diferente: pesquisar "<programa> + nome da lenda" em vez de termos genéricos; nos canais Parkinson evitar títulos com hashtags (shorts verticais).



## 2026-12-20 (faixa Música + Desporto)
- Fiz: 10 pesquisas YouTube API (Keith Moon/Who, Elton×Rod, Daltrey, Plant/Bonham, George Best/Parkinson, McEnroe, Ali, Gazza, Bowie, Ronnie Wood). Quota partilhada: 31/100 pesquisas usadas no dia.
- Encontrei 4 candidatos (backlog): Ronnie Wood × Hendrix (zfq4j2jm7vM, 95 s, alta), McAvennie × George Best bêbado (Under The Cosh, f2medcE5I7o, 111 s, alta), Elton × Rod (Graham Norton BBC, fDt1mU3XX-4, rank 6 351), Oliver Reed × Keith Moon TV pela janela (Aspel 1984, u6W5YwDfzjQ, qualidade a verificar).
- Reservas não entregues: Daltrey dá um murro no Keith Moon (Coda Collection, Hup6qBB_PrQ, 171 s); McEnroe conhece Bowie (Letterman, 7hlA_aD-Njs, 10 min, remate incerto); Gazza Bonfire Night (talkSPORT WEYnn6mmcek, mas McCoist×Gazza já saiu); Plant sobre hotéis destruídos (Letterman KtUpmDrpPxg).
- Funcionou: o cache do yt_api deixa repetir pesquisas sem gastar quota; filtrar HD + <1500 s poupa tempo.
- Falhou: Gazza e Keith Moon estão saturados de reuploads verticais/compilações; Rod×Elton quase só shorts.
- Próximo: confirmar intervalos com transcrição grátis antes de entregar; procurar mais podcasts UK de futebol novos (Under The Cosh parece rico em histórias de lendas).
## 2026-12-20 — faixa PODCASTS
- Fiz: 11 pesquisas YouTube API (quota 51/80 do dia partilhada) + 1 leitura de descrições. Sem créditos vidIQ.
- Encontrei: 4 candidatos no backlog (total 44). Melhor: Billy Joel × Chase/Murray (Stern, 87 s, 692 k YT). Canais oficiais de clips curtos funcionam bem: Howard Stern (dezenas de clips 1–3 min de lendas), Louis Theroux Podcast (clips 1–7 min), Table Manners, Graham Bensinger.
- Falhou: SmartLess e Off Menu quase sem clips curtos de histórias no YouTube (só episódios longos ou shorts verticais); Rest Is Entertainment só episódios de 30–40 min (360p).
- Próxima vez: pesquisar dentro dos canais oficiais (Stern, Theroux, Table Manners) com o nome da lenda + "story", em vez de pesquisas genéricas; filtrar 60–200 s.

