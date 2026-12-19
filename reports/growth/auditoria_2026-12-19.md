# Auditoria do Mic Drop — 19-12-2026

## Estado
- Conta: ~616 seguidores; meta 20k até 19-12-2027 (tools/growth/OBJETIVOS.md).
- Publicação autónoma via vidIQ funciona (Kiefer: 9 247 views em <3 h, 23% vê até ao fim).
- Equipa: Maestro + 9 agentes (.claude/agents/). Calendário diário aplicado a 19-12 (ver OBJETIVOS.md).

## Já corrigido nesta auditoria (delegado pelo utilizador)
- Produção passa de 2 em 2 dias para **diária** (14:17), alinhada com o pedido de 5 clips/dia e com a janela de 19–00 h (antes produzíamos ~2,5/dia para uma janela que leva até 6).
- O cron "*/2" falhava na viragem do mês (dia 31 → dia 1); deixou de existir.
- Números e Oráculo passam para a **manhã** (10:47), para informar a produção das 14:17.
- Comentários passam para as **21:43**, quando os vídeos da noite já têm comentários.
- Semanal (seg. 10:23): número de seguidores desatualizado no prompt (201) removido; inclui Embaixador, Contador e arrumação da memória.
- Caçadores (ex-Garimpeiros): ~60% fontes provadas, ~40% fontes novas.

## Problemas encontrados (propostas para aprovação)
1. **Não existe um registo único por vídeo.** Fonte, programa, pessoa, agente que o encontrou, duração, hora, braço do teste, nota do Crítico e views 1 h/24 h/48 h/7 d estão espalhados (clips.json, captions, LEARNINGS). Sem isto não sabemos que agente/fonte traz vencedores. Proposta: `tools/growth/ledger.csv`, preenchido automaticamente.
2. **Memória desarrumada.** LEARNINGS tem 256 linhas com secções de rondas antigas misturadas com regras em vigor. Proposta: reescrever em "Em vigor" (≤15 linhas) / "Testes ativos" / "Histórico".
3. **Regras contraditórias.** REGRAS e skills ainda dizem "nunca publicar/agendar", "sem voz de IA", "só a análise semanal pode ser tarefa automática", "respostas a comentários só com aprovação". As decisões de 19-12 mudaram isto. Proposta: atualizar REGRAS/skills/contexto para refletir as decisões atuais (sem mudar nada de editorial).
4. **Agentes sem memória própria.** Cada execução começa do zero e pode repetir pesquisas. Proposta: diário por agente (`tools/growth/agentes/<nome>.md`: o que procurou, fontes esgotadas, o que resultou) e registo de fontes com resultado (fonte → clips → mediana de views).
5. **Modelo fraco (R² validado 0,26).** Só usa caption, duração e hora. Proposta: acrescentar fonte/programa, tipo de história, tipo de abertura e a velocidade da 1.ª hora (prever às 2 h se um vídeo vai explodir).
6. **Reação lenta aos virais.** O Kiefer fez 9k em 3 h e só reagimos no dia seguinte. Proposta: nas leituras horárias, se um vídeo passar ~3 000 views em 3 h, o Maestro prepara logo uma Parte 2 ou história do mesmo género para a noite seguinte.
7. **Crítico sem calibração.** Proposta: todas as semanas comparar as notas do Crítico com as views reais e ajustar os critérios.
8. **Originais curtos.** Proposta: histórias mais fortes, em 2 partes de ~60–75 s com suspense no fim da Parte 1, publicadas na mesma noite (ex. 19:00 e 22:00); teste de 4 semanas vs clips.
9. **Só TikTok.** Para patrocínios, os números de várias plataformas pesam. Proposta: publicar os mesmos clips também em YouTube Shorts (grátis pelo vidIQ, precisa de ligar o canal). Instagram/Facebook continuam em espera.
10. **Ações no perfil que só o utilizador pode fazer:** fixar os 3 melhores vídeos (Hardy/Bane, Cruise/Newman, Robin Williams) e criar playlists por série (LEGENDS ON LEGENDS, ON SET, ROCK & ROLL TALES). Ajudam a converter visitas em seguidores.
11. **Ficheiros finais só no contentor.** As pastas entrega_* não vão para o git e o contentor pode ser apagado. Os clips agendados ficam na biblioteca do vidIQ; proposta: guardar sempre lá também os que não forem publicados.
