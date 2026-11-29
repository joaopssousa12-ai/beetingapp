# mdcat: catálogo central multi-fonte do Mic Drop (Fase 1)

**Estado:** implementado e testado a 29/11/2026.
- É **isolado do pipeline de produção** (prod.py e scripts de render não foram tocados).
- A pesquisa atual (`ytsearch_rel.py`) continua a ser a **reserva**.

## Estrutura

```
tools/discovery/mdcat/
  db.py            esquema SQLite + deduplicação (aliases por fonte + chave canónica entre fontes) + pesquisa de texto
  net.py           HTTP com novas tentativas em 429/5xx; pára em 401/403 (não contorna controlos de acesso)
  adapters/        um ficheiro por fonte; para acrescentar uma fonte: novo módulo + 1 linha no REGISTRY
    apple_charts.py  itunes.py  rss.py  commons.py  dailymotion.py  youtube.py (API + reserva)
  transcripts.py   transcrição do editor (SRT/VTT/JSON/texto) → Whisper local; áudio temporário, apagado depois
  moments.py       gargalhada / aplauso (AST, janelas de 10 s) + emocional / história (texto); não decide qualidade
  seeds.json       fontes-semente por país × pilar × tipo (expansível)
  cli.py           comandos (ver abaixo)
  test_offline.py  testes sem rede nem chave
```

## Comandos

Correr a partir da raiz do repositório:

```
DB=caminho/catalog.sqlite
python3 -E -s -m tools.discovery.mdcat.cli $DB seeds          # resolve as sementes pelo iTunes
python3 -E -s -m tools.discovery.mdcat.cli $DB charts         # tops da Apple nos 5 países + feeds
python3 -E -s -m tools.discovery.mdcat.cli $DB rss            # todos os feeds (incremental, sem repetidos)
python3 -E -s -m tools.discovery.mdcat.cli $DB guests         # fontes novas a partir de convidados (género comédia)
python3 -E -s -m tools.discovery.mdcat.cli $DB itunes "crowd work" --country gb
python3 -E -s -m tools.discovery.mdcat.cli $DB infer-pillars  # pilar provável ("2?") a partir do género
python3 -E -s -m tools.discovery.mdcat.cli $DB publisher-tx --limit 300
python3 -E -s -m tools.discovery.mdcat.cli $DB whisper ID --max-min 15 --moments
python3 -E -s -m tools.discovery.mdcat.cli $DB moments ID     # só texto, se não houver áudio
python3 -E -s -m tools.discovery.mdcat.cli $DB twin ID...     # versão em vídeo (só metadados)
python3 -E -s -m tools.discovery.mdcat.cli $DB search '"crowd work"'   |   search 'police AND arrested' --tx
python3 -E -s -m tools.discovery.mdcat.cli $DB stats
python3 -E -s -m tools.discovery.mdcat.test_offline
```

## YouTube Data API: criar e guardar a chave (passos para ti)

**Para que serve:** pesquisa e metadados (título, canal, duração, descrição com capítulos, métricas, comentários).
**Não dá ficheiros de vídeo.**

**Quotas oficiais** (consultadas a 29/11/2026, páginas "Last updated 2026-11-12"):
- `search.list`: limite próprio de **100 chamadas/dia**, a 1 unidade cada; cada página extra conta.
- Restantes métodos: **10 000 unidades/dia** em conjunto. `videos.list`, `channels.list`, `playlistItems.list` e `commentThreads.list` custam 1 unidade cada.
- A quota é reposta à meia-noite, hora do Pacífico.
- Fontes:
  - https://developers.google.com/youtube/v3/determine_quota_cost
  - https://developers.google.com/youtube/v3/docs/search/list

**Criar a chave (feito por ti, na tua conta Google):**
1. Abre https://console.cloud.google.com/ e cria um projeto (ex.: "micdrop-discovery").
2. Em **APIs & Services → Library**, procura "**YouTube Data API v3**" e clica em **Enable**.
3. Em **APIs & Services → Credentials → Create credentials → API key**.
4. Em **Edit API key → API restrictions → Restrict key**, escolhe **só** "YouTube Data API v3" e guarda.
5. **Não** copies a chave para o chat, nem para ficheiros do projeto, nem para o git.

**Guardar a chave em segurança (opção recomendada neste ambiente):**
- Tu aprovas e eu abro o **formulário seguro de credenciais** do ambiente: host `www.googleapis.com`, cabeçalho `X-Goog-Api-Key`.
- O proxy injeta a chave nos pedidos. **Eu nunca a vejo**, e o código envia só um marcador (`PROXY_INJECTED`).
- Alternativa no teu computador: `export YT_API_KEY=...` numa sessão local, fora do repositório.

**Testar sem expor a chave:**
```
export YT_API_ENABLED=1                          # liga o backend da API no adaptador youtube.py
python3 -I tools/yt_api/yt_api_search.py --quota                    # quota gasta hoje (registo local, sem chave)
python3 -I tools/yt_api/yt_api_search.py --preset crowdwork         # 1 pesquisa real (2 chamadas de pesquisa com páginas)
python3 -E -s -m tools.discovery.mdcat.cli $DB twin <ID>             # gémeo pela API
```

**Critério de validação antes de mudar o padrão:**
- respostas 200;
- quota registada;
- resultados comparáveis ou melhores do que a reserva em 10 pesquisas iguais.

Até lá, sem `YT_API_ENABLED=1`, o adaptador usa a **reserva** (sistema atual).

## Estados e direitos

- `editorial_status`: POR AVALIAR, ou FONTE POR VALIDAR (fontes descobertas automaticamente). A avaliação é do Claude, segundo o Master Brief e o Playbook.
- `rights_status`: **sempre** "DIREITOS POR VERIFICAR" à entrada, incluindo a Commons (a licença fica guardada, mas confirma-se à mão).
- `video_links.file_status`: "sem ficheiro" por defeito. Um URL de vídeo **não** é um ficheiro acessível.

## Fase 2 (piloto) e Fase 3 (preparação), 29/11

- `pilot.py`: seleção da amostra (40 episódios), fila de transcrições (editor → Whisper, janela `--start-min/--max-min`) e momentos.
- `moments.py`:
  - gargalhada do público / gargalhada baixa (limiar adaptativo por episódio, para os anfitriões) / aplauso;
  - emocional estrito / história com payoff / reação / revelação / `[laughter]` nas transcrições;
  - filtro de alucinações do Whisper;
  - curva de áudio guardada em `audio_curves` (reanálise sem descarregar de novo).
- `adapters/youtube.py`:
  - `find_twin_v2` (título, convidado, canal, data, duração, série, número do episódio);
  - `channel_uploads` (canal oficial, **só com a API**);
  - `chapters`;
  - `timestamp_comments` (**só com a API**).
- `align.py`: mapeamento de tempos áudio→vídeo por âncoras de 6 palavras (precisa da transcrição do vídeo).
- `acquisition.py`: fila com 4 estados separados (vídeo encontrado / oficial / ficheiro acessível / direitos) e próxima ação.
- `net.py`: em `http://` tenta primeiro `https://`, e os redirecionamentos também passam a HTTPS (neste ambiente só o HTTPS passa pelo proxy).
- Testes:
  - `python3 -E -s -m tools.discovery.mdcat.test_offline`
  - `python3 -E -s -m tools.discovery.mdcat.test_align DB`
