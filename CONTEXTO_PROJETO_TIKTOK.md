# CONTEXTO DO PROJETO — Página de clips "Mic Drop" (TikTok)

> **Para que serve este documento:** transferir todo o contexto deste projeto para outro assistente de IA (ChatGPT), para que consiga continuar exatamente de onde ficámos.
> **Escrito por:** Claude (assistente que trabalhou no projeto de 19/11/2026 a 26/11/2026).
> **Última atualização:** 26 de novembro de 2026, à noite (hora do Luxemburgo).
> **Língua de trabalho com o utilizador:** português de Portugal. Os conteúdos publicados (hooks, legendas, capas) são em **inglês**.

### Como ler este documento
- **[CONFIRMADO]** = facto verificado ou decisão explícita do utilizador.
- **[DECISÃO]** = regra combinada que deve ser respeitada.
- **[SUGESTÃO]** = ideia minha ou em discussão, ainda **não aprovada**.
- **[ABANDONADO]** = já não se aplica.
- **[LIMITAÇÃO]** = algo que não sei, ou não consegui confirmar.

### Aviso importante para o ChatGPT (ler primeiro)
1. **Este projeto NÃO é de vídeo gerado por IA.** Não há personagens inventadas, prompts de geração de imagem/vídeo nem identidade facial a preservar. O trabalho é **clipping**:
   - pegar em momentos de podcasts, stand-up e programas de TV reais (YouTube);
   - cortá-los para formato vertical 9:16;
   - pôr legendas, hook, marca e capa;
   - entregar um pacote diário ao utilizador, que publica à mão no TikTok.

   As secções 4 e 5 foram adaptadas a esta realidade: os "prompts" são as regras e instruções de produção, e as "personagens" são as pessoas reais e as fontes.
2. **O trabalho técnico era feito num ambiente com ferramentas que tu provavelmente não tens:** um contentor Linux com ffmpeg, Python, o Whisper (transcrição local), conectores do vidIQ, do Metricool e do Google Drive, e uma tarefa agendada diária.
   - Os ficheiros, scripts e vídeos estão nesse ambiente, que é temporário, e **não vêm com este documento**.
   - O que vem aqui são as regras, as especificações e os parâmetros exatos, para poderes reproduzir o processo com as ferramentas que tiveres, ou orientar o utilizador.
3. **O utilizador não me enviou nenhum ficheiro além do texto do pedido.** Na mensagem dele dizia "vê o ficheiro em anexo", mas só recebi o texto do pedido deste documento. **[LIMITAÇÃO]** Se havia um anexo, não o vi.

---

## 1. Visão geral do projeto

### 1.1 Conceito da página
- **Nome:** **Mic Drop**.
- **Contas:**
  - **TikTok `@themicdrop.tv`**: a principal e a única ativa neste momento.
  - **Instagram `@themicdrop.tv`**: em pausa (ver 2.6).
  - **YouTube `@themicdrop_tv`**.
- **Conceito atual [DECISÃO 25/11]:** página **100% de comédia e podcasts**.
  - Os melhores momentos de stand-up, podcasts, talk shows e programas de comédia.
  - Também conversas "muito interessantes" que não sejam comédia: histórias incríveis, mistério, ciência, dinheiro, celebridades, motivação.
- **Bio atual do TikTok** (posta pelo utilizador): *"funniest podcast & stand-up moments daily 🎤😂 follow for more"*.
- **Foto de perfil:** um microfone amarelo sobre fundo escuro.

### 1.2 Objetivos
- **Curto prazo:** sair do "grupo de teste" do TikTok, onde os vídeos ficam presos em ~150–220 views, ganhar os primeiros 1.000 seguidores e perceber que conteúdos dão mais views.
- **Médio prazo:**
  - Ter uma página de nicho reconhecível, com marca própria (cores, capas, chip amarelo).
  - Publicar 10 vídeos por dia.
  - Fazer séries (Part 1/2/3) e Top 5.
- **Longo prazo:**
  - Monetizar. As campanhas pagas (Content Rewards) estão em pausa e podem voltar quando a conta tiver alcance.
  - O Creator Rewards do TikTok exige 10 mil seguidores, 100 mil views em 30 dias e vídeos com mais de 1 minuto. **[SUGESTÃO]** Por isso faz sentido habituar a conta a vídeos de mais de 1 min que segurem as pessoas.

### 1.3 Público-alvo (dados reais, print do TikTok Studio de 25/11, semana de 17 a 23/11)
- **Países:** Reino Unido 62,4%, Irlanda 14,7%, Austrália 4,2%, EUA 2,8%, Alemanha 1,5%.
- **Idades:** 18–24 = 39,1%, 25–34 = 45,3%, 35–44 = 8,7%, 45–54 = 5%, 55+ = 1,9%.
- **Horas mais ativas:** entre as 00h e a 01h, sobretudo à terça-feira.
- **Consequência [DECISÃO]:** incluir comédia britânica e irlandesa nas fontes, como Graham Norton, Jimmy Carr, Michael McIntyre, Taskmaster, 8 Out of 10 Cats, Would I Lie To You, Sidemen, Big Narstie, Romesh Ranganathan e Rob Beckett.

### 1.4 Identidade pretendida
- Página limpa, coerente, com uma "cor da casa" (amarelo **#FFD60A**).
- Capas iguais em todos os vídeos.
- Clips completos: a piada ou a história inteira, nunca cortada a meio.
- Variedade de fontes, sem saturar com os mesmos podcasts.

---

## 2. Histórico completo do trabalho

### 2.1 Fase 1: campanhas pagas (19 a 24/11) [ABANDONADO como foco]
- O utilizador gere a página e fazia **clipping pago** pelo **Content Rewards** (plataforma na Whop), que paga por cada 1.000 views aprovadas.
- Havia também uma segunda página, **Clipadoo** (gaming e streamers: TikTok/IG `@clipadoo.clips`, YouTube `@clipoo.clipss`). **Está em stand-by.**
- **Campanhas trabalhadas:**
  - CMA (Mumford & Sons e Chris Stapleton, Zach Top, Lainey Wilson).
  - Jo Koy (especial de comédia, só Instagram).
  - Concessions (filme).
  - Kitsch (Nic da Love Island).
  - The Weeknd, Hong Kong.
  - Internet Girl.
- **Campanhas da "Clip Ship" nas quais o utilizador entrou depois**, com os briefs na Drive do utilizador:
  - **Madeon Victory Live:** $3 por 1k, a digressão acabou a 21/11.
  - **Leon Bridges, Then/Now:** $2 por 1k.
  - **Lainey Wilson x Taylor Swift:** só TikTok.
  - **Adams Out There:** viagens, $2 por 1k.
- **Regras das campanhas Clip Ship:**
  - Depois das 2.000 views, gravar o ecrã das analytics do vídeo e submeter.
  - Engagement de pelo menos 0,9%.
  - Público Tier 1.
- **Regras específicas por campanha:**
  - **Madeon:** abrir no palco, texto em minúsculas, #madeon #tour.
  - **Leon:** 4–5 s de imagem antiga ("Then") a passar para a atual ("Now"), com uma frase sobre o percurso dele; #leonbridges #happinessanytime.
  - **Lainey x Taylor:** a Taylor a reagir nos primeiros 2 s, @laineywilson, nomear "Kinda Love It".
  - **Adams:** pelo menos 25 s, badge com @Adamsouttheree e o logótipo do YouTube sempre no ecrã, legenda "Full video on YouTube - AdamsOut Theree", áudio original, **sem voz de IA**.
- **Descobertas desta fase [CONFIRMADO]:**
  - **TikTok publicado por app externa** (vidIQ ou Metricool) **dá 0 views**; publicado à mão dá 150–590. **Por isso o utilizador publica sempre o TikTok à mão.**
  - **Instagram:** vários reels com 0 views por "conteúdo não original" e por música com direitos.
  - **O clipping é um jogo de volume:** a maioria dos clips de todas as páginas fica pequena e só alguns rebentam.
- **O utilizador rejeitou a Zach Top** ("chega de Zach"). Não usar mais.

### 2.2 Instagram marcado [CONFIRMADO]
- A conta do Instagram `@themicdrop.tv` foi marcada com "o conteúdo pode não ser originalmente teu" e deixou de ser recomendada a quem não a segue.
- O utilizador pediu revisão a 23/11 e arquivou os vídeos marcados, como o próprio Instagram sugeria (arquivar esconde, não apaga).
- **[DECISÃO]** Não publicar no Instagram até o utilizador confirmar o resultado da revisão. A tarefa horária que mandava links do IG foi desativada.

### 2.3 Fase 2: clips de crescimento (23 a 25/11)
- O utilizador aprovou fazer clips "de crescimento", que não são para campanhas: podcasts virais, stand-up e podcasts não-cómicos.
- Regras que ele deu:
  - "Se os vídeos têm n-word ou fuck ou assim, só tem de bipar… há sempre uma solução." Não se deixam de fora momentos engraçados por causa de palavrões: **bipa-se.**
  - "O importante é ter a história toda, clips de 1 e 2 min não é invulgar agora." Menos de 30 s só para piadas rápidas.
  - Cerca de 10–15 clips por hora de podcast.
- Foram produzidos **100 clips de crescimento** (stock).
- **Voz de IA:**
  - Testaram-se intros com voz sintética (Kokoro TTS, voz "am_puck" a velocidade 1.22, a "voz 2" que o utilizador escolheu).
  - O utilizador gostou das demos, mas **no TikTok prefere clips simples, sem voz de IA**. **[ABANDONADO no TikTok]**
- **Top 3/Top 5 com voz:**
  - Discutido. O utilizador quer Top 5 feitos com clips de **episódios diferentes**.
  - **[SUGESTÃO pendente]** Ainda não foi feito nenhum.

### 2.4 Fase 3: viragem para 100% comédia e podcasts (25/11) [DECISÃO]
- **Stats de 25/11 (semana de 17 a 23/11):**
  - 9,6 mil views, 525 likes, 4 partilhas, 0 comentários.
  - Só 20 visitas ao perfil.
  - 6,1 mil espectadores, todos novos.
- **Análise:**
  - A conta estava a misturar música, viagens, anúncios e comédia, e o TikTok não sabia a quem a mostrar.
  - As campanhas não estavam a pagar, porque nenhum vídeo passou das 2.000 views exigidas.
- O utilizador disse: **"Ok vamos cagar na campanha então."** Resultado: campanhas em pausa e TikTok só com comédia e podcasts.
- **Vídeo do Zach (16,7 s):**
  - 1.169 views, tempo médio de 5,8 s, só 10% viram até ao fim, 0 seguidores ganhos.
  - Mostra que o problema principal é a **retenção** e que as views de música não trazem seguidores.

### 2.5 Duração dos clips: evolução da decisão
- Primeiro sugeri clips mais curtos (30–60 s) porque os longos (83–94 s) estavam fracos.
- O utilizador corrigiu:
  - "Pode haver clips com 1 min ou 65 segundos sem segunda parte, não há mal nisso."
  - "Vamos fazendo testes de clips de 20, 30, 40, 60, 90 segundos."
  - E depois: **"Atenção, não precisa de ser tão linear… é tudo relativo e dependente da piada em si."**
- **[DECISÃO FINAL]** A duração depende do momento. O clip dura o que a piada ou a história precisa. Não há quotas de durações.
- Quando a história é longa, divide-se em **Part 1 / Part 2 (/ Part 3)**. Também se pode testar dividir um clip de ~1 min em 2×30 s ou um de ~90 s em 2×45 s, consoante o momento.
- **REGRA DE OURO [DECISÃO]:** "Não quero que cortes nenhuma piada, conversa ou momento, não quero um clip que o tema já vá a meio ou não chegue ao fim."

### 2.6 Marca visual dos vídeos (25/11)
- Pedido do utilizador: "algo de trademark… algo diferente nem que seja a nível estético, mas nada muito louco"; pediu 3 opções do mesmo clip.
- **Opções feitas no clip do Katt Williams, "Noah":**
  - **A:** selo escuro "MIC DROP" em baixo.
  - **B:** barra de progresso amarela e tag "@themicdrop.tv".
  - **C:** chip amarelo com a fonte e um ecrã final "FOLLOW FOR MORE".
- **Evolução:**
  - O utilizador gostou do chip amarelo e da barra.
  - Perguntou se em baixo ia mais alguma coisa. Recomendei não pôr nada, porque o TikTok já mostra o @ e essa zona fica tapada pela interface.
  - Com o chip em cima ficava "muita coisa em cima", porque o título também lá está. O chip passou para baixo das legendas.
  - Pediu que eu pesquisasse o que fazem as páginas grandes: deixam a parte de cima limpa, usam legendas palavra a palavra com destaque e marca discreta e consistente. Escolhi a **versão 2** e o utilizador gostou.
- **[DECISÃO FINAL] Layout de cada vídeo (1080×1920):**
  - Hook/título branco no topo.
  - Vídeo ao centro.
  - Legendas palavra a palavra, com a palavra ativa a amarelo.
  - **Chip amarelo com os nomes**, por baixo das legendas (y=1445).
  - **Barra de progresso amarela** de 10 px (y=1532), a encher da esquerda para a direita durante o vídeo.
  - **Nada mais em baixo.**
  - Nos vídeos Part 1, os últimos 2,2 s têm um ecrã escuro com "FOLLOW FOR / PART 2 / @themicdrop.tv". Numa série de 3, a Part 2 leva "PART 3".

### 2.7 Capas (26/11)
- O utilizador mostrou como exemplo a página **ComedyDynamics**: capas com o nome do comediante em letra manuscrita e um título em maiúsculas grossas.
- Quer capas próprias.
- Fizeram-se 6 opções de letra (A–F):

| Opção | Nome | Título |
|---|---|---|
| A | Permanent Marker | Anton |
| B | Kaushan Script | Bebas Neue |
| C | chip amarelo | Archivo Black |
| D | Marker | Bangers |
| E | chip | Luckiest Guy |
| F | — | só título em Anton gigante |

- O utilizador gostou da A para stand-up e da E para podcasts. Depois perguntou se podia ser tudo igual.
- **[DECISÃO]** **Estilo A para TUDO.** O amarelo já aparece no vídeo e a consistência na grelha é o que faz a marca.
- **Feedback seguinte:**
  - "Não quero tão close-up."
  - Numa capa a Michelle Yeoh ficou de lado, o que é mau.
  - Solução: planos médios, imagem menos ampliada com fundo desfocado, e a pessoa de frente e centrada.
- **Como pôr a capa:** o utilizador viu que a capa só se define ao publicar. **[DECISÃO]** A capa vai **metida nos primeiros 0,1 s de cada vídeo** (3 fotogramas) e ele escolhe o 1.º fotograma como capa.

### 2.8 Qualidade de imagem (26/11) [DECISÃO crítica]
- O utilizador reparou que o clip do Druski tinha má qualidade. O YouTube tinha esse vídeo em 2160p.
- Disse: "Tens de ter muito cuidado com isso sempre."
- **Causa encontrada [CONFIRMADO]:** o import gratuito do vidIQ (a única via autorizada para tirar vídeos do YouTube) escolhe a qualidade pelo tamanho do ficheiro:

| Tamanho do vídeo | Qualidade que chega |
|---|---|
| até ~8 min | 1080p |
| ~10 min | 720p |
| episódios longos (15–25 min ou mais) | 360–480p |

- Além disso, o vidIQ **guarda em cache por ID**: re-importar devolve o mesmo ficheiro. O Druski foi importado ~1 h depois de sair, quando o YouTube ainda só tinha 360p, e ficou preso nessa versão.
- **Tentativas para contornar:**
  - Links youtu.be e embed devolveram o mesmo ficheiro de 360p.
  - O link music.youtube devolveu HTTP 429.
- Ficou agendada uma nova tentativa para 27/11 às 07h30 (hora do Luxemburgo).
- **O utilizador decidiu [DECISÃO FINAL]:**
  - Não deitar fora clips de 360p. Se não houver alternativa, mandar na mesma e ele decide.
  - Não excluir o stock do Trixx, do médico e do Mark Cuban, mesmo sendo de fontes fracas.
  - Insiste em encontrar forma de ter 720p nos episódios grandes. **[LIMITAÇÃO, por resolver]**
- **Medidas aplicadas:**
  - Verificar sempre a resolução com ffprobe.
  - Não importar vídeos com menos de ~6 h desde que saíram.
  - Nos episódios longos, procurar primeiro os uploads curtos oficiais (canais de clips), que vêm em 1080p.
  - Com fontes de baixa resolução, cortar com menos zoom (cropw 1650 em vez de 1100) para não ampliar tanto.
  - Exportar com crf 16–17 em preset slow.
- **Sources fracos conhecidos:**

| Source | Qualidade |
|---|---|
| src_hotones_druski | 360p |
| src_doac_katt | 360p |
| src_drybar_trixx | 360p |
| src_theo_katt | 480p |
| src_jre_missing_scientists | 720p a 166 kbps |
| src_doac_kerr_dying | 720p fraco |
| src_doac_markcuban | 720p fraco |

### 2.9 Fontes: onde ir buscar clips (26/11) [DECISÃO]
- Mensagem mais recente do utilizador: **"Não precisas de só ir ver podcasts inteiros e tirar os melhores clips, podes ver páginas de clips também, claro, faz o melhor dos dois mundos sempre."**
- Ou seja, usar as duas coisas:
  - **Episódios inteiros**, tirando eu os melhores momentos.
  - **Páginas e canais de clips** já cortados, que trazem momentos provados e vêm em 1080p.
- Também quer:
  - **Episódios frescos**, saídos ontem ou hoje. "Frescos é bom."
  - **Antigos e memoráveis**: "o melhor dos dois mundos".
- **Não saturar [DECISÃO 26/11]:** "Não quero sobrecarregar a página com os mesmos podcasts todos os dias, só se o clip for muito bom ou se esse podcast estiver a bombar."
  - As fontes já usadas devem ser guardadas para a semana seguinte.
  - Todos os dias procuram-se fontes **novas**.

### 2.10 Estilo visual "fast-paced" (25/11)
- O utilizador gostou do clip do Mark Cuban, que era a abertura do episódio do Diary of a CEO, editada pelo próprio DOAC com palavras animadas e B-roll.
- Pediu algo "exciting, cortes rápidos, ilustrações, legendas do género".
- **Fiz uma demo (Luis Lopez, "Costco"):**
  - Palavras-chave grandes com animação "pop".
  - Emojis Noto a ilustrar o que é dito (🛒, 🥧, 🥜, 💳, 🧈…).
  - Zoom rápido na cara nas punchlines.
  - Sons de whoosh e pop.
- **[LIMITAÇÃO]** O utilizador nunca disse se aprovou a demo. Ficou como opção a testar.
- **Lição:** quando a fonte já é muito editada (as intros do DOAC), usar a imagem inteira, sem as nossas legendas por cima das deles. O nosso corte vertical cortava as animações deles e duplicava as legendas.

### 2.11 Outros problemas e soluções
| Problema | Solução |
|---|---|
| Downloads do YouTube bloqueados com "não sou um robô" | **[DECISÃO]** Não contornar. A ferramenta yt-dlp foi bloqueada pelo sistema de segurança e não deve ser usada. Usa-se o import gratuito do vidIQ. |
| Stock antigo com cortes a começar ou acabar a meio da frase (ex.: Luis "Costco", Trixx "mãe", Ice Cube, médico "Florence") | Antes de usar um clip do stock, ver o início e o fim. Se não estiverem limpos, recortar a partir do episódio original. |
| Bip demasiado baixo | Seno de 1 kHz com ganho 1.4 (cerca de −18 dB contra −23 dB da voz). |
| Ficheiros grandes da Drive e do Dropbox | Drive: `drive.usercontent.google.com/download?id=ID&export=download&confirm=t`. Dropbox: `?dl=1` (vem em zip). A rede do ambiente estava sem restrições. |
| Metricool sem dados do TikTok depois de 25/11 às 12h | Por resolver. **[SUGESTÃO]** Se continuar, pedir ao utilizador que volte a ligar o TikTok no Metricool. |
| Retenção (tempo médio, % até ao fim) não aparece no Metricool | Pedi ao utilizador para mudar para Conta Empresarial. O TikTok pediu verificação com morada e telefone, e **[DECISÃO]** disse-lhe para não preencher (dados pessoais). Fica com prints semanais do TikTok Studio, se preciso. |
| O utilizador publicou vários vídeos quase seguidos | Recomendado deixar pelo menos 1 h entre posts. |

### 2.12 Segurança e privacidade [DECISÃO — não violar]
- **Nunca usar nem pedir para usar o PC da empresa do utilizador.** Ele disse: "Não quero fazer nada lá nem podes fazer nada pelo PC da empresa." O Mic Drop fica separado de dispositivos e contas de trabalho.
- **Nunca pedir segredos (senhas, chaves) no chat.**
- **Não contornar o "não sou um robô" do YouTube**, nem usar downloaders que o façam.
- Não pôr dados pessoais do utilizador (morada, etc.) em plataformas.

---

## 3. Identidade e estilo dos clips

### 3.1 Formato técnico [CONFIRMADO]
- **Imagem e som:**
  - 1080×1920, 30 fps, H.264 (crf 16–17, preset slow), AAC a 192 kbps, 48 kHz.
  - Som normalizado para cerca de −18 LUFS.
- **Podcast ou stand-up** (`render_comedy`):
  - Fundo desfocado a encher o ecrã.
  - Recorte central do vídeo 16:9 (largura 1100 de 1920, ou 1650 para fontes de baixa resolução), ampliado para 1080 de largura.
  - Hook branco em cima.
  - Legendas palavra a palavra em Inter Display Black, maiúsculas, 3 palavras por bloco, com a palavra ativa a amarelo.
  - Bips automáticos.
- **Programas de TV com várias pessoas** (Graham Norton, Foul Play) (`render_letterbox`):
  - Imagem 16:9 inteira, sem recorte, sobre fundo preto.
  - Hook em cima e legendas por baixo do vídeo.
  - Este modo ainda não tem bips.
- **Fontes já muito editadas** (intros do DOAC): imagem inteira, sem as nossas legendas.
- **Depois, em todos os vídeos:**
  - Marca: chip amarelo e barra de progresso.
  - Capa nos primeiros 0,1 s.

### 3.2 Narrativa e tom
- **Hook no topo:**
  - Curto, factual e com curiosidade, em inglês e em minúsculas.
  - Exemplos: "Katt Williams has questions about Noah's ark", "an Amish guy sees GTA 6 for the first time", "Lorne Michaels has a guy who sweeps up his popcorn".
  - **[SUGESTÃO]** Hooks mais fortes, por exemplo "he got arrested for THIS 💀", sem esconder o contexto necessário.
- **Cada clip começa no início do tema e acaba na punchline ou na conclusão.** Retenção: entrar logo no momento forte, sem conversa morta nos primeiros 2 s, mas sem cortar o contexto necessário.
- **Humor:**
  - Comédia "de bar", celebridades, histórias de vida, crowd work, comédia britânica.
  - Palavrões e n-word são **bipados** (áudio) e mascarados nas legendas (F*CK, N*GGA, SH*T, B*TCH).
  - **Evitar** piadas cujo humor É o ataque racial ou de ódio, e política pesada.
- **Legenda do post:**
  - Inglês, uma frase com graça e emoji, e às vezes uma pergunta para puxar comentários.
  - 3–4 hashtags: nome da pessoa, programa e #comedy ou #standup ou #podcast.

### 3.3 Consistência
- O chip leva **sempre** os nomes no formato "PESSOA × PROGRAMA". Exemplos: "DRUSKI × HOT ONES", "BEN STILLER × GRAHAM NORTON", "PART 1 · ROBERT DE NIRO".
- Capas sempre no estilo A.
- Nunca 2 vídeos seguidos da mesma fonte ou convidado. No máximo ~3–4 da mesma fonte por dia, e de preferência menos (regra de não saturar).
- As partes de uma série saem no mesmo dia, em horas seguidas ou intercaladas. Exemplo: De Niro P1 às 19h e P2 às 21h.

### 3.4 O que funciona e o que não funciona (dados até 25/11)
- **Funcionou melhor (views):**
  - Música ao vivo: Zach Top a 1.186 e 933, Mumford a 625, 577 e 554, Weeknd a 568.
  - Jo Koy a 528.
  - Mas estes **não trouxeram seguidores** e são de campanhas que já não fazemos.
- **Comédia, no primeiro dia:** Katt "tomato truck" (83 s) parou nas 212–213 views; Chipotle (94 s) teve 167; Nikki Glaser e Taylor (38 s) teve 147, com 11% de likes.
- **Desde 24/11 todos os vídeos ficam nas ~150–220 views**, qualquer que seja o tipo. É um problema da conta ("grupo de teste"), não só da comédia.
- **Anúncios** (Concessions, Kitsch) tiveram views mas 0 likes. Abandonados.
- **[LIMITAÇÃO]** Não há dados dos vídeos publicados depois de 25/11 ao meio-dia, porque o Metricool parou de atualizar. A avaliação está combinada para ~2/12.

---

## 4. Workflow de produção (os "prompts" deste projeto)

### 4.1 Ferramentas
| Ferramenta | Para quê | Notas |
|---|---|---|
| **vidIQ** (conector) | Importar vídeos do YouTube (`vidiq_video_upload` com o URL → `vidiq_job_poll` → `videoUrl` → download) | **Grátis.** Créditos a 0 até 19/12, por isso pesquisas e transcrições pagas não funcionam. Limite de 299 MB, qualidade conforme o tamanho e cache por ID (ver 2.8). O TikTok e o Instagram da Mic Drop também estão ligados ao vidIQ, mas a publicação no TikTok por API dá 0 views. |
| **Metricool** (conector) | Estatísticas | Marca "Mic drop", brandId **8221540**, com o TikTok `themicdrop.tv`, o IG e o YT ligados. Métricas: posts TKPO02 (data e hora), TKPO05 (descrição), TKPO06 (duração), TKPO07 (views), TKPO08 (likes), TKPO10 (partilhas), TKPO13 (% até ao fim), TKPO15 (tempo médio), TKPO16 (For You); evolução TKEV07 (seguidores), TKEV08 (novos), TKEV09 (visitas ao perfil). As de retenção vêm vazias, provavelmente por a conta não ser empresarial. |
| **Google Drive** (conector) | Briefs das campanhas, na pasta `1f8C4wzleGFlHpAzunaXFO8umGWwamsZw` | Só relevante se as campanhas voltarem. |
| **ffmpeg + Python** (no ambiente) | Cortar, legendar, marca, capas | Scripts descritos em 4.3. |
| **faster-whisper "small"** (local) | Transcrição com tempos por palavra | Gera `<ficheiro>.words.json` com uma lista de [início, fim, palavra]. |
| **Kokoro TTS** (local) | Voz de IA (am_puck, 1.22) | Não usada no TikTok (ver 2.3). |
| **TikTok (app)** | Publicação | **Sempre à mão, pelo utilizador.** |
| **Pesquisa no YouTube** | Encontrar fontes | Scripts que leem o `ytInitialData` das páginas: lista de vídeos de um canal com views e idade, lista de Shorts, pesquisa ordenada por data. |

### 4.2 Processo recomendado para cada pacote diário
1. **Ver as stats** (Metricool) e fazer um resumo curto: os melhores, os piores e o que aprendemos.
2. **Encontrar conteúdo, combinando duas vias:**
   - **(a) Canais de clips e Shorts:** JRE Clips, @TheoVonClips, @flagrantclips, @OfficialGrahamNorton, canais oficiais. Procurar "outliers", ou seja, vídeos com muito mais views do que a média do canal em pouco tempo (ex.: o Theo "Amish reacts to GTA 6" teve 100 mil views em 15 h).
   - **(b) Episódios inteiros**, tirando os momentos.
   - Dar prioridade a coisas frescas e misturar com clássicos memoráveis.
   - **Fontes novas todos os dias.**
3. **Verificar a qualidade** com ffprobe (resolução e bitrate). Preferir 1080p ou 720p. Se for 360p e não houver alternativa, fazer e avisar o utilizador.
4. **Transcrever** e encontrar o início e o fim exatos do tema, com tempos por palavra.
5. **Renderizar** no formato certo (3.1), com bips.
6. **Pôr a marca:** chip "PESSOA × PROGRAMA", barra e, se for Part 1, o ecrã final.
7. **Fazer a capa** no estilo A (4.4), confirmar numa folha com todas as capas que a cara está centrada e de frente e que não é close-up, e metê-la no início do vídeo.
8. **Ver uma folha com fotogramas** de todos os vídeos para confirmar o enquadramento e que nada está cortado.
9. **Entregar:**
   - Ficheiros numerados por hora (`01_14h_Nome.mp4` … `10_23h_Nome.mp4`).
   - **Legendas em blocos de código separados, um por vídeo** (o utilizador copia tudo de uma vez):

     ```
     **14h · 01_14h_NOME_FICHEIRO**
     (bloco de código com a legenda)
     ```
10. **Registar:**
    - O que foi enviado e publicado.
    - Uma tabela de testes (data, clip, duração, tipo inteiro/part1/part2, fonte, tema, hora, views ao fim de 24 h).
    - As fontes e os segmentos já usados.

### 4.3 Scripts (existiam no ambiente; parâmetros para reproduzir)
- `render_comedy.py SRC WORDS.json INICIO FIM OUT "HOOK" [cropw]`: podcast ou stand-up, recorte central, legendas, bips.
  - Lista de palavras a bipar: começam por `nigg`, `fuck`, `motherf`, `fag`, `retard`, `cunt`, `bitch`, `pussy`.
  - O bip é um seno de 1000 Hz, ganho 1.4, mistura de ±0,03 s.
- `render_letterbox.py SRC WORDS.json INICIO FIM OUT "HOOK" ""`: imagem 16:9 inteira, legendas por baixo, sem bips.
- `brand.py SRC OUT "CHIP" [part1|part2]`:
  - Chip amarelo (#FFD60A, Inter ExtraBold 34 px, maiúsculas, cantos redondos) centrado em y=1445.
  - Barra de 1080×10 em y=1532: `x = -1080 + 1080*t/duração`.
  - `partN`: ecrã final nos últimos 2,2 s, preto a ~85%, com "FOLLOW FOR" (96 px, branco), "PART N+1" (150 px, amarelo) e "@themicdrop.tv" (52 px).
- `cover2.py SRC T XS OUT.jpg "NOME" "LINHA1|LINHA2" '{"name":"PermanentMarker.ttf","tf":"Anton.ttf","ts":190}'`: capa no estilo A (detalhes em 4.4).
- `addcover.sh VIDEO CAPA.jpg OUT`: mete a capa em 3 fotogramas (0,1 s) no início, com silêncio.
- `fx.py BASE EVENTS.json OUT`: estilo "fast-paced" (ver 2.10). Cada evento tem t, palavra-chave, emoji, zoom e duração. O zoom é feito com zoompan ancorado na linha das legendas (y=1360) para não as mover.
- Auxiliares:
  - `transcribe.py` (Whisper).
  - `tr_show.py` (mostra a transcrição em blocos).
  - `ph.py WORDS "frase"` (dá os tempos de uma frase).
  - `cliptext.py NOME` (mostra o início e o fim de um clip do stock).
  - `findclip.py NOME WORDS` (encontra o clip dentro do episódio original e mostra o contexto antes e depois).
  - `ytchan.py @canal`, `ytshorts.py @canal N`, `ytsearch.py termos` (pesquisa no YouTube).

### 4.4 Especificação exata da capa (estilo A) [DECISÃO]
- 1080×1920.
- **Fundo:** o fotograma escolhido, ampliado a toda a altura, com desfoque gaussiano de 40 e escurecido ~43%.
- **Por cima:** o mesmo fotograma a ~72% da altura (ou 62% se for close-up), recortado a 1080 de largura e centrado na cara (deslocação horizontal XS de −1 a 1), colado em y≈110 (ou 200).
- **Gradiente preto** a partir de y≈800 até ~92% de opacidade em baixo.
- **Texto rodado 4°:**
  - Nome em **Permanent Marker**, branco, ~115 px, com contorno preto de 6.
  - Título em **Anton** maiúsculo, ~190 px (encolhe para caber em 960 px), contorno preto de 8, em 2 linhas: a 1.ª branca, a **última amarela** (#FFD60A).
  - Traço amarelo de 600×16 px por baixo.
- **Selo "🎤 MIC DROP"** pequeno, escuro, no canto superior direito (y=300).
- **Regras:**
  - Plano médio, não close-up.
  - Pessoa de frente e centrada.
  - Ver sempre a folha com todas as capas antes de enviar.

### 4.5 O que falhou e porquê
- **Publicar no TikTok por API:** 0 views. Por isso publica-se à mão.
- **Voz de IA no TikTok:** o utilizador prefere clips simples.
- **Chip por cima do título:** demasiado carregado em cima.
- **Capas muito ampliadas ou com a pessoa de lado:** o utilizador não gostou.
- **Clips curtos e "lineares" por regra:** o utilizador quer a duração decidida pelo momento.
- **Recorte vertical de fontes já editadas (DOAC):** corta as animações e duplica as legendas.
- **Importar episódios acabados de sair:** ficam presos em 360p por causa da cache do vidIQ.
- **Clips do stock com cortes a meio da frase:** violam a regra de ouro.

---

## 5. Pessoas, fontes e referências (o equivalente a "personagens")

> Não há personagens fictícias nem identidade facial a preservar com IA. As "personagens" são pessoas reais que aparecem nos clips.
> Regras de representação:
> - Escrever bem os nomes no chip e na capa.
> - Não atribuir frases a quem não as disse (ex.: na capa do JRE o convidado não é o Joe Rogan; usar "Joe Rogan Experience").
> - Pôr a pessoa certa na capa: quem conta a história, de frente.

### 5.1 Fontes já usadas e qualidade do ficheiro
| Fonte (programa) | Pessoas | Ficheiro original | Qualidade |
|---|---|---|---|
| Theo Von (This Past Weekend) | Katt Williams | src_theo_katt | 480p (fraco) |
| Theo Von | "Amish guy" (o rapaz amish) | src_theo_amish_gta6 (YT B1nxy0pLILo) | 1080p |
| Diary of a CEO | Katt Williams | src_doac_katt | 360p |
| Diary of a CEO | médico Christopher Kerr (sobre a morte) | src_doac_kerr_dying | 720p fraco |
| Diary of a CEO | Mark Cuban | src_doac_markcuban | 720p fraco |
| JRE | Shane Gillis (SNL) | src_jre_shane_snl | 1080p |
| JRE | Sam Tallent (Kill Tony) | src_jre_samtallent_killtony | 1080p |
| JRE Clips | "Missing scientists" (Joshua LeBlanc) | src_jre_missing_scientists | 720p a 166 kbps (fraco) |
| Hot Ones | Nikki Glaser e Ali Wong | src_hotones_nikki_ali | 1080p |
| Hot Ones | **Druski** (episódio de 26/11, YT to0TGO3L0wA) | src_hotones_druski | **360p** |
| Club Shay Shay | Ice Cube e Mike Epps (Katt, Red Lobster) | src_shay_icecube_katt / _redlobster / src_shay_mikeepps | 1080p |
| Druski (canal) | Alabama / Coulda Been Records | src_druski_alabama | 720p ok |
| Janelle James (podcast "slice") | Janelle James | src_janelle_slice | 1080p |
| Don't Tell Comedy | Gary Simons, Luis Lopez, Lucas Connolly | src_dtc_* | 1080p |
| Dry Bar | Trixx | src_drybar_trixx | 360p |
| Graham Norton (@OfficialGrahamNorton) | De Niro (dieta, YT paqf1mkwMzY), Ben Stiller e De Niro (Zilx_-ftH0Y), Michelle Yeoh (GPlpCkxyDRI) | src_gn_* | 1080p |
| Foul Play (Bleacher Report) | Anthony Davis e Floyd Mayweather pregam uma partida ao Ty Lue (LAe2-I3SfFI); AD e Malik Jackson (Ox4Yr-aoy7U) | src_foulplay_* | 720p ~1 Mbps |
| Flagrant (@flagrantclips) | Bobby Lee responde aos rumores (Tamara / H3, BmBKZ7UNeuI) | src_flagrant_bobbylee | 1080p |
| Jimmy Carr (canal) | Newcastle (Zj8VtU1XyIY) | src_jimmycarr_newcastle | 1080p |
| Michael McIntyre | "Silent Letter Day" (sOUqHr9tcVY) | src_mcintyre_silentletter | 1080p |
| Flagrant | Peter Santenello | src_flagrant_santenello | 720p fraco (não usado) |
| Don't Tell Comedy | Ashley Monique | src_dtc_ashleymonique | 720p fraco (não usado) |

### 5.2 Fontes a explorar (lista combinada) [DECISÃO + SUGESTÃO]
- **Podcasts:** JRE / JRE Clips, Diary of a CEO (clips), Theo Von / @TheoVonClips, Shawn Ryan Show, Flagrant, Club Shay Shay, Impaulsive, Call Her Daddy, SmartLess, Armchair Expert, Modern Wisdom, Lex Fridman, High Performance, Kill Tony.
- **Hot Ones (@FirstWeFeast):** os episódios são longos, por isso vêm em baixa qualidade.
- **Foul Play:** pesquisa "foul play anthony davis".
- **Reino Unido e Irlanda:** Graham Norton, Would I Lie To You, Taskmaster, 8 Out of 10 Cats, Jimmy Carr, Michael McIntyre, Romesh Ranganathan, Rob Beckett, Big Narstie, Sidemen, Tommy Tiernan, Dylan Moran, Live at the Apollo, Off Menu, Parenting Hell.
- **Stand-up:** Netflix Is A Joke, Don't Tell Comedy, Dry Bar, Comedy Central, ComedyDynamics.

---

## 6. Estado atual do projeto (26/11, noite)

### 6.1 Concluído
- **Pacote de 26/11** enviado e publicado pelo utilizador:

| Hora | Clip |
|---|---|
| 14h | Janelle "bombed" |
| 15h | Cuban "IA é uma bolha" (v2, imagem inteira) |
| 16h | Druski "caretaker" |
| 17h | médico, "o criminoso" |
| 18h | Luis Lopez "Costco" (versão corrigida ou demo visual) |
| 19h | Lucas "metro de NY", Part 1 |
| 20h | Nikki Glaser e o Gronk |
| 21h | Lucas, Part 2 |
| 22h | Shane Gillis "ataque cardíaco" |
| 23h | Tallent "Tony cake" |

  - O utilizador também já publicou o **Druski "last wing"** (360p).
- **Pacote de 27/11 (sexta) enviado**, pasta `tiktok_2026-11-27_final`, vídeos já com capa:

| Hora | Ficheiro | Legenda |
|---|---|---|
| 14h | 01_14h_JimmyCarr_Newcastle | `Jimmy Carr vs Newcastle 💀 #jimmycarr #standup #newcastle` |
| 15h | 02_15h_Stiller_DeNiro | `imagine laughing in Robert De Niro's face 💀 #benstiller #deniro #grahamnorton` |
| 16h | 03_16h_Druski_laptop (360p) | `Druski edited his first videos on his sister's school laptop 😭 #druski #hotones #comedy` |
| 17h | 04_17h_Amish_ID | `he didn't even have an ID 😭 #theovon #amish #podcast` |
| 18h | 05_18h_BobbyLee_rumores | `Bobby Lee finally tells the real story 👀 #bobbylee #flagrant #podcast` |
| 19h | 06_19h_DeNiro_PART1 | `Robert De Niro's weirdest meal 😳 part 2 at 9pm #deniro #grahamnorton` |
| 20h | 07_20h_Druski_Lorne (360p) | `Lorne Michaels has a guy just for his popcorn 🍿💀 #druski #snl #hotones` |
| 21h | 08_21h_DeNiro_PART2 | `part 2: what De Niro actually ate in Bangkok 🪳 #deniro #grahamnorton` |
| 22h | 09_22h_Amish_GTA6 | `an Amish guy sees GTA 6 for the first time 😭 #gta6 #theovon #amish` |
| 23h | 10_23h_MichelleYeoh_fugu | `Michelle Yeoh is diabolical 😭 #michelleyeoh #grahamnorton #fugu` |

- **Marca, capas e regras** fechadas (ver secções 2 a 4).
- **Metricool** ligado à Mic Drop.

### 6.2 Já cortado, ainda não enviado (fim de semana, 28 e 29/11)
- Michael McIntyre "Silent Letter Day":
  - Part 1 (0–92,4 s): "Michael McIntyre vs silent letters".
  - Part 2 (92,4–275 s): "Part 2: Silent Letter Day".
  - 1080p, britânico.
- Druski no Hot Ones, LA (360p):
  - Part 1 (621–670,8 s): "Druski snapped at Sean Evans".
  - Part 2 (670,8–758 s): "Part 2: why Druski left LA" (inclui ser gozado no autocarro em Atlanta).
- Foul Play com o Ty Lue, 3 partes (720p):
  - P1, 0–121,7 s: o plano com o Floyd.
  - P2, 305,2–447 s: o grelhador explode.
  - P3, 447,1–601,4 s: a discussão e a revelação.
- Foul Play com o Malik Jackson, 3 partes:
  - P1, 0–81,4 s: um programa de culinária infantil falso.
  - P2, 409,5–509,7 s: a sopa "faz mal" a uma pessoa da equipa.
  - P3, 509,7–583,4 s: a revelação.
- Outros momentos disponíveis do Druski no Hot Ones: Steve Harvey (953,5–1041,5 s) e Emma Stone (205–234 s).

### 6.3 Guardados para a próxima semana (já com marca)
- Ice Cube "sabia que o Katt ia rebentar".
- Ali Wong "nunca viu o Shrek".
- Janelle James e David Cross.
- Sam Tallent "primeiro set numa arena".

### 6.4 Stock
- ~100 clips de crescimento (`growth_out`), parte deles já publicados.
- Muitos têm **cortes a meio da frase**: é preciso confirmar e recortar antes de usar.
- O utilizador quer que o stock de fontes fracas (Katt, Trixx, médico, Cuban) **seja enviado na mesma** para ele decidir.

### 6.5 Por fazer e prioridades
1. **Pacote de 28/11 (sábado):** 10 clips com séries do fim de semana e fontes novas, com capa e legendas em blocos.
2. **Druski em HD:** a nova tentativa estava agendada para 27/11 às 07h30. Se resultar, refazer os clips do Druski em HD. **[LIMITAÇÃO]** Não sei o resultado.
3. **Encontrar forma de ter 720p nos episódios longos.** O utilizador insiste ("tu consegues"). **[POR RESOLVER]** Ideias, nenhuma confirmada:
   - Usar os Shorts e os clips oficiais.
   - Esperar mais de 6 h depois de o vídeo sair e importar logo à primeira, antes de ficar em cache.
   - Importar pelo vidIQ links de Instagram ou TikTok das contas oficiais (o vidIQ diz que aceita, mas não foi testado).
   - O utilizador arranjar ele próprio o ficheiro HD e partilhá-lo pela Drive (o vidIQ aceita ficheiros até 4000 MB, ou importa da Drive). **Nunca** pelo PC da empresa.
4. **Avaliação da semana por volta de 2/12:** quais as fontes, temas e durações que dão mais views. Preencher a coluna "views 24h" na tabela de testes.
5. **Metricool parado:** pedir ao utilizador para voltar a ligar o TikTok se continuar sem dados.
6. **Top 5** com clips de vários episódios. **[SUGESTÃO]** Ainda não foi feito.
7. **Estilo "fast-paced":** à espera da opinião do utilizador sobre a demo.
8. **Instagram:** à espera da revisão. Perguntar de vez em quando.
9. **Bips no modo letterbox:** ainda não existem e devem ser acrescentados.

### 6.6 Problemas por resolver
- Conta presa em ~150–220 views por vídeo desde 24/11.
- Qualidade dos episódios longos.
- Sem dados de retenção (a conta não é empresarial e a verificação foi recusada).
- Revisão do Instagram pendente.

---

## 7. Estratégia da página TikTok

### 7.1 Branding (fechado)
- **Nome:** Mic Drop · `@themicdrop.tv`.
- **Bio:** "funniest podcast & stand-up moments daily 🎤😂 follow for more".
- **Cor:** amarelo #FFD60A.
- **Marca nos vídeos:** chip "PESSOA × PROGRAMA", barra de progresso e ecrã "FOLLOW FOR PART N" nas séries.
- **Capas:** estilo A em todos os vídeos.

### 7.2 Perfil [SUGESTÕES já dadas ao utilizador]
- Fixar os 3 melhores vídeos de comédia.
- Manter uma grelha coerente com as capas.
- **[SUGESTÃO]** Usar as Playlists do TikTok para as séries.

### 7.3 Publicação [DECISÃO]
- **10 vídeos por dia**, de hora a hora, das 14h às 23h (hora do Luxemburgo). Os mais fortes vão para as 21h–23h, porque o pico do público é entre as 00h e a 01h.
- Deixar pelo menos 1 h entre posts. Nunca 2 vídeos seguidos da mesma fonte.
- O pacote é entregue **na véspera**. A tarefa diária corria às 09h17 e preparava o pacote do dia seguinte.
- O utilizador publica à mão e escolhe o 1.º fotograma como capa.

### 7.4 Formatos a testar
- Clips inteiros com a duração natural (20–120 s).
- Séries Part 1/2/3.
- Clip de 1 min dividido em 2×30 s, ou de 90 s em 2×45 s.
- **Top 5** com vários episódios.
- Estilo "fast-paced" com ilustrações.
- Conteúdo fresco contra conteúdo clássico.

### 7.5 Views, retenção, seguidores e engagement
- **Retenção:** o 1.º segundo tem de prender, com um hook forte e a entrar logo no momento, sem cortar o contexto. A barra de progresso ajuda.
- **Engagement:** o utilizador escreve o 1.º comentário com uma pergunta e responde a todos na 1.ª hora. Comentar com graça em vídeos grandes do nicho (Theo Von, Druski, Hot Ones, Club Shay Shay).
- **Seguidores:** as séries ("FOLLOW FOR PART 2"), um nicho claro e as capas consistentes.
- Não apagar nem republicar vídeos fracos.
- Sem follow-for-follow e sem comprar seguidores.

### 7.6 Ideias recorrentes [SUGESTÃO]
- Top 5 semanais, por exemplo "Top 5 Hot Ones meltdowns" ou "Top 5 Graham Norton stories".
- Séries de partidas (Foul Play).
- Comédia britânica ao fim do dia.
- "Fresh this week": um ou dois clips de episódios saídos nesse dia ou no anterior.

---

## 8. Preferências e instruções para o ChatGPT

### 8.1 Como o utilizador gosta de trabalhar
- **Escreve em português de Portugal, de forma informal** ("bro", frases rápidas). Responder em **português de Portugal**, curto e direto.
- Quer **recomendações claras** ("diz-me tu qual é o melhor") com uma justificação curta, mas é ele quem decide o gosto. Mostrar opções visuais (2–6) quando se trata de estética.
- **Confia** no assistente ("confio em ti"), mas corrige depressa quando algo não está como quer. Quando corrige, **aplicar exatamente a correção**.
- Não quer "overthinking". Prefere testar e avaliar ao fim de uma semana.
- **Entrega:**
  - Pacote com ficheiros numerados por hora.
  - Legendas **sempre em blocos de código separados, um por vídeo** (copiar tudo de uma vez).
  - Lista por ordem.
  - Capas já metidas no vídeo.
- Quer **qualidade de imagem máxima** e reage mal a clips desfocados.
- Quer **variedade**: não repetir os mesmos podcasts todos os dias.

### 8.2 Erros que não podem voltar a acontecer
1. Clips que começam ou acabam a meio de uma frase ou de um tema.
2. Clips em baixa qualidade sem avisar, ou usar uma fonte fraca sem ver a resolução.
3. Repetir as mesmas fontes todos os dias (saturar).
4. Capas muito ampliadas, com a pessoa de lado ou com a pessoa errada.
5. Legendas fora de blocos de código (o utilizador não consegue copiar).
6. Deixar de fora momentos engraçados por causa de palavrões (bipa-se).
7. Excluir conteúdo por conta própria (ex.: deixar de fora o stock fraco) quando o utilizador quer decidir.
8. Usar ou sugerir o PC da empresa do utilizador. Pedir segredos no chat. Contornar o "não sou um robô" do YouTube.
9. Voltar a meter campanhas, Zach Top ou voz de IA no TikTok sem o utilizador pedir.
10. Publicar no Instagram antes de a revisão estar resolvida.

### 8.3 Regras de colaboração
- **Não alterar decisões nem especificações já fechadas** (marca, capas, regra de ouro, horários, formato de entrega) sem autorização.
- **Distinguir sempre** sugestões de decisões confirmadas.
- Quando o utilizador pede uma alteração, **mudar apenas o que foi pedido** e manter tudo o resto.
- As últimas decisões substituem as anteriores. Exemplos: "é tudo relativo à piada" substitui "clips curtos"; "estilo A para tudo" substitui "A para stand-up e E para podcasts"; "manda na mesma em 360p" substitui "deixar de fora as fontes fracas".

---

## 9. Materiais importantes

### 9.1 Instrução diária completa (a "prompt mestra" do projeto)
Esta é a instrução da tarefa diária, tal como estava ativa a 26/11 à noite. O utilizador, entretanto, acrescentou que se devem usar **também** os canais de clips e não só os episódios inteiros ("o melhor dos dois mundos"). Preservada na íntegra:

```
Ronda diária de clips (Mic Drop). LÊ PRIMEIRO scratchpad/Relatorio_Clipping_MicDrop_Clipadoo.md.
🎥 QUALIDADE (user 26/11): ver sempre resolução com ffprobe. Preferir 1080p/720p. O import do vidIQ escolhe a qualidade pelo tamanho do ficheiro: vídeos até ~8 min vêm em 1080p; ~10 min em 720p; episódios longos (15-25 min+) caem para 360-480p; e guarda em cache por ID (re-importar dá o mesmo). Para episódios longos procurar SEMPRE primeiro versões curtas oficiais (canais de clips: JRE Clips, @TheoVonClips, @flagrantclips, Club Shay Shay clips, Shorts oficiais, @OfficialGrahamNorton). Não importar vídeos com <6h (o YouTube ainda só tem 360p). MAS o user decidiu: NÃO deitar fora conteúdo bom por ser 360p — se não houver alternativa, fazer na mesma e avisar que é 360p; o user decide se publica. Com sources de baixa resolução usar render_comedy.py com 7.º argumento cropw=1650 (menos zoom = menos desfocado). Stock de sources fracos (katt_*, kattdoac_*, trixx_* 360p, kerr_* médico, cuban_* Mark Cuban) PODE ser enviado — o user decide. Encodes crf 16-17 slow.
⏰ CALENDÁRIO: em cada ronda da manhã: (1) resumo curto das stats, (2) preparar e enviar o pacote de 10 clips do DIA SEGUINTE (o user posta de hora a hora das 14h às 23h). Já enviados: tiktok_2026-11-26/ e tiktok_2026-11-27_final/ (Jimmy Carr, Stiller GN, Druski laptop, Amish ID, Bobby Lee Flagrant, De Niro P1, Druski Lorne, De Niro P2, Amish GTA6, Michelle Yeoh). FIM DE SEMANA (28/29) já cortado em md/recut/: Michael McIntyre "Silent Letter Day" P1/P2 (mcintyre_p1/p2, 1080p, UK), Druski Hot Ones LA P1/P2 (dr_la_p1/p2, 360p cropw 1650), Foul Play Ty Lue P1/P2/P3 (fp_tylue_*) e Malik P1/P2/P3 (fp_malik_*) 720p. PRÓXIMA SEMANA (guardados, já com marca, em tiktok_proxsemana/ + capas em tiktok_2026-11-27/: Ice Cube Katt, Ali Wong Shrek, Janelle David Cross, Sam Tallent arena) — usar só a partir de 30/11.
NÃO SATURAR (user 26/11): não repetir os mesmos podcasts/programas todos os dias. Já muito usados: Graham Norton, Theo Von, Hot Ones, Club Shay Shay, JRE, Janelle, Don't Tell Comedy. Só repetir uma fonte no dia seguinte se o clip for MUITO bom ou se esse podcast estiver a bombar. Procurar fontes NOVAS todos os dias (Flagrant, Jimmy Carr, Michael McIntyre, Sidemen, Big Narstie, 8 Out of 10 Cats, Taskmaster, Would I Lie To You, Shawn Ryan, Impaulsive, Call Her Daddy, SmartLess, Netflix Is A Joke, Kill Tony, Dry Bar, Comedy Central, Rob Beckett, Romesh, Off Menu, etc.).
ENTREGA: (a) legendas em blocos de código separados, um por vídeo, por ordem: "**14h · NOME_FICHEIRO**" + bloco ```. (b) CAPA estilo A, METIDA NO INÍCIO DE CADA VÍDEO: python3 tools/cover2.py SRC T XS OUT_CAPA.jpg "NOME" "LINHA1|LINHA2" '{"name":"PermanentMarker.ttf","tf":"Anton.ttf","ts":190}' (planos médios; "z":0.62,"y0":200 se close-up; XS centra a cara — confirmar a cara centrada numa folha antes de enviar) → tools/addcover.sh VIDEO CAPA.jpg OUT → enviar a pasta tiktok_AAAA-MM-DD_final/.
CONTEÚDO: momentos BONS e VIRAIS — comédia E conversas interessantes; o user quer que eu vá aos episódios inteiros e tire os clips eu próprio. Episódios frescos são ótimos. Pelo menos 4-6 dos 10 diários NOVOS.
MÉTODO: tools/ytchan.py @canal, tools/ytshorts.py @canal 30, tools/ytsearch.py "termos" → vidiq_video_upload (YouTube url, grátis) → vidiq_job_poll → curl → md/growth/src_X.mp4 → ffprobe → tools/transcribe.py → tools/tr_show.py / tools/ph.py WORDS "frase" → render.
STOCK ANTIGO tem cortes a meio da frase: tools/cliptext.py NOME; se não limpo, tools/findclip.py NOME md/growth/src_X.words.json e re-render. Mapa: katt_*→src_theo_katt, kattdoac_*→src_doac_katt, kerr_*→src_doac_kerr_dying, cuban_*→src_doac_markcuban, trixx_*→src_drybar_trixx, shane_*→src_jre_shane_snl, janelle_*→src_janelle_slice, icecube_*→src_shay_icecube_katt/_redlobster, epps_*→src_shay_mikeepps, hotones_*→src_hotones_nikki_ali, druski_*→src_druski_alabama, tallent_*→src_jre_samtallent_killtony, gary_*→src_dtc_garysimons, luis_*→src_dtc_luislopez, lucas_*→src_dtc_lucasconnolly.
STATS: Metricool brandId 8221540 (getAnalyticsDataByMetrics; TKPO02,05,06,07,08,10,13,15,16 e TKEV07,08,09). Se continuar sem dados depois de 25/11, dizer ao user em 1 linha e sugerir reconectar o TikTok no Metricool. Preencher "views 24h" em md/testes.txt. Avaliar padrão ~2/12.
DURAÇÃO depende do momento; histórias longas → partes (P1/P2 no mesmo dia, horas seguidas ou intercaladas). REGRA DE OURO: NUNCA cortar piada/conversa a meio.
ESTILO VISUAL (demo Luis 25/11, sem resposta): tools/fx.py.
FORMATOS: render_comedy.py (crop + bips; cropw opcional); render_letterbox.py SRC WORDS A B OUT "HOOK" "" (TV/produções); intros DOAC → imagem inteira.
DECISÕES: CAMPANHAS EM PAUSA; TikTok só comédia + podcasts; 10 posts/dia 14h-23h; público UK 62%, IE 15%, 18-34. MARCA: tools/brand.py SRC OUT "CHIP" [part1|part2].
⚠️ IG EM PAUSA. ⚠️ vidIQ sem créditos até 19/12 (upload YouTube grátis). NUNCA yt-dlp nem contornar o "not a bot". NUNCA usar nem pedir o PC da empresa do user.
REGISTOS: md/growth_posted.txt, md/testes.txt, md/growth/usados.txt. Mensagem curta; perguntar pelo IG de vez em quando.
```

**Atualização mais recente (26/11, depois desta instrução) [DECISÃO]:** "Não precisas de só ir ver podcasts inteiros… podes ver páginas de clips também, claro, faz o melhor dos dois mundos sempre." Este ponto substitui a frase "o user quer que eu vá aos episódios inteiros" da instrução acima.

### 9.2 Tabela de testes (para preencher as views de 24 h)
```
data | clip | duração | tipo | fonte | tema | hora | views 24h
26/11 | janelle_bombed | 26s | inteiro | Janelle James | stand-up história | 14h |
26/11 | cuban_aibubble | 36s | inteiro | DOAC | interessante/negócio | 15h |
26/11 | druski_caretaker | 66s | inteiro | Druski | comédia | 16h |
26/11 | kerr_daughter | 35s | inteiro | DOAC médico | emocional | 17h |
26/11 | luis_costco | 50-66s | inteiro | Don't Tell Comedy | stand-up | 18h |
26/11 | lucas_subway P1 | 74s | part1 | Don't Tell Comedy | stand-up história | 19h |
26/11 | hotones_gronk | 32s | inteiro | Hot Ones | celebridades | 20h |
26/11 | lucas_subway P2 | 44s | part2 | Don't Tell Comedy | stand-up história | 21h |
26/11 | shane_heartattack | 20s | inteiro | JRE | comédia | 22h |
26/11 | tallent_tonycake | 46s | inteiro | JRE/Kill Tony | comédia | 23h |
26/11 | dr_lastwing | 84s | inteiro | Hot Ones Druski (360p) | comédia | publicado à noite |
27/11 | jimmycarr_newcastle | 85s | inteiro | Jimmy Carr | stand-up UK | 14h |
27/11 | gn_stiller | 66s | inteiro | Graham Norton | celebridades UK | 15h |
27/11 | dr_laptop (360p) | 46s | inteiro | Hot Ones Druski | celebridades | 16h |
27/11 | theo_amish_fly | 80s | inteiro | Theo Von | comédia | 17h |
27/11 | bobbylee | 116s | inteiro | Flagrant | celebridades/polémica | 18h |
27/11 | gn_deniro P1 | 71s | part1 | Graham Norton | celebridades UK | 19h |
27/11 | dr_lorne (360p) | 56s | inteiro | Hot Ones Druski | celebridades | 20h |
27/11 | gn_deniro P2 | 70s | part2 | Graham Norton | celebridades UK | 21h |
27/11 | theo_amish_gta | 89s | inteiro | Theo Von | comédia | 22h |
27/11 | gn_yeoh | 95s | inteiro | Graham Norton | celebridades UK | 23h |
```

### 9.3 Segmentos já usados (para não repetir)
- `gn_deniro_diet` 0–141,6 (P1 0–71,2 | P2 71,2–141,6) · `gn_stiller` 0–66 · `gn_yeoh` 0–95
- `theo_amish_gta6` 37,5–117,1 e 268–356,9
- `jre_missing_scientists` 536,7–610,5
- `hotones_druski` 234,2–290,7 (Lorne), 338,6–385 (laptop), 621–670,8–758 (LA P1/P2), 1081,6–1165,1 (last wing)
- `foulplay_tylue` 0–121,7, 305,2–447 e 447,1–601,4 · `foulplay_malik` 0–81,4, 409,5–509,7 e 509,7–583,4
- `flagrant_bobbylee` 283–398,8 · `jimmycarr_newcastle` 0–84,6 · `mcintyre_silentletter` 0–92,4 e 92,4–275
- `janelle_slice` 294,3–328,4 (David Cross) · `jre_samtallent_killtony` 595–646 (arena) · `drybar_trixx` 639,9–689,8 (mãe) · `shay_icecube_katt` 387,4–430,1
- **[LIMITAÇÃO]** Os segmentos dos ~100 clips do stock de 23–24/11 estavam num registo próprio dentro do ambiente, que não está aqui.

### 9.4 Identificadores úteis
- **Metricool:** brandId `8221540` (marca "Mic drop": TikTok themicdrop.tv, IG themicdrop.tv, YT UCfCZOmp2GyvBBo8QDNWDmpQ).
- **vidIQ:** TikTok "Mic Drop" ligado (platformAccountId `_000amAzMfh5jIEEEHYE6QhxQEtspyT8eJZE`), IG `40181475868164128` (@themicdrop.tv), YT `UCfCZOmp2GyvBBo8QDNWDmpQ` (@themicdrop_tv).
- **Google Drive:** pasta dos briefs das campanhas `1f8C4wzleGFlHpAzunaXFO8umGWwamsZw`.
- **Fontes de letra:**
  - Inter ExtraBold e Bold para o chip e o selo.
  - Inter Display Black para as legendas e o hook.
  - Permanent Marker e Anton (Google Fonts) para as capas.
  - Emojis: Noto Emoji em PNG de 512 px (googlefonts/noto-emoji v2.047).
- **Cor da marca:** `#FFD60A`. Palavra ativa nas legendas: amarelo em ASS `&H00E5FF&` (≈ #FFE500).

### 9.5 Links de vídeos-fonte recentes (YouTube)
- Hot Ones, Druski: `to0TGO3L0wA`
- Foul Play, Ty Lue e Mayweather: `LAe2-I3SfFI` · Malik Jackson: `Ox4Yr-aoy7U`
- Theo Von, Amish e GTA 6: `B1nxy0pLILo`
- Graham Norton: `paqf1mkwMzY` (De Niro), `Zilx_-ftH0Y` (Stiller), `GPlpCkxyDRI` (Yeoh)
- JRE Clips, cientistas desaparecidos: `zPAyvYCl5jA`
- Flagrant, Bobby Lee: `BmBKZ7UNeuI` · Peter Santenello: `rsBqe1Jzn1g`
- Jimmy Carr, Newcastle: `Zj8VtU1XyIY` · Michael McIntyre, Silent Letter Day: `sOUqHr9tcVY`
- Don't Tell Comedy, Ashley Monique: `2CmRK88vIHk`

---

## 10. Verificação final: dá para continuar sem começar do zero?
- ✅ Conceito, público, objetivos e decisões finais (campanhas em pausa, só comédia, 10 posts por dia das 14h às 23h).
- ✅ Regras de conteúdo (regra de ouro, duração, bips, não saturar, fontes novas, os dois mundos).
- ✅ Especificações completas da marca, das capas e do formato de entrega.
- ✅ O que já foi enviado, o que está cortado para o fim de semana e o que está guardado.
- ✅ Problemas abertos e próximos passos.
- ⚠️ **O que não vem com o documento [LIMITAÇÃO]:**
  - Os ficheiros de vídeo, os scripts e as transcrições, que ficaram no ambiente do Claude.
  - O resultado da nova tentativa do Druski em HD.
  - As views dos vídeos depois de 25/11.
  - A resposta do utilizador sobre a demo "fast-paced".
  - O resultado da revisão do Instagram.

  Quem continuar deve perguntar ao utilizador estes pontos, ou recriar as ferramentas a partir das especificações das secções 3 e 4.
