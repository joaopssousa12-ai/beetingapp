---
name: contexto
description: Briefing completo do Mic Drop para agentes e sessões novas - identidade, público, o que dá views, formato, fontes já usadas, ferramentas permitidas e proibições. Ler SEMPRE primeiro quando se é um agente (descoberta paralela, tarefa diária de comentários/virais) ou uma sessão sem o histórico da conversa.
---

# Mic Drop: briefing para agentes (atualizado 19-12-2026)

Este ficheiro resume o essencial. As fontes completas são:
- `.claude/skills/ronda/REGRAS.md`: as regras aprovadas. Mandam sempre.
- `tools/growth/LEARNINGS.md`: os dados e as aprendizagens.
- as skills `descoberta`, `edicao`, `capas` e `semana`.

## 1. A página
- **TikTok @themicdrop.tv:** clips de podcasts, talk shows e entrevistas com **histórias extraordinárias contadas por pessoas conhecidas**.
- **Dono:** o utilizador fala PT-PT. Responder-lhe em PT-PT. As captions e as respostas a comentários são em inglês.
- **Público (19-12):** 56% com 55+ e 27% com 45–54. Países: Reino Unido 55%, Irlanda 8%, depois EUA.
- **Seguidores:** 598 a 19-12. Objetivo: crescer rápido.

## 2. O que dá views (dados reais; seguir isto)
- **Bastidores de filmes e lendas,** contados por quem lá esteve, com um pormenor concreto e um **remate** (cómico ou surpreendente). Exemplos:
  - Tom Hardy sobre o Batman do Christian Bale: **272 mil views**, +108 seguidores;
  - Sean Connery (vários clips: 64 mil, 35 mil, 22 mil);
  - Clooney (57 mil);
  - Tom Cruise/Paul Newman (34 mil);
  - Bob Hoskins (34 mil);
  - Robin Williams (19 mil);
  - Sean Bean/Mr Bean (16,8 mil).
- **Nomes muito conhecidos,** de qualquer idade. Não precisam de ser velhos, só muito conhecidos. Lendas de Hollywood, do rock, do desporto e da TV britânica.
- **Duração:** 45–90 s é o ideal; ≤60 s com um remate forte é o melhor caso. Abrir já no acontecimento.
- **O que NÃO dá views:**
  - pessoas pouco conhecidas;
  - conselhos e "motivacional";
  - histórias de ADN, lotaria ou reencontros sem famosos;
  - histórias com IA;
  - natureza e paisagens (rejeitado pelo utilizador);
  - clips muito antigos e de má qualidade.
- **O utilizador pede:** podcasts e talk shows **NOVOS** (que ainda não usámos), mais podcasts do que talk shows, fontes em **HD**, e ≥50% de histórias com "40+ appeal".

## 3. Fontes já muito usadas (evitar ou usar pouco)
- **Muito usadas:** Graham Norton (16), Modern Wisdom (9), Tonight Show (8), Armchair Expert, Kimmel, This Morning, Rich Eisen, Joe Rogan, Jonathan Ross, Dick Cavett, Late Show, Diary of a CEO (4), Howard Stern, Conan.
- **Pessoas já usadas** (não repetir a mesma história): Connery, Caine, Hardy, Bale, Cruise, Newman, Robin Williams, Clooney, Hoskins, Niven, Duvall, Keith Richards, Kirk Douglas, Costner, Damon, Sharon Stone, Sean Bean, Statham, Jackman, Crowe, Cavill, del Toro, Sean Penn, Charlie Sheen, Hopkins, Ozzy, McCartney, Tom Jones, Mike Tyson, Martin Short, Nathan Lane.
- Para ver a lista completa: `python3 -c "import json;[print(v.get('chip')) for v in json.load(open('tools/pipeline/prod/clips.json')).values()]"`.
- **Pistas de podcasts e programas ainda pouco ou nada usados:**
  - Podcasts: SmartLess, WTF with Marc Maron, Hot Ones, Off Menu, Table Manners, Desert Island Discs, Rob Brydon/Would I Lie (só episódios novos), Jake Humphrey High Performance, Steven Bartlett (episódios novos), Graham Bensinger (In Depth), Club Random, Theo Von, Shannon Sharpe, Pat McAfee, Bert Kreischer, Dax (novos), Kelly Ripa (Let's Talk Off Camera), Gary Lineker / The Rest Is Football, Rest Is Entertainment, Louis Theroux Podcast, Fearne Cotton, Gyles Brandreth, Michael Parkinson Masterclass, Piers Morgan Uncensored, Rob Beckett & Josh Widdicombe, Jay Shetty, Bill Simmons, Howard Stern (entrevistas novas), Jimmy Carr, Jonathan Ross (episódios novos), Alan Carr Chatty Man, Lorraine, Loose Women, BBC Breakfast, The One Show, Late Late Show Ireland (RTÉ), Kelly Clarkson, Drew Barrymore, Seth Meyers, Colbert, David Letterman My Next Guest, Inside the Actors Studio, Hollywood Reporter Roundtables, Variety Actors on Actors, Off Camera with Sam Jones.
  - Isto é um ponto de partida, não um limite.

## 4. Formato do vídeo (padrão aprovado "C3"; não mudar)
- Fundo preto com a imagem ao centro (zoom "auto": se a fonte for HD, mais zoom; se não, menos).
- No canto superior esquerdo, o nome a branco e "on <Programa>" a amarelo.
- Legendas brancas em Lora Bold. Selo MIC DROP centrado por baixo da imagem.
- A capa (v2) é o 1.º frame.
- Clips: sem narração nem voz de IA. Originais: voz 14a com rótulo de IA. Nunca caras de pessoas reais geradas por IA. Música só nos clips emocionais (Kevin MacLeod, CC BY).

## 5. Validação de uma fonte
- **Formato:** horizontal, sem legendas gravadas, sem logótipo grande de terceiros, sem compilações. **Rejeitar shorts verticais** (procurar o original).
- **HD:** a importação do vidIQ dá 1080p até ~8 min e 720p até ~15 min; acima disso dá 360p. Preferir vídeos ou excertos curtos de canais oficiais.
- **Uma história completa,** com começo, tensão e remate, que caiba em ≤90 s.

## 6. Ferramentas permitidas
- **YouTube Data API** (grátis):
  ```bash
  cd /tmp/claude-0/s/026715669720/scratchpad && env -u YT_API_KEY YT_API_ENABLED=1 YT_CAP_SEARCH=80 YT_CAP_GENERAL=9000 YT_API_STATE=$PWD/yt_api_state python3 script.py
  # script: import sys; sys.path.insert(0,'/home/user/beetingapp/tools/yt_api'); import yt_api_search as Y; cl=Y.Client()
  # Y.search_ids(cl, q, pages=1) -> ids · Y.video_details(cl, ids) -> detalhes · Y.iso_dur(s) -> segundos · Y.quota_used_today()
  ```
  - Cada pesquisa custa 100 unidades, de 10 000 por dia, partilhadas por todos. **Máximo de 15 pesquisas por agente.**
  - **Nunca ler nem mostrar a chave.**
- **vidIQ:** `vidiq_video_upload` (importar do YouTube) é grátis. Tudo o que gasta créditos é **proibido sem aprovação**: `trim_media`, outliers, `watch_shortform_content`, `tiktok_profile_videos`, geração.
- **TikTok Social MCP:**
  - ler é grátis;
  - responder a comentários nos NOSSOS vídeos é permitido (regra de 19-12), com respostas curtas, simpáticas, em inglês e sem repetir o mesmo texto;
  - **proibido:** publicar vídeos, apagar ou ocultar comentários, comentar noutras contas, anúncios, visibilidade.

## 7. Proibições absolutas
- Publicar fora do fluxo do Maestro (só o Maestro agenda, via vidIQ, desde 19-12).
- Gastar créditos pagos.
- Scraping ou yt-dlp.
- Mudar regras, bio, nome, identidade ou formato.
- Criar tarefas agendadas.
- Pôr dados pessoais do utilizador em pedidos externos.
- Propor o Metricool.
- Dados em falta = [PENDENTE], nunca 0.

## 8. Formato de saída de um agente de descoberta
Um ficheiro JSON (lista) com um objeto por candidato:
```json
{"pessoa":"", "programa":"", "titulo_video":"", "youtube_id":"", "canal":"", "duracao_s":0,
 "historia":"o que acontece, em 1-2 frases", "remate":"o payoff", "intervalo_aprox":"mm:ss-mm:ss ou 'desconhecido'",
 "porque_vai_resultar":"ligação aos vencedores (sec. 2)", "appeal":"40+|Broad|Younger",
 "hd_provavel":true, "novo_programa":true, "confianca":"alta|media|baixa"}
```
- Ordenar do melhor para o pior. Qualidade acima de quantidade.
- Excluir histórias que já fizemos (secção 3).

## 9. Aprendizagem contínua (19-12)
- **Modelo:** `python3 tools/growth/score.py train` volta a treinar com todos os nossos vídeos e mostra o que pesa nas views. A 19-12 (n=125, R²=0.37):
  - nome famoso: ×2,7;
  - dois famosos: ×3,2;
  - palavras de história: ×2,0;
  - ≤60 s: ×1,5;
  - 90–120 s: ×0,5.
- **Backlog:** `tools/growth/backlog_historias.json`, com o estado de cada história. `python3 tools/growth/score.py rank tools/growth/backlog_historias.json` ordena-o.
- **Agentes de descoberta:** acrescentar os candidatos ao backlog e evitar os que já lá estão.
- **Ronda:** quase tudo no padrão vencedor, mais 1 clip de exploração.

## 10. Identidade e negócio (aprovado 19-12)
- Slogan: "The stories legends tell." Posicionamento: as histórias que as lendas contam, até ao remate.
- Séries: LEGENDS ON LEGENDS · ON SET · ROCK & ROLL TALES · TRIBUTE. Classificar cada candidato numa série (ou "exploração").
- Objetivo final: patrocínios e publicidade (Creator Rewards não existe no Luxemburgo). Clips ≤60 s sempre que a história aguenta.
- Caption: "[Lenda] fez X… [reviravolta]" + pergunta ao público quando houver debate.
