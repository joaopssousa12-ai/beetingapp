# MIC DROP: API, otimização da estratégia B, Pilar 4, Hot Ones e Graham Norton (relatório)

**Data:** 29/11/2026 (hora de Lisboa ≈ UTC).

**O que não foi feito:**
- integração no pipeline;
- produção ou exportação;
- publicação ou agendamento;
- processos recorrentes;
- compras ou créditos;
- emails;
- mexer nos 11 vídeos.

**Legenda:**
- ✅ = testado com dados reais
- 🧪 = testado por simulação
- 🟡 = parcialmente funcional
- 📝 = apenas proposto

**Direitos:** todos em DIREITOS POR VERIFICAR, separados do veredicto.

---

## A. YouTube Data API

### Chave
- A **chave antiga não foi usada** nesta fase.
- Fiz **1 pedido de verificação sem chave** (`videos.list`): devolveu *400 "API key not valid"*. **Ainda não há chave nova nos Network secrets.**
  - Uma chave inválida não fica associada ao projeto, por isso este pedido não conta para a quota.
- **Consequência:** nesta fase **não houve chamadas à API**. As tarefas que dependem dela ficaram por fazer.
  - **Quota consumida nesta fase: 0 pesquisas, 0 unidades.**

### Quota (registo `yt_api_state/quota_log.jsonl`, verificado)

| Tarefa (29/11, 22:46–22:48 UTC) | search.list | Outras (unidades) |
|---|---|---|
| Validação | 0 | 1 (videos) |
| Bateria (título, programa, convidado, canal) | 4 | 4 (videos) + 1 (channels) |
| Uploads Jimmy Carr | 0 | 1 (channels) + 1 (playlistItems) + 1 (videos) |
| Capítulos | 0 | 2 (videos) |
| Comentários (14 vídeos) | 0 | 14 (commentThreads) |
| **Gémeo com API (28 episódios)** | **64** | 61 (videos) |
| **Total** | **68** | **86** |

**Porque foram 68 e não ~10:**
- A previsão contava só com a bateria (4–10 pesquisas).
- O **gémeo** faz **2 a 3 pesquisas por episódio** (programa + título, programa + convidado, título), e corri-o em 28 episódios: **64 pesquisas**.
- Nenhuma foi paginação nem repetição (68 consultas diferentes).

**Limite e reposição:**
- O limite próprio do `search.list` é de 100 chamadas/dia; o resto partilha 10 000 unidades/dia.
- A quota é reposta à **meia-noite, hora do Pacífico** (08:00 UTC de 30/11).
- **Hoje restam 17 pesquisas** até ao teto que definiste (85). Depois da reposição, o limite operacional é 80/dia.

**Correção aplicada para não repetir:**
- 📝 O gémeo com a API deve fazer **1 pesquisa no canal oficial** (programa conhecido) em vez de 3 pesquisas globais. Passa de ~2,3 a ~1 pesquisa por episódio.
- 📝 Os resultados ficam em cache.

### Estado dos endpoints (testes reais da fase anterior)
- ✅ `search`, `channels`, `playlistItems`, `videos` e `commentThreads` funcionaram.
- 🟡 Capítulos: dependem de o vídeo os ter.

### Utilidade dos comentários com timestamps
- ✅ É um **bom sinal em episódios longos de canais grandes** (Kill Tony, 2 Bears, Romesh).
- ✅ É **nulo em clips curtos**.

### ⚠️ Correção: 2 Bears (P2-A2)
- Voltei a transcrever 47:40–51:00 com o **Whisper large-v3**, um modelo mais preciso que o usado antes.
- **O áudio diz "PCP"**, várias vezes:
  - *"people on coke versus people on PCP"*;
  - *"just low grade PCP"*;
  - *"Tiger on PCP"*.
- O comentário *"Dr. Drew said coke vs meth, not PCP"* **corrige a memória do apresentador, não a transcrição**. A adenda anterior estava errada e já está corrigida.
- **Consequência editorial:** a frase **não pode ser apresentada como citação verificada do Dr. Drew** (é a recordação do Tom Segura, que os espectadores dizem estar errada).
- **Veredicto mantido: APROVÁVEL (22/27)**, só com esta ressalva.
- O excerto da cetamina continua **não aprovado** (decisão separada, por envolver suicídio).

---

## B. Estratégia B v2 (`tools/discovery/mdcat/strategy_b.py`)

| Melhoria | Estado | Resultado (dados reais do Piloto 2) |
|---|---|---|
| **Localizar o tema à volta do capítulo** (palavras do título do capítulo ±8 min, grupo de menções mais denso) | ✅ | Erros face ao início real: **0 s** (Floater) · **−16 s** (2 Bears) · **−18 s** (mocho) · **−51 s** (Bad Friends, onde o capítulo estava 3 min desalinhado; antes falhava totalmente). Os erros são sempre um pouco *antes* do momento, que é a margem segura. Falha quando a palavra-chave é mal transcrita (Romesh, "Shanthi": 0 menções). |
| **Extensão automática** (narrativa cortada no fim, sem payoff, ou começo a meio da frase) | ✅ | No Dish, a janela original [9:47–11:47] → propõe [11:47–14:47], que cobre o payoff (~12:45). |
| **Filtro de trailers e promos** (nunca exclui só por ser curto) | ✅ | Apanha "Returning February 2026", "New Music: …", "Trailer…", "Introducing…". Deixa passar os bons (Ken Jeong, MINI). **Não apanha** "The Downside with Gianmarco Soresi" (trailer com título neutro); para esse caso é preciso a descrição. |
| **Agrupar comentários com timestamps** (±25 s, pontuação = menções + √gostos) | 🟡 | Testado com os comentários reais guardados (só os 3 principais por vídeo). 2 Bears: **vídeo 49:15 → áudio 49:16, confirmado por texto**. Kill Tony: 48:08 e 79:35 mapeados por estimativa (não confirmados porque essas zonas não estão transcritas). |
| **Mapear tempo do vídeo → tempo do áudio** | 🟡 | Estimativa por duração + confirmação por palavras do comentário na transcrição. Sem a transcrição do vídeo fica "por confirmar". |

**Diferença face ao método anterior:**
- Antes: janela fixa no tempo do capítulo, cortada no fim do capítulo.
- Agora: encontra o tema, alarga até ao payoff e ignora promos.
- **Ainda não corrido numa amostra nova**: precisa da API para os comentários e para a seleção por canal oficial.

**Problemas restantes:**
- palavras-chave mal transcritas;
- trailers com títulos neutros;
- capítulos com títulos vagos ("Marriage advice").

---

## C. Pilar 4: as 8 histórias reavaliadas (material completo lido; 2 transcrições alargadas)

| # | Candidato | Veredicto | Tempos no áudio RSS | Editorial |
|---|---|---|---|---|
| 1 | **Diary of a CEO, polícia corrupto (Michael Dowd)** | 🟡 **APROVÁVEL** | 68:21 → 71:07 (~2:45) | 22 |
| 2 | **Snap Judgment, "Tonya For Hire"** | 🔵 INVESTIGAR (suplente) | 5:00 → 9:07 (~4:00) | 20 |
| 3 | **The Moth, "Crowd Control" (Adam Wade)** | 🟢 **FORTE** | 10:14 → 14:23 (corte recomendado 10:53–14:23, ~3:30) | 24 |
| 4 | **The Moth, "Confessions" (Christina Nassi)** | 🟢 **FORTE** | 13:16 → 15:49 (~2:35) | 25 |
| 5 | **RISK!, "The Magus" (Nelson Lugo)** | 🟡 **APROVÁVEL** | 9:28 → 12:21 (~2:55) | 22 |
| 6 | Fitzy, catfish de Lincoln Lewis | 🔴 REJEITAR | — | — |
| 7 | Will & Woody MINI, fantasmas | 🔵 INVESTIGAR (suplente) | 2:53 → 5:08 | 19 |
| 8 | How To Fail, luto (Bonnie Tyler) | 🔴 REJEITAR | — | — |
| ➕ | **The Moth, "Mt Olympus" (Caroline Connelly)**, *novo, mesmo episódio* | 🟡 **APROVÁVEL** | 3:51 → 7:10 (~3:20) | 22 |

### 1. Diary of a CEO, o polícia corrupto (APROVÁVEL, 22/27)
- **Hook:** em liberdade sob fiança, planeia fugir para a Nicarágua *"to become a shrimp fisherman"*.
- **Desenvolvimento:** a família deu as casas como fiança (350 000 $). Para os pagar, alinha num roubo de dinheiro e droga.
- **Payoff:** o amigo de 7 anos, Kenny, *"was working for the federal government… wearing a wire"*. Remate: *"takes me from a low-life drug dealer to a low-life kidnapping murderer guy"*.
- **Razão:** reviravolta clara, contada na primeira pessoa; é um caso público.
- **Vídeo:** existe um clip oficial "DOAC Clips" ("Ex Corrupt Police Officer Breaks Down!"), mas não sei se contém este trecho. Falta encontrar o episódio completo com a API.
- **É preciso** transcrever o vídeo para acertar os tempos (há anúncios no áudio).

### 2. Snap Judgment, "Tonya For Hire" (INVESTIGAR, suplente 20/27)
- **Hook:** *"Hey, Tanya, go home"*, gritado na rua por ser igual à Tonya Harding.
- **Desenvolvimento:** Boston Globe → concurso de sósias do Geraldo (*"Do you mind looking like a dude who had an affair with a 16-year-old?"*) → julgamento encenado, *de patins calçados*.
- **Payoff:** fraco nesta parte (o fim está no episódio seguinte).
- **Razão:** boa narrativa, mas pede contexto de 1994 a um público jovem.
- **Vídeo:** não encontrado. É só áudio.

### 3. The Moth, "Crowd Control" (FORTE, 24/27)
- **Hook:** desempregado e no fundo do poço, só quer uma sandes de rosbife.
- **Desenvolvimento:** duas senhoras italianas passam-lhe à frente. Explode com o empregado ("John"). Uma senhora: *"Shame on you, John's mother is sick."*
- **Payoff:** liga a pedir desculpa, *"the best 15 minutes of my life"*, e o John: *"I'd love to keep talking… but there's a lot of people here."* Agora é ele a segurar a fila.
- **Razão:** arco circular, gargalhadas do público, universal.
- **Vídeo:** por encontrar (a API vai pesquisar no canal oficial do Moth). Só áudio por enquanto.

### 4. The Moth, "Confessions" (FORTE, 25/27)
- Encontrado ao **alargar a janela**: a duração indicada no feed estava errada.
- **Hook:** volta a confessar-se aos 23 anos, *"might as well get forgiven"*.
- **Desenvolvimento:** confessa tudo de olhos fechados (sexo antes do casamento, um aborto, uma relação com um homem casado…).
- **Payoff:** abre-se a portinhola: *"Oh, I'm sorry for being late. You may begin."* O padre acabava de chegar. Ela confessa só o leve, e *"I've never been back to confession."*
- **Razão:** reviravolta perfeita.
- **Prudência:** a menção ao aborto (uma palavra, confissão da própria) pode polarizar os comentários.

### 5. RISK!, "The Magus" (APROVÁVEL, 22/27)
- **Hook:** um mágico cético e a avó, praticante de santería.
- **Desenvolvimento:** ataque de asma aos 10 anos → o "quarto dos santos" → ritual.
- **Payoff:** volta a respirar, e *"it's also entirely possible that I was just too fucking terrified to have an asthma attack"*. Fecho caloroso (as panquecas).
- **O animal:** o sacrifício é descrito numa frase, em contexto religioso. **Não é exploração gratuita**, mas a imagem do sangue é um risco de plataforma.
- **Vídeo:** não encontrado. É só áudio.

### 6. Fitzy, catfish (REJEITAR)
- É um **resumo de segunda mão** de uma reportagem do 60 Minutes, com pessoas privadas identificáveis e outra pessoa citada de passagem.
- O payoff é fraco (*"what a twist"*). O valor está na fonte original, não neste resumo.

### 7. Will & Woody, fantasmas (INVESTIGAR, suplente 19/27)
- Ceticismo cómico: *"it wasn't even his favourite pot plant"*, *"you look like a dead girl and hear clip-clopping… where's the horse?"*.
- Só serve o corte 2:53–5:08. **Excluir a 1.ª chamada** (sobre uma pessoa desaparecida).

### 8. How To Fail, Bonnie Tyler (REJEITAR)
- Luto sincero (irmã nado-morta, irmão, mãe com Alzheimer). **Sem entretenimento**. Seria explorar um momento de dor.

### ➕ The Moth, "Mt Olympus" (APROVÁVEL, 22/27), novo
- Aos 29, de volta a casa dos pais, sobe o Olimpo pela fotografia do Instagram. Perde-se, a irmã chora, e ela oferece-lhe passas.
- Aparecem dois australianos *"like Greek gods"*: *"one of these men might want to date me, and they might have health insurance. Mom will be thrilled."*

**Resultado do Pilar 4:** antes **0 fortes**; agora **2 FORTES + 3 APROVÁVEIS**, 2 suplentes e 2 rejeitados.

**Para onde ia o problema:**
- Faltava **ler a história até ao fim**: payoff fora da janela, duração do feed errada.
- Em 2 casos o momento **não servia** (rejeitados).
- 4 dos 5 bons **não têm vídeo encontrado** (Moth e RISK! são sobretudo áudio). Estão na fila para a pesquisa no canal oficial com a API.

---

## D. Hot Ones e Graham Norton (sem API, com a pesquisa pública atual)

**Feito (✅, dados reais):** listagem dos canais oficiais (@OfficialGrahamNorton, @FirstWeFeast) e 2 pesquisas públicas.

| | Graham Norton | Hot Ones |
|---|---|---|
| O que o canal publica | **Clips já cortados (1–3 min) com títulos descritivos** + episódios completos e compilações | **Episódios completos (18–30 min)** + formatos (Versus, Wing Pong, Slice Joint) |
| Sinal de descoberta | **Alto só pelo título**: *"Willem Dafoe Has Been Cloned!"* (1:49), *"Jamie Oliver Went Up Against Robert De Niro. And Lost."* (1:06), *"The One Where Taylor Swift Crashed Her Car Twice"* (episódio de 41 min) | **Baixo pelo título** (só o convidado: *Druski Hits a Wall*, *Mikey Day Breaks Character*, *Michelle Yeoh Gets Physical*). Precisa dos comentários com tempos. Também *Janelle James Bombed So Hard Her Soul Left Her Body* (Slice Joint, stand-up) |
| Transcrição | ⛔ Não disponível sem custo (a API não dá legendas de terceiros; vidIQ = 5 créditos, saldo 0 até 19/12) | idem |
| Veredictos | **Nenhum** (sem conteúdo não avalio) | **Nenhum** |

**Viabilidade real sem RSS:**
- A **descoberta** é viável: listas e títulos, e com a API os comentários com tempos.
- A **avaliação** **não** é viável sem transcrição. Só há três vias:
  - créditos do vidIQ (renovam a 19/12);
  - ficheiro por via autorizada;
  - ou o Claude a avaliar só pela descrição, o que não aceito para um veredicto.

**Próximos a analisar (quando houver API e transcrição):**
- **Graham Norton:**
  - "Willem Dafoe Has Been Cloned!";
  - "Jamie Oliver vs De Niro";
  - o episódio "Taylor Swift Crashed Her Car Twice" (procurar o momento pelos comentários).
- **Hot Ones:**
  - Druski;
  - Mikey Day;
  - Janelle James (Slice Joint).
- **Custo previsto:**
  - API: ~6 chamadas de comentários (6 unidades) + 0–2 pesquisas;
  - transcrição: 6 × 5 créditos do vidIQ = 30 créditos, ou o ficheiro.

---

## E. Conclusão operacional

1. **Estratégia mais eficiente agora:** **B v2**, ou seja, sinal prévio (capítulo, comentário com tempo ou título forte) → localizar o tema → alargar até ao payoff → avaliação completa. Juntam-se **segmentos de storytelling com público** (The Moth, RISK!, clips do JFL), que acabaram por render muito quando lidos até ao fim.
2. **Fontes com melhores candidatos até agora:**
   - JFL (stand-up);
   - **The Moth** (2 fortes + 1 aprovável num só episódio);
   - Jimmy Carr Crowd Work;
   - The Imperfects e Dish (não-comédia);
   - Kill Tony;
   - 2 Bears.
3. **Pilares sub-representados:**
   - O **Pilar 3** tem candidatos (Bill Bailey, Andy Lee), mas Graham Norton e Hot Ones continuam **bloqueados por falta de transcrição**.
   - **Irlanda e Canadá** continuam com poucos candidatos fortes.
   - O Pilar 4 **deixou de estar vazio**.
4. **Bloqueios técnicos seguintes:**
   - **chave nova da API** (Network secrets);
   - transcrições de vídeos só-YouTube (Graham Norton, Hot Ones);
   - **ficheiros de vídeo** (0 acessíveis);
   - vídeo correspondente para os programas só em áudio (Moth, RISK!, Snap Judgment).
5. **Recomendação para a fase seguinte** (aguarda aprovação):
   1. Guardar a chave nova em Network secrets (sem a colar no chat).
   2. Com a API, gastando no máximo ~15 pesquisas e ~60 unidades:
      - procurar no canal oficial do Moth, do RISK! e do Snap os vídeos dos 4 candidatos do Pilar 4;
      - recolher os comentários dos 6 vídeos de Graham Norton e Hot Ones;
      - correr a estratégia B v2 em 10 episódios novos com comentários.
   3. Decidir sobre a transcrição de vídeos só-YouTube: créditos do vidIQ a partir de 19/12, ou esperar pelos ficheiros por via autorizada.

**Ficheiros novos:**
- `tools/discovery/mdcat/strategy_b.py`
- `tools/discovery/mdcat/pilar4_reavaliacao.txt`
- este relatório

**Corrigido:** a adenda do Piloto 2 (interpretação do comentário do 2 Bears).

Paro aqui e aguardo a tua aprovação.
