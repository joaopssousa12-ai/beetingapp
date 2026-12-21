# Diário — contador
Ler as últimas 10 entradas no início. No fim de cada execução, acrescentar no topo: data, o que fiz, o que encontrei (com números), o que funcionou/falhou, o que passo a fazer diferente.

## 2026-12-21 (tarde): original 03 Yamaguchi produzido (P1 67,1 s, P2 67,4 s)
- Fiz: as 2 partes em 1080×1920/30 fps com voz 14a local (Kokoro am_echo, en-gb, 1.3×; custo 0), noir sépia com silhuetas sem cara e um só acento âmbar, legendas EN, rótulo fixo "AI-GENERATED VOICE & ANIMATION", Hidden Agenda (MacLeod, CC BY) desde o 1.º segundo com ducking, master −18,0 LUFS (picos −3,6/−3,0 dBFS). Scripts: tools/originais/yamaguchi/tts.py, scenes.py, make.py. Entrega: entrega_originais/yamaguchi/ (2 MP4, 2 capas, captions.txt).
- Silêncios: flash (25,1–26,3 s, música a −inf), "Nagasaki" (61,1–64,1 s, música cortada na palavra), janela branca na P2 (22,1–23,4 s, −inf).
- Primeiro plano: P1 homem a fazer a mala com a foto da mulher e do bebé; P2 homem de ligaduras à janela + "NAGASAKI · 9 AUGUST 1945". Nuvem só desenhada, ao longe; rio sem corpos.
- Aprendi: a câmara do render2d sai da imagem com dx/dy grandes (barras pretas); scenes.py tem uma câmara com limites. As legendas a y=1330 tapam o que se desenhar entre 1230–1430: pôr rótulos e carimbos acima.
- Fazer diferente: medir a P1 às 48 h (tempo médio visto e % que passa para a P2) contra o farol (2,3 s) e o Koepcke.

## 2026-12-21: original 03 Yamaguchi (2 partes)
- Fiz: guião de uma história real em 2 partes, "One day left" / "The window turned white": Tsutomu Yamaguchi, o único reconhecido oficialmente como sobrevivente das duas bombas atómicas. P1 232 palavras (≈72 s, ritmo Cooper 3,2 p/s) e P2 234 palavras (≈73 s). Ficheiros: tools/originais/yamaguchi/script.json, storyboard.md e fontes.md.
- Estrutura de 4 passos: alguém por quem torcer (um dia até voltar para a mulher e o bebé) → "Hiroshima, 6 de agosto de 1945" na 2.ª frase → cliffhanger "His home town was Nagasaki." → na P2, o chefe chama-lhe louco e a janela fica branca → a reviravolta: a família sobreviveu porque a mulher saiu à procura de pomada para as queimaduras dele.
- Fontes: History.com, RTÉ, NBC/AP, Biography, Mental Floss e Wikipedia (lidas); Guardian, Independent e Telegraph citados mas bloqueados aqui. Pormenores com uma só fonte forte (rio a nado, túnel, campo de batatas): marcados em fontes.md.
- Aprendi com o farol (2,4 s de média, 0 respostas): primeira frase no acontecimento, sem pergunta ao público no fim; o gancho da P1 é respondido na P2.
- Fazer diferente: escolher histórias em que o cliffhanger é uma palavra que o público 45+ reconhece sozinho (aqui, "Nagasaki"). Não gerei voz nem vídeo e não gastei créditos.

