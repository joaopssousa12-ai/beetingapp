# Diário — radar
- 2026-12-23 [Maestro → Radar] Content Rewards (contentrewards.com/c/discover, público sem login): 1×/semana (domingo) ver se há campanha de talk show/podcast com LENDAS (UK/US) e que pague views do Reino Unido. 23-12: nenhuma encaixa (Lutnick/Tucker = política e só paga views EUA/Canadá; resto streamers/filmes). Só propor ao utilizador; aderir só com aprovação, campanha a campanha.
Ler as últimas 10 entradas no início. No fim de cada execução, acrescentar no topo: data, o que fiz, o que encontrei (com números), o que funcionou/falhou, o que passo a fazer diferente.

## 2026-12-26 (manhã)
- Fiz: 6 pesquisas YouTube API (5 de virais dos últimos 4 dias por views/dia + 1 de original Eastwood × Wayne); 2 WebSearch de aprendizagem (Buffer frequência; ganchos 3 s). 0 créditos.
- Encontrei: a onda Eastwood está no pico nos shorts (Wayne 4,5 M, cerveja/Reynolds 2,6 M, Rickles 2,8 M, Hanks 270 k em 0,8 d); original oficial do Hanks × Eastwood = Kimmel 96dvyy2PQMY. Papéis recusados: Mifune/Bond, Munro/Superman, Dirty Harry. JSON: /tmp/claude-0/s/026715669720/scratchpad/radar_2026-12-26.json.
- Funcionou: "Clint Eastwood story" e "turned down the role" com `order=viewCount` + `after=` 4 dias. Falhou: "SmartLess" devolve lixo (smart home, smart meter) e "Club Random" traz política → não usar nomes de podcasts ambíguos; usar "SmartLess podcast Will Arnett".
- Diferente da próxima vez: ler a descrição dos shorts virais (muitas vezes cita a fonte original, como o Hanks/Kimmel) antes de gastar uma pesquisa no original.

## 2026-12-25 (noite, 2.ª vaga)
- Fiz: o porquê de 12 virais (6 nossos ≥49 k com legendas + comentários grátis; 6 de fora: 2 watch_shortform 20 cr, 2 comment_list 10 cr) vs 6 flops lenda × lenda; o calendário de ondas 27-12 → 10-01 (tools/growth/calendario_ondas.md); o público EUA (API); 6 pesquisas YouTube para as 5 pistas sem original. **30 créditos** (saldo 104 → 74). 4 WebSearch (mortes, Globos, Honours, Stewart).
- Encontrei: os 12 virais metem nome + obra icónica + coisa invulgar nos primeiros 3–5 s e acabam no remate. Os flops abrem com preâmbulo (tempo médio visto 10–26 s vs 31–48 s). O comentário mais votado é sempre um veredicto ("best Batman"). EUA nos seguidores: 1,1% → 14,8% numa semana; GB 52% → 43%. Globos de Ouro a 10-01; Elvis 92 e Bowie 80 a 08-01; Patti Smith 80 a 30-12. Foxx × Waltz = JRE #1708 (alternativa Stern tvbL6APlIH8); Boyd/LOTR, Hanks/Disney e Hagar sem fonte oficial (rejeitados por agora); Flemyng não está no YouTube.
- Funcionou: as legendas .tsv permitem ler o gancho dos nossos clips sem gastar créditos; o watch_shortform identifica a fonte original (programa e ano). Falhou: a pesquisa de mortes de dezembro só devolve listas anuais.
- Diferente da próxima vez: correr o checklist dos 3 s sobre os candidatos da ronda ANTES da edição (pedir ao Caçador o .tsv dos primeiros 8 s); ver os países dos seguidores ao sábado.

## 2026-12-25 (noite, pesquisa com créditos aprovados)
- Fiz: 6 pesquisas de tema com o vidIQ outlier_search (IG+TikTok, 30 dias, público UK/US 45+, ordem por ×mediana), 1 creatorHandles (10 contas) e 3 tiktok_profile_videos: **50 créditos** (de um orçamento de 60; saldo 154 → 104). Também 15 pesquisas na YouTube API (originais das pistas; quota partilhada 44 search) e 4 WebSearch (algoritmo).
- Encontrei: onda de tributo do Caine (8 contas, até 7 M) e do Eastwood (7 contas, até 1,5 M); as histórias de futebol inglês em podcasts rebentam (10 posts / 9 contas, Gazza × Robson 755 k 310×); rock "como se conheceram" (Van Halen × Hagar 561×); os maiores outliers do nicho estão no IG Reels (contextclubmedia 4,4–6,8 M com 36 k seguidores). 15 pistas novas → backlog (faixa "radar 25-12 noite"). JSON: /tmp/claude-0/s/026715669720/scratchpad/radar_2026-12-25_noite.json.
- Funcionou: `audienceQuery` com UK 45+ e `sort=outlier_score` dá listas muito limpas. `creatorHandles` com 10 contas custa 5 cr: é muito mais barato do que o profile_videos (5 cr por conta). Falhou: o profile_videos de contas mistas (elainatiktok7, aint_it_funneh) não serviu (posts genéricos, virais antigos).
- Algoritmo: não há mudança oficial em dezembro; o FYP dos EUA está a ser retreinado; o "Search card" está em teste; o conteúdo não original fica fora do FYF (detalhe em conhecimento_tiktok.md).
- Diferente da próxima vez: usar o creatorHandles para seguir os concorrentes (5 cr = 10 contas) em vez do profile_videos; uma pesquisa de tema por série (ON SET, ROCK, SPORT, TRIBUTE). Não usar as 15 pesquisas YouTube todas em originais: deixar 3–4 para os originais que ficaram [PENDENTE] (Hanks/Disney, Foxx × Waltz, Billy Boyd, Flemyng, Hagar).

## 2026-12-25 (manhã)
- Fiz: 5 pesquisas YouTube API (Graham Norton, Howard Stern, Conan O'Brien, Late Late Show RTÉ, Jonathan Ross; `after=` 5 dias, viewCount, views/dia; precisa de YT_API_STATE no env, como no contexto) + 1 WebSearch (Eastwood). Aprendizagem: 2 WebSearch.
- Encontrei: Eastwood morreu 22-12 (AP/ABC) → o [PENDENTE] de 23-12 era real; shorts de reação Schwarzenegger 121 k / Costner 53 k. Gordie Howe × Gretzky 380 k em 2 d; Daniels × Carrey 125 k em 0,8 d; Jack Black GN 3,39 M em 2,7 d (era 61 k a 23-12). JSON: /tmp/claude-0/s/026715669720/scratchpad/radar_2026-12-25.json.
- Funcionou: nomes de programas dão os shorts de fãs que estão a explodir com clips desses programas (bom sinal do tema, a fonte original procura-se depois). Falhou: 'Late Late Show RTÉ' quase vazio na semana de Natal; 'Jonathan Ross' traz Catchphrase e homónimos.
- Aprendizagem: peso da pesquisa no FYP (terceiros) → T-BUSCA proposto; 55–64 MAU UK +16% num ano (Fast Company, via resumo) — confirma o público.
- Diferente da próxima vez: ao ver um 'Remembering X / RIP' oficial, verificar de novo 24 h depois (a 23-12 a notícia ainda não tinha saído); trocar 'Late Late Show RTÉ' por 'SmartLess' ou 'Club Random'.

## 2026-12-23 (manhã)
- Fiz: 6 pesquisas YouTube API (nomes de programas: Graham Norton, Late Late Show, Howard Stern, Jonathan Ross; + "Elvis story", "Christmas talk show story"; ordem por views/dia no script; quota 6 search + 2 general). O filtro de data falhou (o parâmetro é `after=`, não `publishedAfter`) → vieram vídeos antigos misturados, filtrei por idade à mão. 1 WebSearch de verificação (Eastwood) + 3 de aprendizagem + 2 WebFetch.
- Encontrei: Letterman oficial "Remembering Clint Eastwood… Rest in peace" 6 961 em ~2,5 h — mas SEM notícia de morte na WebSearch (só reforma jun-2026 e boato falso) → [PENDENTE]; Jack Black GN 61 k em 14 h; WILTY David Mitchell Natal 488 k em 2 dias; Tarantino/Stern 220 k em 4 dias. JSON: /tmp/claude-0/s/026715669720/scratchpad/radar_2026-12-23.json.
- Aprendizagem: TikTok One exige 1 000+ seguidores para projetos (oficial) → marco ~27–30-12.
- Funcionou: nomes de programas dão listas limpas. Falhou: "Late Late Show" mistura Corden/Ferguson (US) com RTÉ; "Elvis story" traz canais de IA/clickbait.
- Diferente da próxima vez: usar `after=` (ISO) no search_ids; "Late Late Show RTÉ"; verificar mortes/notícias antes de propor tributo.

## 2026-12-21 (manhã)
- Fiz: 6 pesquisas de virais (YouTube API 4 consultas curtas, últimos 5 dias, ordem viewCount + views/dia no script, quota 4 search; TikTok recommend "talk show story" = só devolveu a própria consulta; WebSearch notícias = nada desta semana). 2 WebSearch de aprendizagem (rótulo IA; horários).
- Encontrei: Katherine Parkinson/Rivals no Graham Norton 852 k em 5 dias; maratona GN "Christmas Memories" 176 k em 1 dia; McConaughey mãe rígida 361 k em <1 dia (short); Dwayne Johnson GN 211 k em 2 dias; bastidores do Elf em 3 contas. JSON: scratchpad radar_2026-12-21.json (cópia das pistas no quadro).
- Funcionou: consultas de 2–3 palavras sem região + views/dia → listas úteis à primeira (a lição de 20-12 resultou). Falhou: "podcast story legend" traz lixo multilíngue (FR/IN/JP) → usar nomes de programas/podcasts em vez de palavras genéricas; TikTok recommend e WebSearch de notícias quase sem valor para virais.
- Diferente da próxima vez: gastar as 6 pesquisas em YouTube com nomes de programas UK/IE (Graham Norton, Late Late, Jonathan Ross, Rob Brydon, The One Show) e 1–2 podcasts (Stern, SmartLess); cruzar com o backlog antes de propor.

## 2026-12-20 (manhã)
- Fiz: 6 pesquisas de virais (TikTok discovery personalizada = vazia; recomendações TikTok "behind the scenes movie story"; WebSearch talk shows dez-2026 = só listas recicladas; YouTube API 3 pesquisas GB últimos 8 dias, quota 3 search). 3 WebSearch de aprendizagem.
- Encontrei: compilação Michael Caine 6,4 k em 6 dias (Fame Check); tributo Diane Keaton (The Guest Chair); procura TikTok por bastidores de clássicos. Pouco material novo esta semana nas pesquisas; 2 das 3 pesquisas YouTube vieram vazias (consultas demasiado longas com filtro GB+8 dias).
- Falhou: vidIQ youtube_search/trending_videos custam 5 créditos (não usei). discovery_search personalizada devolve vazio (conta pequena?).
- Diferente da próxima vez: consultas YouTube curtas (2–3 palavras: "Graham Norton", "podcast story actor") sem região, ordenar por viewCount e filtrar por views/dia no script; usar a sazonalidade (Natal, aniversários de mortes).

