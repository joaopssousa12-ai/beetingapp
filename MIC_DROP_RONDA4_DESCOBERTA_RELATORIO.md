# MIC DROP: Ronda 4 de descoberta (Hot Ones, Reino Unido, comentários e alinhamento)

**Data:** 30/11/2026.

**Não feito:**
- produção ou exportação;
- alterações a vídeos produzidos;
- integração no pipeline;
- publicação ou agendamento;
- automatismos;
- compras ou créditos pagos;
- emails.

**Legenda:**
- ✅ executado e observado
- ❓ hipótese
- 📝 preparado, não implementado

**Direitos:** todos em **DIREITOS POR VERIFICAR**. São quatro estados separados:
- descoberta;
- vídeo oficial (metadados);
- ficheiro;
- direitos.

O **único ficheiro de vídeo obtido** nesta ronda é o Hot Ones KAT/Jordyn, importado pelo vidIQ (0 créditos), para análise interna.

**Chave:** usei só o secret dos Network secrets. **0 ocorrências da chave** em código, registos ou relatórios.

---

## Resumo

1. **Hot Ones:** o método anterior era o **import gratuito do vidIQ + Whisper local**, não a transcrição paga.
   - Na ronda passada disse que não havia transcrição sem custo. **Estava errado**: não usei o mesmo método.
   - ✅ Reproduzido no Hot Ones Versus KAT/Jordyn: 720p, 0 créditos.
   - ⛔ **Dois imports foram recusados pelo sistema de permissões desta sessão** (Mikey Day e Kim/Sarah). Não foi o vidIQ que os recusou. **Precisam da tua autorização** (ver A.4).
2. **A maior descoberta da ronda:** o **Graham Norton Show tem um podcast oficial com áudio RSS** (ITV Studios, 248 episódios, incluindo episódios completos e compilações).
   - Com ele, o Pilar 3 britânico pode ser trabalhado como os podcasts, **sem importar vídeo**.
   - **Deu 11 dos 18 candidatos fortes ou aprováveis**, e todos têm vídeo oficial com o mesmo título no canal.
   - Também existe "Hot Ones: The Classic Interviews" (RSS oficial, 8 entrevistas de 2017–18).
3. **Ronda dos 30 episódios:**
   - ✅ **31 episódios longos** com vídeo oficial, encontrados pelos uploads dos canais: **0 pesquisas**.
   - Os pontos quentes foram escolhidos **pelo classificador, sem triagem manual**.
   - Resultado: 24 janelas e **8 candidatos fortes ou aprováveis (33 %)**. Na ronda anterior, com triagem manual, foram 56 %.
4. **Resultado total:** **8 STRONG, 10 APPROVABLE, 5 INVESTIGATE**.
5. **Classificador:** precisão 0,73, recall 0,95, recuperou os 9 casos anteriores.
   - Ao nível das janelas, **42 % apontavam para um momento audível**.
   - Os comentários **visuais** (cara, cabelo, zoom) são um terço das falhas e passam a ser marcados "precisa de vídeo".
6. **Alinhamento vídeo → áudio:**
   - A estimativa pela duração fica a **≤2 min do momento real em 13/13 casos** (mediana 26 s), por isso a janela de ±4 min chega sempre.
   - A nova confirmação **por palavras raras** reduz as **falsas confirmações de 7/11 para 2/11**, com a mesma precisão nos momentos verdadeiros.
7. **Snap "Tonya":** ✅ resolvido. A história começa aos **32:04 do áudio de "Rivals"** (676 âncoras).
8. **Quota:**
   - **2 pesquisas** (limite da ronda: 10).
   - **96 unidades**, acima das ~80 previstas: ~9 perderam-se num erro e +23 foram para chegar aos 30 episódios.
   - Total do dia PT: 75 pesquisas e 262 unidades, de 10 000.
   - vidIQ: **0 créditos** (saldo 0 antes e depois).

---

## A. Hot Ones e Graham Norton

### A.1 O método anterior (recuperado dos registos do projeto)

| | 26–27/11 (Druski) | Ronda passada (29/11) |
|---|---|---|
| Acesso ao vídeo | `vidiq_video_upload` com o URL do YouTube (**grátis**) → `vidiq_job_poll` → descarga do `videoUrl` | Só metadados (API) |
| Transcrição | `faster-whisper small` local, com tempos por palavra (`src_hotones_druski.words.json`) | Nenhuma ("vidIQ = 5 créditos", mas isso é a ferramenta de *transcrição* paga, não o import) |
| Seleção | Leitura da transcrição completa (~23 min) | Comentários com tempos |
| Resultado | **3 clips publicados ou enviados:** "last wing" (84 s, 26/11), "laptop" (46 s, ~6:00) e "Lorne / pipocas" (56 s, ~3:56). Também LA (P1 10:21–11:11, P2 11:11–12:38), Steve Harvey e Emma Stone | Veredicto INVESTIGATE por falta de transcrição |

**Conclusão:** **não havia limitação técnica real**. Não repeti o método que tinha funcionado.

**Limites conhecidos do import:**
- 299 MB por vídeo;
- a qualidade depende do tamanho (episódios longos chegam a 360–480p);
- guarda em cache por ID;
- não é autorização de uso ("only import videos the user owns or may reuse"). Por isso, direitos por verificar.

### A.2 Replicação (✅)

**Hot Ones Versus, Karl-Anthony Towns vs Jordyn Woods** (`JCh25GiIm50`):
- Import em ~3 min, 720p, 0 créditos.
- Whisper turbo e detetor de riso locais.

| Momento | Tempo (vídeo) | Duração | Veredicto | /27 |
|---|---|---|---|---|
| "Batalha de elogios": quem rir primeiro come uma asa. *"I love your butt" / "I love that you love my butt"*. Ela ri-se, come a asa e sofre (*"that's illegal"*, *"get off set, bro"*) | 5:31–6:50 | 79 s | **APPROVABLE** | 22 |
| *"When you explode everything all at once… it happens very fast… I'm not prepared ever"* (duplo sentido; 4 comentários) | 1:00–1:26 | 26 s | INVESTIGATE | 21 |

**Druski** (`to0TGO3L0wA`, ficheiro de 26/11, 360p):
- Reli a transcrição antiga nos pontos dos comentários: 8:34 ("acid reflex") e 15:36 ("new voice unlocked").
- **Não há nada novo melhor** do que os 3 já usados. O 15:36 é a entrada para o Steve Harvey, que já está cortado.

### A.3 Graham Norton e Hot Ones por RSS oficial (✅, novo)

**Fontes acrescentadas ao catálogo:**
- `The Graham Norton Show (podcast)`, ITV Studios, 248 episódios;
- `Hot Ones: The Classic Interviews`, 9 episódios.

**Análise:** transcrevi 4 episódios completos + 1 compilação, com detetor de riso.

O áudio do RSS tem **mais 4–5 min de anúncios** do que o vídeo. Os títulos são iguais aos dos vídeos oficiais:
- `cQgcrUbfz9M` Kevin Hart;
- `oSAbYDPZfR0` Taylor Swift;
- `MvMyPh_LxmE` Spooky;
- `XWzB7VTnzaA` Mic Drop.

O riso do estúdio é baixo na mistura, por isso usei um limiar de 0,2. Os candidatos estão na secção E.

**Spooky Stories:**
- É compilação oficial. ✅ Os segmentos originais identificam-se pelo convidado: Helena Bonham Carter, Ethan Hawke.
- **Só revi 2 dos ~10 segmentos**. As histórias de medo têm pouco riso e o detetor não as apanha (ver D).

**Hot Ones Classic, Ricky Gervais** (áudio alargado, 50 min):
- Sem público, o detetor de riso quase não serve.
- 1 aprovável encontrado lendo à volta dos picos.
- ❓ O vídeo correspondente (edição mais curta) ainda não foi localizado.

### A.4 Limitações concretas e alternativas

| Fonte | Estado | Falta |
|---|---|---|
| Hot Ones (episódios atuais) | Método replicável (1/3 imports aceites) | **Autorização para os imports do Mikey Day (`Cv9ftqQTN0Y`) e do Kim/Sarah (`-lgKoe0CMOM`)**, recusados pelo sistema de permissões. Não insisti. Se aprovares, basta repetir |
| Hot Ones (2017–18) | RSS oficial | Ligar ao vídeo do YouTube (1 pesquisa) |
| Graham Norton | **RSS oficial: análise completa sem import** | Confirmar o tempo exato no vídeo (anúncios). Na produção, o ficheiro de vídeo continua a precisar de uma via autorizada |

---

## B. Nova ronda de descoberta

| | N.º |
|---|---|
| Episódios com vídeo oficial e gémeo RSS (uploads, 0 pesquisas) | **31** (+4 episódios RSS completos +1 compilação +1 vídeo Hot Ones) |
| Comentários com tempos recolhidos | 181. O classificador marcou: momento 71, texto neutro 42, índice 24, dono do canal 19, discussão 13, neutro 9, queixa 2, promoção 1 |
| Episódios com ≥1 ponto quente (≥4,5) | 14 de 31 |
| Janelas de áudio transcritas (±4 min) | 24 (seleção automática) + 5 episódios completos |
| Momentos identificados | 10 pelos comentários, 2 por acaso nas janelas, 11 pelo riso ou leitura nos episódios completos |
| **STRONG / APPROVABLE / INVESTIGATE / REJECT** | **8 / 10 / 5 / 15** |

**Pilares (STRONG + APPROVABLE):**

| Pilar | Candidatos |
|---|---|
| P1 | 1 (Kill Tony) |
| P2 | 3 (Theo ×2, Bad Friends) |
| P3 | 9 (Graham Norton ×6, Theo/Brolin, Gervais, KAT/Jordyn) |
| P4 | 5 (cadeira vermelha ×3, Kate, Helena Bonham Carter) |

O P3, que estava vazio, passa a ser o mais forte. O P1 ficou fraco nesta ronda porque não houve fontes novas de stand-up.

**Geografia:**
- **Pelo programa:** GB 11, US 7.
- **Pelas pessoas:**
  - britânicos: Miriam Margolyes ×2, Kush Jumbo/Michael Sheen, Kate, Helena Bonham Carter, Gervais, Sebastian (Newcastle);
  - australiana: Naomi;
  - neozelandês: Aaron.

**AU, IE e CA continuam fracos neste método:**
- Hello Sport, The Imperfects e The Rest Is Football tiveram **0 comentários de momento**.
- Hamish & Andy e Spittin' Chiclets: **0 gémeos** nos últimos 50 uploads.
- Irlanda: handles não encontrados (Tommy, Hector & Laurita) e RSS parado (2 Johnnies).

**Duração (contando cada parte):**

| Faixa | Alvo | Esta ronda |
|---|---|---|
| 25–45 s | 50 % | 3 (15 %) |
| 46–75 s | 30 % | 9 (45 %) |
| 76–120 s | 15 % | 8 (40 %) |
| >120 s | 5 % | 0 |

Os candidatos são mais longos do que o alvo, sobretudo as histórias. ❓ Vários podem ser cortados abaixo de 45 s, por exemplo Miriam/Olivier (16:28–17:06) e o Hummer (18:21–19:12).

**Melhores fontes:**
1. **Graham Norton por RSS**: 11 candidatos em 5 episódios.
2. **Kill Tony**: o mais forte de P1.
3. **Theo Von**: 3 aprováveis em 2 episódios.

Off Menu e Romesh deram comentários, mas sem momentos fortes nas janelas.

---

## C. Diversidade britânica

**Candidatos britânicos acima do pedido de 1–2 extra:**
- **Miriam Margolyes / Laurence Olivier** (26);
- **Kate e o "quase cocó" em palco** (25, 2 partes);
- **Hummer** (Kush Jumbo e Michael Sheen, 25);
- **Helena Bonham Carter e a princesa Margaret** (24);
- **Ricky Gervais** (22);
- Miriam / Winona (22);
- Sebastian de Newcastle (22).

**Fontes britânicas a continuar:**
1. **Graham Norton RSS:** 248 episódios, quase todos por ver. Prioridade aos episódios "The One Where…" e à cadeira vermelha.
2. **Off Menu e Romesh:** comentários existem, mas o rendimento foi baixo. Manter, com a seleção automática.
3. Fontes por ligar: Parenting Hell (o canal encontrado não tem episódios longos), Sh**ged Married Annoyed e Help I Sexted My Boss (handles por descobrir).

**A qualidade justifica reforçar?**
- **Sim, no Pilar 3 britânico via Graham Norton**: 8 dos 11 têm 22 ou mais, e 6 têm 24 ou mais.
- Não justifica forçar outras fontes britânicas com resultados fracos.

---

## D. Melhorias técnicas

### D.1 Classificador de comentários (`tools/discovery/mdcat/comment_classifier.py`)

**Rótulos:**
- `owner` (o próprio canal);
- `numerology` (11:11…);
- `index` (listas de tempos);
- `promo`;
- `complaint`;
- `ad`;
- `personal`;
- `discussion`;
- `moment`;
- `neutral`;
- e a marca `needs_video` (o comentário fala do que se *vê*).

**Validação:**
- 168 comentários da ronda anterior, que rotulei à mão: **precisão 0,73, recall 0,95**, os 9 casos anteriores todos apanhados.
- ⚠️ As regras foram afinadas com este conjunto. Retirei 3 regras demasiado específicas, para não inflacionar o resultado.

**Teste fora da amostra (31 episódios novos), ao nível das janelas:**
- **10 de 24** pontos quentes automáticos apontavam para um momento audível real (42 %).
- 8 desses deram candidatos fortes ou aprováveis.
- **6 das 14 falhas eram comentários visuais** ("Carlos running his hands thru his hair", "that extra zoom", "Matt's face").
- Com `needs_video`, essas 6 saem da fila de áudio e ficam na fila do vídeo. A taxa sobe para 9/17 (53 %).
- Exceção: "Matthew Perry's face", que apontava para um momento audível forte.

**O que não funcionou:**
- Comentários genéricos sobre um comediante ("Dedrick hasn't had a good one since…").
- Curiosidades ("you're thinking of Nothing Compares 2 U").
- Correções do apresentador ("he meant Gen X").

### D.2 Alinhamento vídeo → áudio (`strategy_b.confirm_rare`)

**Medido em 13 janelas** com o momento real verificado na transcrição:

| Método | Erro mediano | ≤30 s | Falsas confirmações (11 janelas sem momento) |
|---|---|---|---|
| Estimativa pela duração | 26 s (máx. 121 s) | 6/13 | — |
| v2 (qualquer palavra do comentário) | 21 s | 8/13 | **7/11** |
| v3 (≥2 palavras em 30 s) | 28 s | 7/13 | — (rejeitava palavras raras certas) |
| **v4 (palavras raras: peso 1/frequência na janela)** | 24 s | 8/13 | **2/11** |

**Lições:**
1. A janela de ±4 min apanhou o momento em **13/13**.
2. O maior desvio foi no **Graham Norton** (121 s): o RSS tem blocos de anúncios que o vídeo não tem.
3. Uma palavra comum, como o nome de um apresentador, **não confirma nada**.
4. **Âncoras de 6 palavras** RSS↔RSS:
   - ✅ Funcionaram de forma inequívoca no Snap: 676 âncoras em "Rivals" e 451 em "The Battle".
   - Ficam como método de referência sempre que houver duas transcrições.
5. **Não foi possível medir âncoras vídeo↔RSS** num podcast: exigiria importar o vídeo de um podcast, e os imports estão pendentes de autorização.

### D.3 Snap Judgment, "Tonya For Hire" (✅)

| Episódio | Início da história no áudio RSS | Momento 5:00–9:07 da história | Vídeo oficial |
|---|---|---|---|
| **"Rivals"** (2973 s RSS / `YRIlywCCT34` 3006 s) | **32:04** (676 âncoras) | **37:04–41:11** RSS → vídeo ≈ +0–33 s | Recomendado (diferença total de só 33 s) |
| "The Battle" (2930 s / `zTYWV5GS-ok` 3144 s) | 42:07 (451 âncoras) | 47:07–51:14 RSS | Diferença de 214 s, menos fiável |

**O veredicto mantém-se INVESTIGATE 20.** O conteúdo não mudou. Muda só que o vídeo deixa de estar em falta.

### D.4 Problemas encontrados e corrigidos
- Um vídeo sem `duration` (estreia) partiu o script → corrigido. Perderam-se ~9 unidades.
- Correram duas cópias da mesma análise, por causa de um encadeamento antigo que sobreviveu → parei a duplicada.
- A janela do Graham Norton começava a meio de uma história → transcrevi o episódio completo. 📝 Fica a regra "alargar quando a janela começa a meio da narrativa".

---

## E. Shortlist editorial

Os tempos são do **áudio RSS**. No vídeo oficial, o Graham Norton fica ~0–2 min mais cedo (anúncios) e tem de ser confirmado.

Todos estão em **DIREITOS POR VERIFICAR**. Os do Graham Norton (fonte GB) e os do Hot Ones são de vídeo oficial, mas **não há ficheiro**: a produção precisa de uma via autorizada.

| # | Programa · pessoas · episódio | Pilar | País | Início–fim (áudio) | Dur. | Momento · hook → payoff | /27 | Vídeo oficial | Formato | Pendências |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | Graham Norton · **Miriam Margolyes** · compilação "Greatest Mic Drop Moments" | P3 | GB | 16:28–17:29 | 61 s (corte de 38 s possível) | Conheceu o Laurence Olivier → *"I started to [come] in my knickers"*. A reação do estúdio (Matthew Perry) | **26 STRONG** | `XWzB7VTnzaA` ≈16:24 | Inteiro | Episódio original; tempo exato no vídeo |
| E2 | Graham Norton · **"Kate"** (atriz) · idem | P4 | GB | 13:01–16:15 | 194 s | Nua num palco em arena: *"I'm going to shit myself"* → *"…gunfire"* | **25 STRONG** | `XWzB7VTnzaA` | **2 partes**: P1 13:01–14:42 (cliffhanger "naked on the stage"), P2 14:42–16:15 | Identificar a atriz no vídeo |
| E3 | Graham Norton · **Kevin Hart** · S25E6 | P3 | GB (programa) | 24:02–26:33 | 60 s + 81 s | Festa do caranguejo (*"oh no, baby"*) → clube de strip, asa de frango na cara | **25 STRONG** | `cQgcrUbfz9M` | **2 partes** (corte natural às 25:12) | Tempo no vídeo |
| E4 | Graham Norton · **Kush Jumbo e Michael Sheen** · compilação | P3 | GB | 18:01–19:12 | 71 s (51 s possível) | Dois britânicos numa série americana → *"what is a Hummer?" "a blowjob"* → *"I've been asking for the wrong thing"* | **25 STRONG** | `XWzB7VTnzaA` | Inteiro | — |
| E5 | Graham Norton · **Kevin Hart** · S25E6 | P3 | GB | 11:47–13:27 | 100 s | Leva os filhos a Filadélfia para uma lição → *"this place is a piece of [shit]"* → *"I'm just gonna show you books from now on"* | **24 STRONG** | `cQgcrUbfz9M` | Inteiro | Palavrão com bip no áudio |
| E6 | **Kill Tony** #786 · Lucas | P1 | US | 1:52:34–1:53:38 | 64 s | *"I ended up reading the Quran"* → *"on 9-11?"* → *"she sat on my face…"* → *"she's been radicalized"* | **24 STRONG** | `HRkJRG8UbXk` ≈1:52:15 | Inteiro | Humor religioso, sexual e negro (permitido) |
| E7 | Graham Norton · cadeira vermelha · **Naomi** (AU) · S25E8 | P4 | GB/AU | 41:59–42:56 | 57 s | De onde veio o menino Jesus? → *"from my mum's vagina"* (eco na catedral) | **24 STRONG** | `oSAbYDPZfR0` | Inteiro | Tempo no vídeo |
| E8 | Graham Norton · **Helena Bonham Carter** · "Best Spooky Stories" | P4 | GB | 5:17–6:58 | 101 s | Pede autorização à princesa Margaret, já morta, através de uma vidente → *"better than the other actor"* / *"get the smoking right"* | **24 STRONG** | `MvMyPh_LxmE` | Inteiro (não há corte natural bom) | Episódio original |
| E9 | **Theo Von** #692 · Sophie Cunningham | P2 | US | 10:36–11:20 | 44 s | Fotos antigas: *"did they not have colored pictures?"* → *"look at six of my teammates"* | 23 APPROV. | `48BawIwaqc0` @10:20 | Inteiro | — |
| E10 | Graham Norton · cadeira vermelha · **Aaron** (NZ) · S25E8 | P4 | GB/NZ | 40:05–40:50 | 45 s | Sexo na pausa de almoço → ombro deslocado, ambulância → *"never seen her again"* | 23 APPROV. | `oSAbYDPZfR0` | Inteiro | — |
| E11 | Graham Norton · **Ethan Hawke** · Spooky | P3 | GB | 3:06–3:47 | 41 s | Ouija: na outra vida ele foi… *"James Dean"* → *"just one E in Dean"* | 23 APPROV. | `MvMyPh_LxmE` | Inteiro | — |
| E12 | Graham Norton · **Miriam Margolyes** · compilação | P3 | GB | 9:24–10:16 | 52 s | A Winona Ryder "roubou-lhe" a nomeação → *"that bitch"* → *"she's very gassy"* | 22 APPROV. | `XWzB7VTnzaA` ≈8:24 | Inteiro, ou 2 partes com o peido das 8:35 | — |
| E13 | **Theo Von** #690 · Josh Brolin | P3 | US | 48:42–49:40 | 58 s | *"How much do you think I made from No Country?"* → 30 mil | 22 APPROV. | `dHiut0fysw0` @47:49 | Inteiro | — |
| E14 | **Theo Von** #692 | P2 | US | 51:24–52:10 | 46 s | "Barreira racial" no basquetebol → *"you're an idiot" / "I know, but I'm good at it"* | 22 APPROV. | `48BawIwaqc0` @50:40 | Inteiro | — |
| E15 | **Bad Friends** Ep 340 · AYG | P2 | US | 29:40–30:28 | 48 s | *"I think about them sexually when I'm trying not to cum"* → *"No, it was rude"* | 22 APPROV. | `kTdz4siPWFc` @29:15 | Inteiro | — |
| E16 | **Hot Ones Classic** · Ricky Gervais | P3 | US (programa) / GB | 29:37–30:57 | 80 s | *"What about the kids of Syria?"* → *"put the kid back in the water"* / *"guitar lessons"* | 22 APPROV. | ❓ por localizar | Inteiro | Ligar ao vídeo |
| E17 | **Hot Ones Versus** · KAT e Jordyn Woods | P3 | US | 5:31–6:50 (vídeo) | 79 s | Batalha de elogios → a asa → *"that's illegal"* | 22 APPROV. | `JCh25GiIm50` (**720p, ficheiro importado**) | Inteiro | Pouco conhecido no Reino Unido |
| E18 | Graham Norton · cadeira vermelha · **Sebastian** (Newcastle) · compilação | P4 | GB | 11:21–12:57 | 96 s | Trocado no baile da escola… pelo convidado do sofá → *"You're old!"* | 22 APPROV. | `XWzB7VTnzaA` | Inteiro | Reação visual |

**INVESTIGATE (não estão prontos):**
- Theo e o canguru (20);
- Theo e o Bobby Lee "chinês" (21);
- Kill Tony, Luella (21): contém um insulto racial dito pelo Donnell, risco de plataforma;
- Kill Tony, a piada da tartaruga do Tony (20, curta);
- KAT, "explode" (21).

**Reavaliação dos anteriores (só com dados novos):**

| Candidato | Nova informação | Estado |
|---|---|---|
| Moth Crowd Control (Adam Wade, STRONG 24) | O vídeo da história existe **no canal do próprio narrador** (`izEjBHxdXCI`, 2011), não no da Moth. Não está confirmado se é a mesma atuação | Mantém. Vídeo: por confirmar |
| Moth Mt Olympus (APPROVABLE 22) | 1 pesquisa: 0 resultados | Sem vídeo |
| RISK! The Magus (APPROVABLE 22) | O canal `@RISKshow` existe, mas só tem Shorts de ~30 s; não está nos últimos 50 | Sem vídeo |
| Moth Confessions (STRONG 25) e DOAC polícia (APPROVABLE 22) | Vídeos oficiais já confirmados na ronda passada | Sem alteração |
| Theo Von "Amish Nose" (STRONG 24) e Kill Tony "Gorilla" (APPROVABLE 22) | Vídeo oficial e convidado confirmados (`4Mr9A3V4zXo`, `vnSyAa9xl9Y`). **A parte visual continua sem ser vista** | Precisam do ficheiro (import ou via autorizada) antes de produção |

**Catálogo (scratchpad):**
- `evaluations5`: 21 linhas;
- `video_links`: +6;
- 2 feeds novos.

---

## Próximos passos propostos (aguardam aprovação)

1. **Autorizar os imports do vidIQ** (grátis) do **Mikey Day** e do **Kim/Sarah**, e dos vídeos visuais (Theo "nose", Kill Tony "gorilla") para os ver.
2. **Graham Norton RSS em escala:**
   - ~15 episódios "The One Where…";
   - os restantes segmentos do Spooky Stories;
   - deteção de riso + leitura à volta dos picos.
   - Custo: ~3 h de CPU e 0 pesquisas.
3. **Afinar a duração:** propor cortes de ≤45 s para os candidatos de 46–75 s, quando o payoff o permitir.
4. **Fontes AU/IE/CA:** o método dos comentários não resultou. Proponho tentar em vez disso:
   - episódios completos RSS com riso: The Debaters (CA), Hamish & Andy;
   - a cadeira vermelha do Graham Norton, que traz histórias de público australiano e neozelandês.
5. 📝 Integrar `needs_video` e `confirm_rare` no fluxo, quando autorizares a passagem ao pipeline.

**Ficheiros:**
- este relatório;
- `tools/discovery/mdcat/comment_classifier.py`;
- `tools/discovery/mdcat/strategy_b.py` (`confirm_in_audio`, `confirm_rare`);
- `tools/discovery/mdcat/adapters/youtube.py` (`include_owner`);
- `tools/discovery/research/` (`round4.py`, `round4b.py`, `r4_tx.py`, `snap_align.py`, `rss_full_av.py`, `av_local.py`, `val.py`, `fe_view.py`, `v.py`).

Paro aqui e aguardo a tua aprovação.
