# MIC DROP — Ronda 7: Sistema final (relatório)

Data: 30-11-2026 · Ramo: `claude/awesome-cerf-puz0s5` · Código: `tools/discovery/autopilot/`
Os 6 vídeos aprovados **não foram alterados, re-exportados nem substituídos**. O teste de regressão re-produziu um deles (Lycett) **numa pasta separada** e o resultado é idêntico bit a bit (PSNR = ∞).

---

## A. Estado inicial (auditoria)

| Componente | Estado encontrado | Classificação | Ação |
|---|---|---|---|
| `yt_api` (cliente YouTube Data API, quotas, cache) | Funcional, testes passam | **Manter** | Usado tal como está |
| `mdcat` (catálogo SQLite, transcrições, momentos, alinhamento) | Funcional, 105 181 itens | **Manter** | Base de dados passa a ser a fonte de verdade (tabelas novas) |
| `autopilot/discover.py` | Funcional, mas lista fixa de canais e sem aspeto | **Corrigir** | Fontes automáticas, aspeto 16:9/9:16 antes de importar, falhas isoladas |
| `autopilot/produce.py` + `render_comedy`, `render_letterbox`, `brand`, `cover2`, `addcover` | Funcional (produziu os 6) | **Manter** | Só QC acrescentado; scripts de render intactos |
| `words.py`, `registry.py` | Funcionais | **Manter** | — |
| Seleção editorial | Manual, dependia de mim sessão a sessão | **Construir** | `scoring.py` + `planner.py` + veredito do operador |
| Aquisição | vídeos > 299 MB falhavam sem registo; 360p tratado como normal | **Construir** | `acquire.py` + `quality.py` + `acq_log` |
| Estados do candidato | Misturados num só campo | **Construir** | 4 estados separados + produção (`engine_db.py`) |
| Métricas | Metricool lido à mão | **Construir** | `metrics.py` (import + aprendizagem com n mínimo) |
| Fiabilidade | Sem retry/registo de falhas por etapa | **Construir** | `ops_jobs` (3 tentativas, skip, gave-up) |

## B. Problemas resolvidos

**A — Seleção editorial autónoma**
- Grelha do Playbook automatizada (critérios 1–8 e 10, /27; critério 9 técnico separado), mínimos payoff ≥ 2 e abertura ≥ 2.
- Distingue riso, aplauso e emoção (curva AST + etiquetas). Uma história sem riso **não é rejeitada**: fica com a flag "rever pelo conteúdo".
- Momentos visuais são marcados e passam por revisão AV (folha de frames). No teste, o Irwin foi aprovado só depois dessa verificação.
- `find_moments` encontra a melhor janela dentro de um clipe ou episódio (fim em picos de riso/aplauso, início em frase); ~2 s por episódio.
- Planeador com regras duras:
  - sem programa repetido;
  - no máximo 1 Red Chair;
  - Graham Norton no máximo 1×;
  - sem convidado repetido;
  - partes de uma história juntas e consecutivas;
  - nunca dois clipes seguidos da mesma fonte.
- O planeador também aplica equilíbrios suaves: pilares 30/30/20/20, mistura de duração 50/30/15/5 e país (GB > US > IE > CA/AU). Estes são orientação, não quotas.
- Fontes novas descobertas automaticamente (`expand_sources.py`): 69 canais encontrados, 26 descartados com motivo, 43 em período de prova.

**B — Aquisição robusta**
- Rotas por ordem:
  - **R1** clipe oficial horizontal do mesmo momento;
  - **R3** Drive;
  - **R4** vídeo RSS;
  - **R2** importação vidIQ grátis (só se prevista ≥ 720p);
  - **R2‑360** só reserva;
  - **R5** `generate_clips`, pago, **pede aprovação**.
- Tamanho previsto *antes* de tentar. Um vídeo acima de 299 MB fica registado como "DEMASIADO GRANDE (previsto)" e não é importado. A alternativa é procurada automaticamente.
- Qualidade real medida no ficheiro: resolução efetiva, bitrate, nitidez (`blurdetect`) e blocos (`blockdetect`).
  - 1080p → APROVADO; 720p → APROVADO COM RESERVAS; abaixo disso → só reserva.
  - Nunca se amplia para apresentar como qualidade.
- Todas as tentativas ficam em `acq_log` (rota, URL, resultado, resolução, duração, tamanho, formato, áudio, qualidade, erro, próxima ação).
- Uma rota recusada nunca é repetida.

**Integração** — um registo por candidato (`candidates`), com deduplicação por vídeo e segmento (sobreposição > 50 %). Estados separados:
- editorial;
- aquisição;
- técnico;
- direitos (sempre "DIREITOS POR VERIFICAR" até prova em contrário);
- produção.

Um candidato só fica "pronto" com editorial APROVADO, ficheiro obtido, técnico aprovado e ficheiro presente em disco. **Um URL não chega.**

## C. Melhorias técnicas e testes

| Módulo novo | Função |
|---|---|
| `engine_db.py` | Esquema `candidates` / `acq_log` / `ops_jobs`, dedup, validação de estados, "pronto ≠ URL" |
| `quality.py` | Qualidade real do ficheiro (calibrado com casos reais: espargos 1080p ok, KAT 720p desfocado rejeitado, recorte McIntyre 607p rejeitado) |
| `acquire.py` | Plano de rotas, previsão de tamanho/resolução, ingestão, registo de recusas |
| `scoring.py` | Grelha /27 automática + localização do momento |
| `planner.py` | Lote de até 6 com regras duras e equilíbrios |
| `operate.py` | Fluxo integrado e retomável: discover → queue → ingest → analyse → verdict → plan → produce → status |
| `metrics.py` | Import Metricool / CSV TikTok Studio, aprendizagem com n ≥ 8 e IC 90 % |
| `expand_sources.py` | Descoberta automática de canais novos |

Também alterados:
- `produce.py`: QC novo, descrito abaixo.
- `operate.py`: a etiqueta (chip) já não corta palavras.

**QC novo em `produce.py`** (os scripts de render não foram tocados):
- cobertura de legendas (falha se houver um buraco > 8 s, o que apanha transcrições incompletas);
- frames pretos;
- silêncios longos;
- resolução real da fonte (< 720p efetivos → falha).

**Testes automáticos**

| Teste | Resultado |
|---|---|
| `test_engine.py` | **OK**: dedup, estados, pronto ≠ URL, limites de rotas, recusa não repetida, planeador, partes, recuperação, chip |
| `yt_api/test_offline.py` | **OK** |
| `mdcat.test_offline` | **OK** |
| `mdcat.test_align` (dados reais) | **OK**: erro 0,0 s |
| Regressão `produce` (spec antiga do Lycett, pasta separada) | **Idêntico**: duração 41,6 s, −17,2 LUFS, 153 palavras, PSNR ∞ |

## D. Descoberta e seleção (números reais desta ronda)

- **Fontes:** 66 canais consultados (23 base + 43 automáticos). 4 handles não foram encontrados; ficaram registados e o resto continuou.
- **Candidatos descobertos:** 61 (60 clipes oficiais + 1 momento de episódio), de 34 canais distintos. Nenhum canal tem mais de 2.
  - País: US 45, GB 14, CA 2.
  - Pilar: P1 33, P3 21, P2 7.
  - Duração original: 45–90 s: 16; 90–180 s: 19; 180–300 s: 11; > 300 s: 15.
- **Verticais detetados antes de importar:** 34, enviados automaticamente para RESERVA (legendas queimadas, pouco valor acrescentado).
- **Analisados por completo:** 11 (transcrição palavra a palavra + curva de riso/aplauso + grelha).

| Candidato | Pré-nota | Veredito | Motivo |
|---|---|---|---|
| Michael Colyar — sobrancelhas / "powder" | 24 → **23** | **APROVADO** | Payoff forte ("I did crack cocaine for 23 years") |
| Robert Irwin — fotos em roupa interior (GN) | 15 → **23** | **APROVADO** | Momento visual: a pré-nota áudio subestimou; a revisão AV confirmou |
| Martin Short — "the middle sibling" | 24 → **22** | **APROVADO** | Charme mais do que gargalhada; no limiar |
| Theo Von — Amish / chave inglesa (episódio longo) | — | APROVADO, **sem ficheiro** | Só rota paga R5 |
| Chris Turner — crowd work | 22 → 21 | RESERVA | Payoff real é o rap (sexual explícito + piada Trump = política) |
| Steven Yeun — fãs coreanos | 22 → 19 | RESERVA | Depende de vídeo em coreano; riso disperso |
| Matt McCusker | 20 | RESERVA | Emotivo, sem pico; desfocado |
| Sesame Street / Ozempic | 18 | RESERVA | Sketch com payoff visual |
| Anna Paquin | 16 | RESERVA | Fonte 720p; história fraca |
| Matt Damon / Schulz | 16 | RESERVA | Desfocado (7,9), sexual |
| Theo Von — Gacy | 15 | REJEITADO | Tema sombrio, fora da marca |
| Sopranos Top 10 | 14 | REJEITADO | Lista lida, sem momento |

- **Taxa forte:** 3 de 11 analisados (27 %). O sistema **não encheu o lote com fracos**: produziu 3, não 6.
- **Comparação com a Ronda 6:**
  - Graham Norton: 3 de 6 → **1 de 3**.
  - Red Chair: 2 → **0**.
  - Programas distintos: 4 de 6 → **3 de 3**.
  - Pilares no lote: 1/2/3 cobertos.
- **Descartes por contexto:** 2 (política, tema sombrio). **Duplicados evitados:** a dedup funciona por segmento (testado); nenhum caso real nesta ronda.

## E. Aquisição de vídeo

**Testes reais**

| Teste | Caso | Resultado |
|---|---|---|
| 1 — curto horizontal | 11 importações vidIQ grátis | 10 em 1080p real, 1 em 720p (Paquin, limite da própria fonte); tamanhos 37–117 MB |
| 2 — longo > 299 MB | Theo Von #697 (Amish) | Previsto 476 MB → "DEMASIADO GRANDE (previsto)", **sem tentar**. Clipes oficiais rejeitados (um corta o momento, outro é vertical). Alternativa única: R5 pago (27 créditos), **pede a tua aprovação**. Estado: ALTERNATIVA NECESSÁRIA |
| 3 — dependente de imagem | Robert Irwin (GN) | 1080p, folha de frames verificada, aprovado e produzido |

**Integrações (resumo)**

| Rota | Tipo | Notas |
|---|---|---|
| vidIQ import | Só sessão (MCP) | Grátis. 1080p até ~8 min, 720p até ~15 min, 360p acima disso. Limite 299 MB; ~10 trabalhos em simultâneo |
| vidIQ `generate_clips` | Só sessão (MCP) | 9 créditos/min, sai vertical |
| Higgsfield `media_import_url` | Só sessão (MCP) | Limite 50 MB |
| Google Drive | Só sessão (MCP) | Até 4000 MB via upload vidIQ; ficheiros de campanha = CAMPANHA — LICENÇA LIMITADA |
| YouTube Data API | Código | Metadados, aspeto e estatísticas; não descarrega vídeo |
| RSS | Código | Vídeo só quando o feed o tem |

## F. Autonomia: o que precisa de sessão ou de humano

- **100 % código** (corre sozinho): descoberta (YouTube API), expansão de fontes, análise (Whisper/AST local), pré-nota, planeamento, produção, QC, registo, recuperação de falhas.
- **Precisa de sessão Claude:**
  - importações vidIQ, Drive e leitura de Metricool (são ferramentas MCP, não chamáveis por código);
  - veredito editorial final (ler a transcrição e confirmar o payoff);
  - revisão AV de momentos visuais.
- **Precisa de ti:**
  - aprovar o lote;
  - publicar;
  - aprovar gastos (R5, créditos);
  - exportar a retenção do TikTok Studio.
- Uma tarefa recorrente diária está **preparada, não criada** (precisa da tua aprovação, ver L).

## G. Métricas

- **Metricool:** dá visualizações, gostos, comentários, partilhas e duração. Retenção e tempo médio (TKPO13/15) vêm **vazios** nesta conta. Base de 25 posts guardada.
- **Retenção:** só pelo TikTok Studio. Processo simples: uma vez por semana, exportar ou preencher um CSV com as colunas `post_id, views, avg_watch_s, completion_pct, new_followers, profile_visits`. Depois `metrics.import_tiktok_csv`.
- **Aprendizagem:** compara grupos (duração, pilar, série, programa, formato) só com n ≥ 8 por grupo, com intervalo de confiança bootstrap a 90 %, sempre marcado "correlação, não causa". Com os dados atuais, **ainda não há conclusões**: n é insuficiente.

## H. Resultados dos testes (ficheiros e números)

**Lote de teste produzido** (pasta `engine/out/` do scratchpad; não são os 6):

| # | Clipe | Modo | Duração | Fonte | QC |
|---|---|---|---|---|---|
| 01 | Robert Irwin × The Graham Norton Show | letterbox | 74,4 s | 1080p | OK: 1080×1920, −17 LUFS, sem pretos, legendas sem buracos |
| 02 | Martin Short × Conan | letterbox | 48,0 s | 1080p | OK |
| 03 | Michael Colyar × Chocolate Sundaes | comedy | 75,5 s | 1080p | OK (re-exportado: o QC visual apanhou a etiqueta cortada "…COME"; corrigido no código) |

**Testes de recuperação**

| Situação | Resultado |
|---|---|
| Fonte indisponível | 4 handles inexistentes → registados, a descoberta continuou |
| Importação recusada | 11.º trabalho vidIQ recusado ("sem créditos cobrados") → reenviado mais tarde, sucesso |
| Ficheiro demasiado grande | Previsto 476 MB → não tentado, alternativa procurada, R5 assinalado para aprovação |
| Sem correspondência / URL inválido | HTTP 403 → FALHOU registado, candidato mantido, rota seguinte → ingestão correta em 1080p |
| Transcrição incompleta | 13 s removidos → QC `captions_ok = False`, buraco [17,0–30,1 s] identificado |
| Fonte 360p | QC `src_ok = False` |
| Falha de exportação | `MD_INJECT_FAIL=produce` → 3 falhas registadas, candidatos intactos; a execução seguinte retomou e produziu os 3 |

**Consumo nesta ronda:**
- YouTube: pesquisa 19/80, geral ~400/9000.
- vidIQ: **0 créditos**.
- Higgsfield: 0.

## I. Limitações que ficam

1. vidIQ, Drive e Metricool só existem dentro de uma sessão Claude. Uma execução sem sessão faz descoberta, análise e produção dos ficheiros já obtidos, mas **não importa vídeo novo**.
2. Episódios longos (> 15 min) chegam a 360p pela rota grátis. Ficam só como reserva, a menos que haja um clipe oficial, um ficheiro no Drive ou que aproves R5.
3. A pré-nota automática subestima momentos visuais (o Irwin teve 15/27 no áudio e 23 na revisão AV). Por isso o veredito final continua a precisar do operador.
4. Retenção indisponível via Metricool: depende do export manual.
5. A deteção de rostos e áreas seguras não é medida por pixel. Os layouts usados são os aprovados (fixos) e a verificação é visual, pela folha de frames.
6. Direitos: tudo continua "DIREITOS POR VERIFICAR". A importação vidIQ **não** é autorização.

## J. Custo

- **Atual: 0 €.** Sem compras, sem créditos gastos.
- **Opcionais (não feitos):**
  - vidIQ `generate_clips`: 9 créditos/min (ex.: Theo Amish = 27 créditos). Sai vertical e reenquadrado.
  - Ficheiros HD no Drive enviados por ti: 0 €.

## K. Processo de operação diária

1. `operate.py discover`: canais base + automáticos, aspeto, ranking.
2. `operate.py queue`: plano de rotas → `mcp_queue.json`.
3. Sessão Claude: importa a fila (vidIQ grátis) → `operate.py ingest` (qualidade real).
4. `operate.py analyse`: transcrição + curva + pré-nota + melhor janela.
5. Operador: lê as transcrições e faz a revisão AV dos visuais → `operate.py verdict`.
6. `operate.py plan --n 6`: lote com regras.
7. `operate.py produce`: render + capa + QC → folhas de frames para verificação.
8. Tu: aprovas e publicas manualmente.
9. Semanal: Metricool + CSV TikTok Studio → `metrics.learn`.

`operate.py status` mostra os estados e as falhas em qualquer momento.

## L. Decisões que precisam da tua aprovação

1. **Lote de teste (3 clipes):** aprovar, ou não, para publicação (Irwin, Martin Short, Colyar).
2. **Theo Von Amish:** gastar 27 créditos vidIQ (R5), ou deixar em reserva.
3. **Tarefa recorrente diária:** criar ou não uma tarefa agendada que corra os passos 1–7 numa sessão e te entregue o lote.
4. **Retenção:** aceitar o export semanal do TikTok Studio (CSV) para alimentar a aprendizagem.
5. **Drive:** se quiseres, enviar ficheiros HD de episódios longos (evita os 360p sem custo).
