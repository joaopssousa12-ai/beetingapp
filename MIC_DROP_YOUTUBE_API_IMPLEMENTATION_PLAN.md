# MIC DROP: plano de implementação da YouTube Data API

**Data:** 29/11/2026
**Estado:** código preparado e testado só offline. Não fiz nenhum pedido à API, não há chave e o sistema atual não foi alterado.

**Código:**
- `tools/yt_api/yt_api_search.py`: o script.
- `tools/yt_api/presets.json`: as pesquisas pré-definidas.
- `tools/yt_api/test_offline.py`: o teste com respostas simuladas.

---

## 1. Quota: valores oficiais (confirmados a 29/11/2026)

Fontes: [determine_quota_cost](https://developers.google.com/youtube/v3/determine_quota_cost) e [search.list](https://developers.google.com/youtube/v3/docs/search/list). As duas páginas dizem "Last updated 2026-11-12 UTC".

| Método | Onde conta | Custo | Limite |
|---|---|---|---|
| **search.list** | Limite próprio ("Search Queries") | **1 por chamada** | **100 chamadas/dia.** Cada página adicional é uma chamada. |
| videos.list | Quota geral | 1 | 10 000 unidades/dia, partilhadas por todos os outros métodos |
| channels.list | Quota geral | 1 | idem |
| playlistItems.list | Quota geral | 1 | idem |
| captions.list | Quota geral | 50 | Não é usado |

- A quota é reposta à meia-noite, hora do Pacífico.
- Pedidos inválidos também consomem quota.
- **Correção:** o relatório anterior (`MIC_DROP_INVESTIGACAO_ALTERNATIVAS.md`) dizia "100 unidades por pesquisa". Estava errado e já está corrigido no próprio ficheiro.

**O que isto dá na prática:**
- até 100 pesquisas por dia;
- uma pesquisa típica = 1 chamada de pesquisa + 1 chamada de videos.list por cada 50 resultados.

---

## 2. Sistema atual: o que temos e onde falha

| Script | O que faz | Limitações |
|---|---|---|
| `scratchpad/tools/ytsearch_rel.py` | Faz curl à página de resultados do YouTube e lê o `ytInitialData` | **Frágil:** depende do HTML interno, que muda sem aviso. **Metadados pobres:** views e datas em texto ("2.3M views", "3 weeks ago"), sem gostos nem comentários e com a duração só em texto. **Sem filtros reais** além do parâmetro `SP` da página. **Só ~20 resultados**, sem paginação. Pode esbarrar em verificações anti-bot, que **não contornamos**. Sem registo nem cache. |
| `ytsearch.py` | O mesmo, ordenado por data | Idem |
| `ytchan.py` | Lê o separador "videos" de um canal | Idem. O formato `lockupViewModel` já mudou uma vez. |
| `ytshorts.py` | Shorts de um canal | Idem |

**O que vale a pena manter:**
- o formato de saída (id | título | canal | views | data | duração), que lemos rapidamente;
- a pesquisa por canal;
- a ordenação por data;
- a rapidez.

Tudo isto é preservado no script novo.

---

## 3. Arquitetura do script novo

```
presets.json ─┐
              ├─> search.list (1 chamada por página) ─────────┐
              └─> channels.list ─> playlistItems.list ────────┤  (lista de vídeos, sem repetidos)
                                                              v
                     state/seen_ids.json (vídeos já vistos noutras execuções são ignorados)
                                                              v
                     videos.list (até 50 vídeos por chamada, 1 unidade)
                                                              v
                     filtros (duração, views, views/dia, data, termos excluídos, HD)
                                                              v
                     state/results_<UTC>.jsonl + .csv   (ordenados por views/dia)
     state/quota_log.jsonl ← uma linha por chamada · state/cache/ ← resultados guardados
```

**Decisões de desenho:**

1. **Canais sem gastar pesquisas.**
   - Para os vídeos recentes de um canal, a documentação oficial recomenda não usar search.list.
   - Em vez disso, uso `channels.list` (pelo @handle) + `playlistItems.list` da playlist de uploads.
   - Custa 1 + 1 unidade da quota geral. As 100 pesquisas diárias ficam livres.
2. **Sem repetições:**
   - uma cache de 72 h para pesquisas iguais e de 24 h para canais;
   - `seen_ids.json` impede pedir de novo os detalhes de vídeos já vistos;
   - os IDs repetidos entre pesquisas são removidos antes de pedir detalhes.
3. **Travão de quota:**
   - por defeito, o script para aos 90 pedidos de pesquisa e às 9000 unidades (variáveis `YT_CAP_SEARCH` e `YT_CAP_GENERAL`);
   - verifica o limite **antes** de cada chamada.
4. **Registo de quota (`quota_log.jsonl`):**
   - cada linha regista a hora, o dia (hora do Pacífico), o método, o limite usado, as unidades, o código HTTP, o número de resultados e os parâmetros;
   - os parâmetros nunca incluem a chave;
   - `--quota` mostra o total gasto no dia.
5. **Autenticação:**
   - a chave vai no cabeçalho `X-Goog-Api-Key`;
   - a forma recomendada é guardá-la como **segredo de rede do ambiente** (host `www.googleapis.com`, cabeçalho `X-Goog-Api-Key`), e o proxy injeta-a;
   - assim a chave nunca aparece no chat, no código nem no git.
6. **Direitos:**
   - cada resultado sai com `rights_status = "DIREITOS POR VERIFICAR"` e `editorial_status = "POR AVALIAR"`;
   - os campos `license` (`youtube` ou `creativeCommon`) e `licensed_content` são **apenas metadados, não autorização**.
7. **O que o script não faz:** não descarrega vídeos, áudio nem legendas; não obtém ficheiros; não contorna nada. A API **não** dá ficheiros originais nem transcrições de vídeos de terceiros.

**Filtros disponíveis:**

| Tipo | Filtros |
|---|---|
| Na pesquisa (API) | `videoDuration` (short < 4 min, medium 4–20 min, long > 20 min), `publishedAfter`/`Before`, `regionCode`, `relevanceLanguage`, `order` (relevance, date, viewCount, rating), `channelId`, `videoLicense=creativeCommon` |
| Locais | duração mínima e máxima em segundos, views mínimas, views/dia, termos excluídos, só HD |

**Campos de saída (CSV/JSONL):**
- video_id, url, title, channel, channel_id, published, duration_s, definition;
- has_captions, licensed_content, license, embeddable;
- views, likes, comments, views_per_day;
- default_audio_lang, tags, preset, pillar, country, query;
- rights_status, editorial_status.

**Pesquisas pré-definidas (`presets.json`):**
- standup_us, standup_uk, standup_ie, standup_au, standup_ca;
- crowdwork, talkshow_stories, sketch, podcast_stories;
- channels_watchlist: Modern Wisdom, Don't Tell Comedy, Just For Laughs, Theo Von, Off Menu e Hamish & Andy.

Os @handles da watchlist **ainda não foram confirmados pela API**. Um handle errado devolve uma lista vazia, sem erro e com custo de 1 unidade.

---

## 4. Comparação com o sistema atual

| | ytsearch_rel.py (atual) | yt_api_search.py (novo) |
|---|---|---|
| Estabilidade | Depende do HTML do YouTube | API oficial com versão |
| Metadados | Texto aproximado | Números exatos: views, gostos, comentários, duração ISO, HD, legendas |
| Filtros | Quase nenhuns | Duração, data, região, língua, ordem, views, views/dia, termos |
| Resultados por pesquisa | ~20 | Até 50 por página, com paginação |
| Canais | Raspagem do separador | channels + playlistItems, sem gastar pesquisas |
| Custo | 0 | 0, dentro da quota grátis |
| Limite | Bloqueio anti-bot imprevisível | 100 pesquisas/dia + 10 000 unidades |
| Registo e cache | Não | Sim |
| Precisa de credencial | Não | Sim: chave de API (grátis) |

**Proposta:** manter os dois em paralelo durante 1 a 2 semanas e só depois decidir se o script atual passa a reserva. **Não substituo nada sem a tua aprovação.**

---

## 5. Plano de teste

| Fase | O que | Estado |
|---|---|---|
| 0 | Compilação + teste offline com respostas simuladas: filtros, paginação, cache, sem repetidos, registo e travão de quota | ✅ **Feito a 29/11.** Resultado: `OK — offline tests passed: {"search": 2, "general": 3}`. Sem rede e sem chave. |
| 0b | `--dry-run` com os presets reais: mostra as chamadas planeadas, sem rede | ✅ **Feito.** 15 pesquisas + 6 chamadas de canais planeadas. |
| 1 | **Precisa da tua aprovação e da chave.** 1 pesquisa (`--preset crowdwork`, 2 chamadas) + 1 canal. Confirmar a resposta 200, os campos e o registo de quota. | ⏳ |
| 2 | Comparação lado a lado: 5 pesquisas iguais nos 2 sistemas. Medir a sobreposição, a qualidade dos candidatos para o Mic Drop e o tempo. | ⏳ |
| 3 | Uma semana de uso real em paralelo, com até ~30 pesquisas por dia. Rever o registo de quota. | ⏳ |
| 4 | Decisão: adotar como principal, manter os dois, ou abandonar. | ⏳ |

**Para correr os testes offline:**
```
YT_API_STATE=$(mktemp -d) python3 -I tools/yt_api/test_offline.py
YT_API_STATE=$(mktemp -d) python3 -I tools/yt_api/yt_api_search.py --dry-run
```

---

## 6. O que é preciso para ativar (e quem faz)

1. **Tu:**
   - crias um projeto no Google Cloud;
   - ativas a "YouTube Data API v3";
   - crias uma **chave de API** restrita a essa API. Não é preciso OAuth.
2. **Tu aprovas e eu abro o formulário seguro** para guardar a chave como segredo de rede, com host `www.googleapis.com` e cabeçalho `X-Goog-Api-Key`. Não a escreves no chat.
3. **Eu** corro a fase 1 e mostro-te os resultados e a quota gasta.

**Custo:** 0 €. A quota grátis chega para o nosso volume. Pedir mais quota exige uma auditoria da Google e não é necessário.

**Termos:** o uso fica sujeito aos [Termos dos Serviços da API do YouTube](https://developers.google.com/youtube/terms/api-services-terms-of-service). Usamos a API só para pesquisa e metadados internos, sem mostrar nem redistribuir os dados.
