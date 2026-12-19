# Objetivos do Mic Drop (definidos pelo utilizador a 19-12-2026)

**Meta a 1 ano (até 19-12-2027): 20 000 seguidores, views consistentes, 1.º patrocínio/publicidade → começar a ganhar dinheiro.**
Ponto de partida 19-12-2026: ~616 seguidores.

| Marco | Data | Seguidores | Também |
|---|---|---|---|
| M1 | 28-02-2027 | 2 000 | mediana de views por vídeo ≥ 1 000; vencedor do T-ESP adotado |
| M2 | 31-05-2027 | 5 000 | media kit v1; 1 formato original com resultados ≥ clips |
| M3 | 31-08-2027 | 10 000 | elegibilidade TikTok One / Creator Marketplace verificada; 10+ marcas contactadas (com aprovação) |
| M4 | 19-12-2027 | 20 000 | 1.º patrocínio pago |

Ritmo necessário: ~1 600 seguidores/mês em média (crescimento composto: mais lento no início).

## Equipa (agentes em .claude/agents/)
| Nome | Agente | Função | Quando |
|---|---|---|---|
| **Maestro** | sessão principal | Coordena, decide, edita clips (pipeline), publica, regras e objetivos | sempre |
| **Radar** | scout-virais | O que está viral AGORA no TikTok no nosso nicho | manhã 10:47 |
| **Caçadores** ×4 | descobridor | Histórias de lendas em podcasts/talk shows, ~60% em fontes provadas e ~40% em fontes novas (faixas: talk shows UK · talk shows US · podcasts · música/desporto) | produção 14:17 |
| **Pioneiro** | explorador | Território novo fora das lendas, 1–2 testes por ronda | produção 14:17 |
| **Oráculo** | analista | Modelo de previsão, testes, velocidade/canibalização | manhã 10:47 + seg. 10:23 |
| **Crítico** | critico | Revisão de qualidade e veto antes de publicar | produção (antes de publicar) |
| **Anfitrião** | comunidade | Comentários e pedidos do público | noite 21:43 |
| **Contador** | originais | Histórias originais (animação + narração) | seg. 10:23 |
| **Embaixador** | patrocinios | Media kit, marcas, monetização | seg. 10:23 |

Porque não mais: a YouTube API dá ~100 pesquisas/dia; 5 descobridores × 12 + Radar já usam a maior parte. Mais agentes = mais repetição, não mais histórias. Rever se a quota ou os resultados mudarem.

Cada relatório semanal compara os números com o marco seguinte e diz se estamos à frente ou atrás.

## Calendário automático (hora do Luxemburgo, definido pelo Maestro a 19-12)
| Hora | Tarefa | Quem |
|---|---|---|
| 10:47 diário | Números + briefing para a produção | Oráculo, Radar |
| 14:17 diário | Produção de até 5 clips e agendamento | Caçadores ×4, Pioneiro, Crítico, Maestro |
| 19:07–00:07 de hora a hora | Leituras para o teste de espaçamento (silencioso) | — |
| 19:00–00:00 | Janela de publicação | vidIQ |
| 21:43 diário | Comentários dos vídeos da noite | Anfitrião |
| segunda 10:23 | Revisão semanal, media kit, guiões originais, arrumação da memória | Maestro, Embaixador, Contador |


## Como a equipa comunica (desde 19-12, auditoria aprovada)
- **Quadro** `tools/growth/quadro.md`: cada agente lê no início e escreve no fim (De → Para). O Maestro arruma em cada execução.
- **Diários** `tools/growth/agentes/<nome>.md`: memória de cada agente entre execuções (o que fez, o que aprendeu).
- **Dentro de uma execução**, os agentes em paralelo devolvem resultados ao Maestro, que decide. Entre execuções agendadas não há conversa em tempo real: o quadro e os diários são a ponte.
- **Dados comuns:** `ledger.csv` (um vídeo por linha, quem o encontrou, nota do Crítico, views 1 h/24 h/48 h/7 d), `data/fontes.csv` (programa → mediana), `LEARNINGS.md` "Em vigor".
- **Alerta de viral:** leitura horária → quadro "Urgente" → produção do dia seguinte faz Parte 2/história parecida.
