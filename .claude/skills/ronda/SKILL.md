---
name: ronda
description: Skill mestra do Mic Drop. Coordena uma ronda de produção de clips de ponta a ponta (descoberta → edição → capas → QC → entrega), chamando as skills descoberta, edicao e capas por ordem, e semana/estudo-virais quando o pedido o exige. Usar quando o utilizador pede clips ("faz 6 clips", "5 histórias", "2 de cada categoria", "próxima ronda") ou uma ronda completa.
---

# ronda: skill mestra do Mic Drop

Coordena o processo. **Não substitui as outras skills:** antes de cada etapa, chama a skill dessa etapa com a ferramenta `Skill` e segue as instruções que ela carrega.

## Passo 0: carregar as regras (sempre, antes de tudo)

1. Ler `.claude/skills/ronda/REGRAS.md` por inteiro: prioridades N0–N6, protocolo de conflitos, decisões do utilizador e conflitos conhecidos.
2. Ler as fontes de que a ronda vai depender, sem confiar só na memória da conversa:
   - `MIC_DROP_DIRETRIZES.md` (05-12-2026);
   - `tools/growth/LEARNINGS.md`;
   - `tools/discovery/autopilot/series.json`;
   - o relatório da ronda anterior (`MIC_DROP_RONDA*.md`) e o último `reports/growth/semana_*.md`, se existirem.
3. **Consultar as aprendizagens (REGRAS §3.8):** no LEARNINGS, a secção "Ciclo de aprendizagem":
   - "Aplicar na próxima ronda";
   - "Registo de experiências" (testes ativos e por ler);
   - "Padrões de virais".
   - **Dados desatualizados:** se o último relatório semanal tem mais de 7 dias, ou há testes no estado "ler", chamar primeiro `Skill("semana")`. É só leitura e não tem custo.
   - **Estudo de virais antigo:** se tem mais de ~4 semanas, propor ao utilizador uma atualização gratuita com `Skill("estudo-virais")`.
4. Se uma instrução do pedido atual contradiz uma regra: aplicar o protocolo de conflitos do REGRAS.md (identificar, classificar, seguir o nível mais alto, não inventar, reportar).

## Passo 1: verificação prévia do pipeline (sem alterar nada)

O pipeline está no repositório, em `tools/pipeline/` (`P`). Ver o `README.md` dessa pasta. Confirmar que está pronto:

```bash
P=/home/user/beetingapp/tools/pipeline
bash $P/check_env.sh        # dependências, modelos, fontes, selo, clips.json e transcritor; tem de acabar em "PIPELINE PRONTO"
```

- **Se faltarem o OpenCV ou o faster-whisper:** correr `bash $P/setup_deps.sh` (aprovado a 10-12: instala só o que falta, em versões fixas) e repetir o `check_env.sh`.
- **Se faltar outra peça:** parar e reportar ao utilizador o que falta. **Não alterar o comportamento** do pipeline sem autorização (N0, alterações estruturais).
- **Media:** as fontes vão para `$P/engine/src/`, que está fora do git.
- Determinar o número da ronda: `ls /home/user/beetingapp | grep entrega_ronda` → N = maior + 1.

## Passo 2: interpretar o pedido

| Pedido | Composição |
|---|---|
| Sem detalhe ("faz 6 clips") | **Histórias genuinamente interessantes primeiro.** Se as melhores forem todas histórias, o lote é só histórias. As Categorias 1 e 2 só entram com momentos genuinamente fortes. **Sem quotas mínimas** e sem obrigação de street interview (N1 10-12). As categorias são apenas classificações |
| Nomeia uma categoria oficial ou de história | Concentrar a pesquisa nela, sem deixar de aceitar uma história excelente que não encaixe |
| "Histórias" | Cativantes e interessantes, de todos os géneros: também leves e engraçadas, não só temas sombrios |

- **Posicionamento (REGRAS 3.0):** entretenimento com histórias extraordinárias e momentos cativantes, com variedade de géneros. A descoberta segue a **orientação 70/30** (~70% da pesquisa perto dos padrões dos nossos vencedores, ~30% em temas, formatos e fontes novos). É orientação de pesquisa, não quota de publicação.
- As **4 categorias de histórias** (SEPARATED & REUNITED, SCAM STORIES, TV LEGENDS, MONEY TWISTS) são **classificações e instrumentos de descoberta**, não séries de publicação: sem quotas, não limitam a pesquisa, e cada clip pode ter várias ou nenhuma (REGRAS 3.1, C17). Cada clip fica numa categoria oficial.
- **Originals** (TOP 5, WHO WINS?, THE MIC DROP LIST, RANKED): **não entram nas rondas por defeito.** Só quando o utilizador pedir ou aprovar um conceito, com testes próprios (originais com voz 14a desde 19-12) e sem narração (REGRAS 3.0, C15, C16).
- **Critério de escolha:** a qualidade e o potencial de retenção e crescimento da história.
  - **Preferência ligeira** por histórias que interessem ao público mais maduro que temos (45+, Reino Unido).
  - **Objetivo: ≥50% dos clips com "40+ appeal"** (REGRAS 3.1, 4.ª decisão, C14). Classificar cada clip como 40+ appeal, Broad appeal ou Younger appeal. Nunca escolher uma história inferior para cumprir a percentagem; se não se atingir, dizer quanto e porquê.
  - Os 45+ **não são requisito nem limite**: não excluir histórias com potencial para públicos mais jovens (N1 10-12).
- **Plano de testes da ronda (REGRAS §3.8):**
  - escolher **no máximo 2 testes**, a partir das hipóteses do LEARNINGS e das propostas da `semana` e da `estudo-virais`;
  - **não repetir** um teste já concluído (no "Registo" ou no "Histórico") sem uma justificação escrita (REGRAS §3.8);
  - cada teste tem **uma variável** e um conjunto de clips designados; os outros clips servem de comparação;
  - aplicar a todos os clips as aprendizagens **ativas** [CONFIRMADO] em "Aplicar na próxima ronda". As ultrapassadas e as rejeitadas não se aplicam;
  - **nunca escolher uma história mais fraca para servir um teste.**
- **Volume:** o número pedido é um **máximo**. Produzir todas as histórias que cumprem os critérios de qualidade, até esse número. **Se só 5 de 6 cumprirem, entregar 5** e dizer porquê. **Nunca completar o lote com uma história mais fraca** (N1 10-12, C13).

## Passo 3: descoberta → chamar a skill `descoberta`

`Skill("descoberta")` e seguir as instruções. **Resultado esperado:** uma lista **interna** de candidatos validados, cada um com:
- fonte HD;
- link;
- intervalo da história;
- categoria oficial e categoria(s) de história (0, 1 ou várias);
- linha de pesquisa (padrão vencedor ou exploração);
- estado de direitos.

**Não se entrega ao utilizador uma lista de ideias** (Diretrizes §5).

## Passo 4: edição → chamar a skill `edicao`

`Skill("edicao")` para cada candidato. Inclui:
- transcrição e escolha dos segmentos (abertura no acontecimento, nunca cortar o essencial);
- decisão de Parte 1/2;
- hook e legendas;
- render e QC técnico.

## Passo 5: capas → chamar a skill `capas`

`Skill("capas")` para cada clip. Inclui:
- frame de meio corpo nítido, com a pessoa certa e cor natural;
- verificação em tamanho real;
- verificação na grelha do perfil.

A capa é o primeiro frame do vídeo: se a capa mudar depois do render, a skill `capas` explica como re-renderizar o início **apenas de clips ainda não aprovados**.

## Passo 6: QC final e entrega

1. **Verificar todos os clips:**
   - folha de frames;
   - loudness −18 LUFS (±0,5);
   - duração, com o vídeo e o áudio alinhados (diferença ≤0,2 s);
   - legendas revistas;
   - capa verificada.
2. **Copiar** de `tools/pipeline/prod/final/` para `/home/user/beetingapp/entrega_rondaN/` (clips na raiz; `capas/R{N}_{NN}_capa.jpg` + `capas/grelha_R{N}.jpg`).
3. **Registar os testes:** no LEARNINGS, em "Registo de experiências", acrescentar os ficheiros de cada teste, com o estado "ativo" e a data de leitura (+7 dias depois da publicação).
4. **Git:** acrescentar `entrega_rondaN/` ao `.gitignore`, fazer commit (com as linhas de atribuição pedidas pelo sistema) e push para o branch de trabalho.
5. **Enviar** os ficheiros ao utilizador (`SendUserFile`).
6. **Mensagem de entrega** em português europeu, no formato N1 3.5, por clip:
   - nome e categoria oficial (+ categoria de história, se houver; não forçar);
   - pessoa e fonte original;
   - link;
   - ficheiro;
   - duração;
   - hook;
   - caption EN;
   - QC;
   - direitos;
   - **teste:** ID e variante (ou "—"), e as aprendizagens aplicadas;
   - **appeal:** 40+ appeal, Broad appeal ou Younger appeal. No fim, a % de 40+ appeal da ronda.

   Sem relatório estratégico. Acrescentar só, se existirem:
   - **Problemas reais**, de forma objetiva.
   - **Conflitos encontrados**, conforme o protocolo do REGRAS.md.

## As 6 skills e a função de cada uma (usar sempre a skill da etapa)
| Skill | Função |
|---|---|
| `ronda` | Coordena; nunca faz o trabalho das outras sem as chamar |
| `descoberta` | Encontra e valida histórias e fontes (variedade, 70/30, vencedores, direitos) |
| `edicao` | Cortes, hook, legendas, partes, render e QC |
| `capas` | Frame, capa v2 e verificações |
| `semana` | Números, vencedores, testes e plano |
| `estudo-virais` | Padrões de fora, como hipóteses e propostas |

## Quando chamar as outras skills
- `Skill("semana")`: se o utilizador pede números, um balanço ou o plano da semana, ou se a ronda precisa dos resultados recentes para escolher temas e atualizar os vencedores de referência.
- `Skill("estudo-virais")`: se o utilizador pede análise de concorrentes ou tendências. Também quando a descoberta não encontra candidatos suficientes, mas só com custo zero; créditos pagos só com aprovação.

## Nunca
- Publicar ou agendar fora do passo de agendamento via vidIQ (REGRAS «Atualização 19-12»); criar tarefas automáticas novas sem aprovação.
- Alterar clips ou capas já aprovados.
- Mudar a bio, o nome ou a identidade visual.
- Usar narração ou voz de IA em clips de terceiros.
- Gastar créditos pagos sem aprovação.
- Alterar regras editoriais sem autorização. Se os dados sugerirem uma mudança, propô-la à parte.
