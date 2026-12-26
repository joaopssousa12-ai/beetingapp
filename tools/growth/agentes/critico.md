# Diário — critico
Ler as últimas 10 entradas no início. No fim de cada execução, acrescentar no topo: data, o que fiz, o que encontrei (com números), o que funcionou/falhou, o que passo a fazer diferente.

## 2026-12-25 (noite) — Seleção R44 ANTES da edição (29-12 e 30-12)
- Fiz: 24 histórias lidas no .words.json (14 R44 + 4 Pioneiro + Gretzky, Daniels × Carrey A/B, Freeman + alternativas da mesma fonte), 4 frames de cada, 2.ª transcrição large-v3-turbo nas finalistas, e as colagens dos segmentos ouvidas pelo whisper em 8 dos 9 escolhidos (o Garrett ficou a meio). Porteiro com a caption EN final. Tudo em data/selecao_r44.json.
- Resultado: 8 com nota ≥8, 1 provisório (7,5), 6 reservas, 9 vetos.
- 29-12 (5): 17:00 Damon/Avatar 40 s (8) · 18:30 Whoopi × Brando 49 s (8) · 20:00 Kurt Russell × Bronson 59 s (8,5) · 21:30 Brolin × Denzel 60 s (8,5) · 23:00 Pollak × Nicholson/Reiner 70 s (8).
- 30-12 (4): 17:00 Garrett × Sinatra 64 s (7,5, provisório) · 19:00 Harrison Ford 59 s (8) · 21:00 Ron Howard × John Wayne 75 s (8) · 23:00 Daniels × Carrey 55 s (8). Falta 1 clip ≥8.
- Encontrado: (1) o Pollak/Huston proposto como novo já saiu (R19_03, 3 827 views); (2) o Lundgren/Michael Jackson assenta num erro (Motown 25 é de 1983, o Thriller de 1982); (3) em 7 dos 9 o intervalo do Caçador abria sem nome nem premissa: mudou-se a abertura (ex.: Whoopi dizia "Brando" só aos 29 s, agora no 1.º segundo).
- Falhou: não há rock nem programas UK/IE nas duas noites. As notas são minhas, sem calibração a 48 h.
- A fazer diferente: antes de dar nota, procurar o ID do YouTube no clips.json (repetições) e confirmar o facto em que o remate assenta. Calibrar estas notas contra o porteiro quando houver 48 h (01-01).

## 2026-12-25 — Ronda 43 (6 clips C3/L23 para 28-12; T-SERIE, T12b)
- Fiz: folhas 1 frame/2 s, tiras dos 1.ºs 3 s, 1.º frame (capa), limites de cada segmento contra o .tsv, e whisper large-v3-turbo nos limites duvidosos e nas legendas suspeitas (só leitura das fontes).
- Notas (global · ALCANCE/RETENÇÃO · faixa 48 h · veto):
  01 Winkler/Grease (Stern) 32,3 s: 7,5 · 9/7 · >3 k · SIM cond.: "character" final cortado (76,54 vs seg. 76,3; o Stern volta a falar a 76,72) → fim 76,65. Remate fraco (o "Perrier" vem aos 8 s).
  02 McKellen/Dumbledore (HARDtalk) 63,9 s: 5,5 como está, 8 corrigido · 9/5 · >3 k · SIM cond.: a fonte NÃO termina em "I think sometimes…": continua "it is me." (63,5–65,0; fonte tem 67,1 s) → fim 65,4. Também: 1.ºs 8 s no Sackur com lower third "ephensackur", Dumbledore só aos 26 s, 5 s de silêncio/plateia (19,6–24,5) → cortar; proposta segs [5,5–19,6]+[24,5–65,4] ≈ 55 s. Legenda "Me Interesting." junta duas vozes. Capa com logótipo BBC NEWS.
  03 Freeman/Hobbit (Ross) 71,2 s: 6,5 · 7/6 · 500–3 k · não. 1 lenda só; muitos planos gerais; palha 22–35 s (Sherlock "not gonna move… other gig"); fim seco ("yeah." 138,56 vs 138,55) → acabar no Ross "and of course you delivered magnificently" (~140,8).
  04 McConaughey/$14,5 M (Norton) 73,2 s: 8 · 8/8 · >3 k · SIM cond.: "Hollywood." cortado no seg. 2 (58,32 vs 58,2) → 58,45; fim seco "Mike." (129,2 = 129,2) → 129,5. Legenda "Same words as Dave Mendel offered" = "the $8 million offer" (corrigido no .tsv, confirmar de ouvido). Capa com "THE G" (logótipo) no canto.
  05 Redknapp/heckler (Ross) 79,4 s: 7 · 7/7 · 500–3 k · SIM cond.: legendas erradas aos 40–45 s ("I went oh it I said… it's on better than than that Chapman I won't come in") → corrigidas no .tsv (redknapp e redknapp_x). Seg. 2 repete "he came on, played up front" → começar a 116,6. Fonte mole, capa aceitável.
  06 Sutherland × Clint (Conan, 2000, 4:3) 60,5 s: 8 · 9/8 · >3 k · não. Clint aos 3 s, remate "projectile vomited bananas for about 40 feet". Seg. 1 corta "thing." (165,94 vs 165,85) → 166,0; fim 0,09 s → opcional esticar até ao "jumbo bowl of chili" do Conan (~245,9).
- Captions propostas (todas terminam em "Which legend should we do next? 👇 Mic dropped. 🎤"):
  01 THE ROLE THEY TURNED DOWN: Henry Winkler was offered the lead in Grease… he said no, John Travolta bought a plane, and the Fonz stayed home drinking Perrier. 🕶️ #henrywinkler #grease #johntravolta #thefonz #happydays #howardstern #fyp
  02 THE ROLE THEY TURNED DOWN: Ian McKellen was asked to be Dumbledore after Richard Harris died… but Harris had called him "passionless", so he said no. When he sees Michael Gambon on the posters, he thinks: "Sometimes it is me." 🧙 #ianmckellen #dumbledore #harrypotter #gandalf #richardharris #michaelgambon #hardtalk #fyp (sem re-render: tirar a última frase)
  03 THE ROLE THEY TURNED DOWN: Martin Freeman had to say no to The Hobbit because of Sherlock… then Peter Jackson rearranged the whole shoot and waited five months for him. 💍 #martinfreeman #thehobbit #sherlock #peterjackson #bilbo #jonathanross #fyp
  04 THE ROLE THEY TURNED DOWN: Matthew McConaughey quit rom-coms and went almost two years without work… then Hollywood offered him $8M, $10M, $12M and $14.5M for one more. He still said no, and Mud, True Detective, Dallas Buyers Club and Magic Mike followed. 💸 #matthewmcconaughey #mcconaissance #grahamnorton #truedetective #dallasbuyersclub #fyp
  05 Harry Redknapp was heckled for a whole half by a West Ham fan moaning about Lee Chapman… so he gave him boots and put him up front. He scored. ⚽ #harryredknapp #westham #leechapman #football #jonathanross #fyp
  06 Remembering Clint Eastwood (1930–2026): Clint told Donald Sutherland not to bother rehearsing the roller coaster on Space Cowboys… four bananas later, Sutherland projectile vomited 40 feet. Two legends, both gone now. 🎢 #clinteastwood #donaldsutherland #spacecowboys #ripclinteastwood #conanobrien #fyp
- Ordem 28-12: 17:00 McConaughey · 18:30 Redknapp · 20:00 Sutherland (tributo) · 21:30 McKellen · 23:00 Winkler. Fica de fora: Freeman (reserva; entra se o McKellen não for re-renderizado).
- Encontrado: 4/6 com a última palavra (ou a de um corte) comida; 0/6 com ≥0,3 s de folga em todos os fins de segmento. A premissa "a fonte termina aí" (McKellen) estava errada: o .tsv acabava antes da fonte. 2 legendas com erro de sentido (Redknapp, McConaughey).
- A fazer diferente: quando um .tsv acaba antes do fim da fonte, transcrever o resto (o remate pode estar lá). Calibrar R38–R43 na segunda 28-12.

## 2026-12-24 — Ronda 42 (5 clips L23 para 27-12; T12b e T-SERIE)
- Fiz: folhas 1 frame/2 s, 1.º frame (capa) dos 5, limites de cada segmento contra o .tsv (fim da palavra vs fim do seg.), deteção de bip (banda 1 kHz) no "b*tch" do Plummer, captions vs REGRAS §T-CTA/assinatura/série.
- Notas (global · ALCANCE/RETENÇÃO · faixa 48 h · veto):
  01 Plummer/Gandalf (Conan) 53,7 s: 8,5 · 9/7 · >3 k · não. Gandalf aos 0,2 s + hook3; remate "I hate the son of a b*tch" (bip ok) + "spoken like a true actor". Palha: pergunta repetida do Conan (0–5,4 s) e "it's a big, it's a big" (17,4–20 s).
  02 Selleck/Indiana Jones (Rachael Ray) 48,7 s: 6,5 · 8/5 · 500–3 k · não. 1.os 3 s sem nome nem acontecimento ("there's one everybody seems to know got away"), Wikipedia até aos 9,3 s; "Indiana Jones" nunca é dito; logótipo RACHAEL em todo o clip; ecos da Rachael (41,8–43,2 s).
  03 Murray × Eastwood (Stern) 53,5 s: 7,5 · 8/7 · 500–3 k · SIM condicional: o remate "but I am." é cortado (palavra até 70,26, seg. até 70,1, mais fade 0,12 s). "it" do seg. 1 também (45,18 vs 45,15). Capa "MY BIGGEST REGRET" exagera ("one of the few regrets") e não tem o Clint.
  04 Anka × Sinatra (Stern) 58 s: 8 · 8/8 · >3 k · não. Melhor arco da ronda (1 da manhã, "the end is near", "I started crying"). Seg. 1 corta "him up" (65,52 vs 65,5); fim seco (99,98 vs 100,0). Caption "for free" é falsa/arriscada (o Anka ficou com os direitos de edição).
  05 Gervais × Bowie (Norton) 66,6 s: 7 (6 como está) · 8/5 · 500–3 k · SIM condicional: "appearance." final cortado (127,82 vs 127,6). Bowie só é nomeado aos 15,3 s (abre em "the first time I met him", BBC, Greg Dyke). "Bowie's last ever live performance" é afirmação do Gervais, não facto seguro.
- Ordem proposta 27-12: 17:00 Selleck · 18:30 Gervais · 20:00 Plummer · 21:30 Anka · 23:00 Murray (série alterna com não-série).
- Encontrado: 3/5 com a última ou penúltima palavra cortada no fim do segmento (o mesmo defeito da R38). As captions misturam o fim: série pede CTA + "Mic dropped." e só 0/5 têm os dois.
- A fazer diferente: verificar sempre a afirmação factual da caption (o "for free" e o "last ever" passavam sem verificação). Calibrar estas 5 notas + faixas na segunda 28-12 (n R38–R42).

## 2026-12-22 — Ronda 39 (5 clips C3; revisão feita pelo agente de produção, sem subagente Crítico disponível)
- Fiz: tiras dos 1.ºs 3 s (2 fps), folhas 1 frame/5 s, QC whisper (qc.py) por clip, limites dos segmentos contra o fim das palavras e RMS (corrigidos: "I" do Martin, "The"/"And"/"Stones" do Robinson, "But" no fim do Martin, fim do seg. 1 do Russell).
- Notas (ALCANCE / RETENÇÃO · faixa 48 h · veto):
  01 Steve Martin × Elvis (Stern) 81 s: 9 / 8 · >3 k · não. Foto do Martin jovem + "I knew Elvis was coming" aos 0 s; remate "Elvis is holding 18 bullets". → reservado para 25-12 22:00.
  02 Kurt Russell × Elvis (Norton) ~60 s: 8 / 7 · >3 k · não. Corrigido: abria em "It was the World's Fair" (Elvis só aos 5 s) → passa a abrir no Norton "one of your very first acting roles… with the real Elvis". Remate "this guy must really be famous".
  03 Dana Carvey × Keith Richards (Conan) 54 s: 7 / 7 · 500–3 k · não. Keith aos 0,5 s; o remate "You're the horse" depende da mímica (funciona no vídeo). Retiradas legendas não ouvidas.
  04 Chris Robinson × Dylan × Stones (Stern) ~83 s: 8 / 7 · >3 k · não. Corrigido: abria em "Montpellier"; passa a abrir em "Black Crowes, Bob Dylan and the Rolling Stones". 2 palavrões com bip e legenda mascarada.
  05 Russell Crowe recusou LOTR (Stern) 74 s: 7 / 7 · 500–3 k · não. Abre na pergunta "Was it Lord of the Rings you turned down?" (0 s); remate "add s*** up for me".
- Encontrado: o design3.py (C3) põe as legendas com o desvio só do 1.º segmento → em clips com vários segmentos as legendas ficam dessincronizadas (Martin: ~9 s de atraso no fim) e os palavrões não são mascarados. Contornado com um mapeamento para o tempo do clip (testes_design_v4/c3fix.py), sem mudar o design3.

## 2026-12-21 — Ronda 38 (5 clips), 1.ª ronda com as regras novas
- Fiz: contact sheets 1 frame/2 s, tiras dos 1.ºs 3 s (2 fps), capas e grelha, .tsv mapeados para o tempo do clip, limites de cada segmento contra o fim das palavras, QC whisper (work/qc.json). Fontes: Stern mediana 862 (n=2), Late Late 10 277; Colbert, Kimmel, Norton BBC e QI sem mediana.
- Notas (ALCANCE / RETENÇÃO · faixa 48 h · veto):
  01 Scorsese/De Niro "You talkin' to me?" 46 s: 8 / 8 · >3 k · não. Nome no ecrã e "Taxi Driver" aos 3,7 s; remate "wasn't in the script… came from him".
  02 Culkin/Pesci 71 s: 9 / 5 · >3 k (Natal) · SIM, condicional: o seg. 1 corta "nine" (fim 170,65, palavra até 170,72; o whisper ouve "not") e o seg. 2 corta "old?" (177,2 vs 177,32), nos 1.ºs 4 s. Pergunta repetida (Culkin "nine" + Kimmel "nine years old"). Mordida só aos 35 s. Fim seco (0,01 s).
  03 Dolly/Elvis/Whitney 77 s: 8 / 7 · 500–3 k · não. "Elvis Presley" aos 0,0 s; "NOVEMBER 15, 2023" gravado nos 1.ºs 3 s (o mesmo defeito do Joel R37); 39–51 s repete o Colonel Tom; fim seco 0,03 s.
  04 Elton/Rod blimp 69 s: 8 / 7 · >3 k · não. "Rod Stewart" aos 0,1 s; dois remates ("you bastard" + faixa abaixo em 30 s). "me" cortado aos 7,4 s (54,85 vs 54,98); fim seco (o whisper ouve "memory").
  05 Moody/QI (T-EXP) 82 s: 4 / 7 · 500–3 k · não. O gancho é o próprio anúncio ("small problem… all four engines") aos 2–7 s; "Jakarta" cortado aos 34 s (86,1 vs 86,22); 6,8 s de aplausos depois do "Absolutely".
- Captions: 01 o "so" inventa causalidade (a improvisação foi durante as takes extra, não por causa dos produtores); 03 sem reviravolta: falta o Whitney; 02, 04 e 05 OK.
- Capas: 5/5 pessoa certa, meio corpo, nítidas. 01 sem o De Niro no título (2 nomes ≈ ×3, opcional).
- Ordem proposta: Scorsese > Elton > Culkin (depois do corte; antes de 25-12) > Dolly > Moody.
- A fazer diferente: verificar SEMPRE os cortes de palavra nos limites dos segmentos (script de limites), não só a folga final: 3/5 clips tinham palavras cortadas e o QC só sinalizou como diferenças de transcrição. Calibrar estas 10 notas + 5 faixas a 28-12.

## 2026-12-21 — Calibração semanal (CAL, segunda)
- Fiz: corri ledger.py (12 publicações, 5 ligadas); li ledger.csv, publicacoes.csv e hourly/2026-12-20T23Z.json (só leitura).
- Resultado: a coluna nota_critico está VAZIA em todas as linhas. A única nota minha com vídeo publicado é Ferrell/Elf (R37_04, nota 7) = 4 750 views em ~6 h, 6% até ao fim, 20,7 s médios; 48 h ainda não chegaram. Os outros 4 da R37 (Springsteen 8, Ringo 8, Joel 7, May 6,5) não estão publicados. Spearman nota×views 48 h: n=1 → indefinido. Não há calibração formal possível esta semana.
- Verificação dos meus critérios (não das notas), 19 vídeos de 18–20-12 lidos a 20-12 23 Z, Spearman com as views: duração +0,54; tempo médio visto +0,70; % até ao fim +0,42 (n=19, views <48 h, McCoist excluído com 18 views).
- Acertei: (1) Ferrell era a história forte da R37 ("potencial 8,5"); foi o melhor do dia (4,75 k vs 75–882 dos outros de 20-12). (2) O gancho dos 3 s é o critério que mais pesa: o noir do farol (27 s) ficou nos 2,4 s médios e 75 views, apesar de curto. (3) Retenção é o motor dos grandes: Kiefer 41 s médios/25%, Dreyfuss 39 s/29%, contra 13–25 s nos restantes.
- Errei: (1) Penalizei a duração: Ferrell 89 s ficou com 7 e pedi corte para 59 s, mas os 3 maiores da semana têm 89–94 s (Kiefer 11,2 k, Dreyfuss 10,7 k, Ferrell 4,75 k) e duração×views dá +0,54. Curto não salva um clip fraco (noir 27 s, Crowe 45 s = 169). (2) Uma só nota mistura alcance e retenção: Ferrell teve alcance (nome + Natal + James Caan) com 6% de conclusão; a minha nota não previa nenhuma das duas. (3) Não garanti que as notas chegavam ao publicacoes.csv: sem elas não há calibração.
- Regras que mudo na próxima semana:
  1. Duas notas por clip, 0–10: ALCANCE (nome(s) que um britânico 55+ reconhece, lenda × lenda, tema da época) e RETENÇÃO (gancho 3 s, tensão contínua, remate, folga final). Mais uma previsão de views às 48 h em faixa (<500 · 500–3 k · >3 k), para calibrar com n≥10 na segunda 28-12.
  2. A duração deixa de descontar até 95 s. Só desconto acima de 95 s ou quando há palha mensurável (pausas/risos >1,5 s, repetições). Só peço corte se ele tira palha e mantém o remate, nunca só para chegar aos 60 s.
  3. Gancho: RETENÇÃO máx. 4 se nos primeiros 3 s não houver um nome reconhecível OU o acontecimento a começar (pergunta do anfitrião, plano geral, data gravada, cena abstrata). Nos originais, máx. 4 se o 1.º plano não tiver uma pessoa/ação concreta.

## 2026-12-20 — Ronda 37 (5 clips)
- Fiz: contact sheets 1 frame/2 s, primeiro frame vs capa, grelha, .tsv/.ass, LUFS (todos −18,0 ±0,1), folga áudio nos fins de segmento.
- Notas: 01 Springsteen/Graceland 8 (117 s, longo) · 02 Ringo sai dos Beatles 8 (58 s, remate "I thought it was you three") · 03 Joel Murray×Chase 7 (61,5 s; data gravada nos 1.ºs 3 s; remate fraco: soco sem desfecho) · 04 Ferrell/Elf/James Caan 7 (89 s; potencial 8,5 a ~59 s) · 05 May/Freddie 6,5 (34 s, T-CR curto sem par). Vetos: 0.
- Legendas: 01 "3 A .M.", "STEPHEN"→STEVEN, "UP TO DRIVE"→UP THE DRIVE; 03 "ARE YOU PLAYING" (provável "WERE"), a confirmar no áudio. Palavrões com asterisco OK (F*CK, SH*T).
- Capas: pessoa certa, meio corpo, nítidas, sem dominante amarela. 03 "MURRAY VS CHEVY CHASE" mistura apelido/nome completo (preferir "BILL MURRAY VS CHEVY CHASE"). Chip 04 diz "× JAMES CORDEN" (apresentador) em vez do programa.
- Captions propostas (não vieram na entrega):
  01 Bruce Springsteen jumped the wall at Graceland at 3am to meet Elvis… but the King wasn't home. Would you have climbed it?
  02 Ringo Starr quit The Beatles because he felt left out… then John and Paul told him the exact same thing.
  03 Billy Joel was backstage at SNL when Bill Murray and Chevy Chase came to blows… seconds before going live.
  04 Will Ferrell thought Elf would end his career… then James Caan told him the truth at the premiere.
  05 Freddie Mercury watched Brian May's band and said they were doing it all wrong… then he joined them.
- A fazer diferente: verificar sempre a folga entre o fim da última palavra (.tsv) e o fim do segmento (clips.json): <0,1 s = fim seco. Calibrar estas notas na segunda 21-12 contra views 48 h.

