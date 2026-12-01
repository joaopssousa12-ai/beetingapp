# Acesso aos dados TikTok de @themicdrop.tv — matriz de viabilidade (01-12-2026)

Legenda: [TESTED] verificado com dados reais · [IMPLEMENTED] código feito · [PROPOSED] · [BLOCKED] precisa de ação/aprovação · [UNAVAILABLE]

## Matriz

| Via | O que dá | Automação | Estado |
|---|---|---|---|
| **TikTok Social MCP Server** [TESTED 01-12-2026: funciona com a conta pessoal] (oficial, `https://business-api.tiktok.com/open_mcp/tt-ads-mcp-organic-social`) | ~40 ferramentas sobre a API for Business: `/business/get/` (insights da conta), `/business/video/list/` (métricas por vídeo), `/business/benchmark/`, comentários (ler), `/discovery/trending/search/` + `/discovery/trending/search/keyword/` (pesquisas em tendência e palavras recomendadas), hashtags, músicas CML, menções | Automatizado após autorização única do dono (válida 1 ano). Sem app de developer, sem chave API, "publicly available to all users" (doc oficial) | **[BLOCKED]** — tens de adicionar o conector em claude.ai e autorizar com a conta TikTok. Campos exatos e se a conta pessoal tem acesso: a confirmar na 1.ª chamada ("Tool availability may vary by region and account configuration") |
| **Accounts API** (API for Business, escopo "TikTok Accounts") | Os mesmos endpoints, por código próprio | Automatizado após OAuth | [PROPOSED] só se o MCP não chegar. Desde 20-03-2026 exige formulário "Accounts API Access Application Form" + app de developer + revisão |
| **Display API** (developers.tiktok.com) | Perfil + lista de vídeos com views/likes/comments/shares; `user.info.stats` dá seguidores/likes totais | Automatizado após OAuth | Já é o que o vidIQ usa (escopos atuais: `user.info.basic, video.list, video.publish, video.upload` — sem `user.info.stats`). Não dá retenção, alcance, origem do tráfego, seguidores por vídeo |
| **Metricool MCP** (parceiro aprovado) | [TESTED] 50 vídeos reais: data, URL, duração, views, likes, comentários, partilhas | Automatizado na sessão | Alcance, % visto até ao fim, tempo visto, origem do tráfego, novos seguidores e visitas ao perfil vêm **vazios** (null) para esta conta — a ligação atual é de nível Display. Hipótese: exige ligação com permissões de insights (conta Business/Advanced Access); a confirmar com o suporte Metricool antes de mudar o tipo de conta |
| **vidIQ** (`tiktok_my_*`) | Display API (lifetime) | 5 créditos/chamada; saldo 20 créditos | Não usado (regra de não gastar créditos) |
| **Creator Search Insights** (app/Studio) | Pesquisas populares, lacunas de conteúdo, tendências | **Manual** | [UNAVAILABLE] por API — não existe endpoint oficial. Complemento oficial: `discovery_search` do Social MCP. Registo manual: `growth.py add-opportunity` |
| **TikTok Studio Web por automação de browser** | Tudo o que o Studio mostra | — | **[UNAVAILABLE] por política**: os Termos (EEE e EUA) proíbem "extract any data or content from the Platform using any automated system or software that is not provided by TikTok or approved in writing by TikTok". Não foi construído para não arriscar a conta |
| **Exportação nativa do Studio** (se existir "Download data") | CSV oficial | Manual | [PROPOSED] — a confirmar por ti no Studio; se existir, `growth.py` ganha um importador de CSV |

## Passos para ativar o Social MCP (ação tua, ~3 minutos)

1. Em claude.ai → Settings → Connectors (https://claude.ai/customize/connectors) → **Add custom connector**.
2. Nome: `TikTok Social`; URL: `https://business-api.tiktok.com/open_mcp/tt-ads-mcp-organic-social`.
3. Clica em Connect → abre o login do TikTok → entras **tu** com @themicdrop.tv → revês as permissões → Authorize. (Nunca coles password, cookie ou token no chat.)
4. Nas permissões do conector, deixa as ferramentas de escrita (comment_create/reply/delete/hide/like, post_publish, photo_publish, post_authorize_*) em **"Ask"/bloqueadas**: o sistema só usa leitura.
5. Abre uma sessão nova (os conectores só carregam no início da sessão) e pede: "corre a ingestão diária do Social MCP".

Primeira chamada real a fazer: `account_user_get`, `account_user_post_list_get`, `account_user_benchmark_get`, `discovery_search`, `discovery_search_recommend_get` → guardar JSON em `tools/growth/data/` → `growth.py ingest-social`.

## Segurança

- Sem credenciais no código, nos logs ou no Git: a autorização vive no conector claude.ai (OAuth, 1 ano).
- Só leitura. Ferramentas de escrita nunca são chamadas pelo sistema.
- Sessão expirada → o conector pede nova autorização; o sistema pára e avisa.
