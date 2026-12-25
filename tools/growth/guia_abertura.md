# Guia de abertura: os primeiros 10 s (Diretor de Arte, 25-12-2026)

São escolhas de edição: onde começa o 1.º segmento e o que se corta. O layout aprovado (C3/L23) não muda.
Dados: curvas de retenção por segundo de 26 clips (`data/quedas_retencao_2026-12-25.json`). [HIPÓTESE forte, n=26]
- Ao 1 s todos os clips estão iguais (~0,91). A capa não decide.
- Perda mediana entre 1 s e 3 s: 0,19 nos clips com ≥10 k e 0,25 nos clips com <3 k.
- Perda mediana entre 3 s e 10 s: 0,19 contra 0,25.
- Depois dos 10 s a perda é igual nos dois grupos (0,135 contra 0,12). **O clip ganha-se ou perde-se nos primeiros 10 s.**
- 27 das 36 quedas acima da média acontecem até aos 11 s, quase todas em clips <10 k. Nos vencedores, as quedas são ≤2 p.p. e aparecem a meio da história.

## 0–3 s: o que TEM de entrar
1. **A premissa e o nome dito em voz alta.** O ideal é o anfitrião a perguntar "Is it true that…", "Tell me the story about <lenda>…" ou "There's a story I heard…". Dos clips >3 k, 9 em 13 abrem assim; dos clips <3 k, só 3 em 13.
2. **Ir buscar essa pergunta antes do segmento.** Procurar nos 30 s anteriores, no `.words.json`. Se a pergunta acabar ≤4 s antes do relato, começar nela.
3. **As primeiras palavras nunca são um pronome sem dono.** Evitar "he used to…", "it started with the little one…", "so we were down in Miami…". Dizer quem é.
4. **Na imagem, quem está pouco importa:** o anfitrião no ecrã não prejudica (5/13 contra 7/13). Importa o que se ouve.

## 3–10 s: o que se CORTA (causas das quedas, por frequência)
| Causa | Exemplo nosso (queda no segundo) | O que fazer |
|---|---|---|
| Contexto, data, local (8) | "It was '62… World's Fair, I was 10" (K. Russell, −9 p.p. aos 5 s); "on the edge of the Black Sea in Bulgaria" (Statham, 7 s) | Cortar. A data entra mais tarde ou não entra |
| Confirmação curta do anfitrião (6) | "That was the White Album." "Right." (Ringo, −17 aos 2 s); "pyrotechnic guy." "Right." (Daltrey, 4–5 s) | Cortar o "Right."/"Yeah." e o pormenor técnico |
| Preâmbulo sem nome (5) | "I remember sneaking into a studio…" (M. Douglas, −17 aos 2 s); "and in the back of the bar…" (Kiefer) | Começar na frase que tem o nome e o acontecimento |
| Anfitrião a contar a história da lenda (4) | Toksvig a ler o anúncio do Moody (−24 aos 2 s); Norton a explicar o Cavill (5 s) | Saltar para a lenda a contar na 1.ª pessoa |
| Preâmbulo longo do anfitrião (3) | "Elvis Presley, who, of course, you idolized, I'm sure" + data da fonte no ecrã (Dolly, −19 aos 2 s) | Ficar só com a parte da pergunta que tem o gancho |
| Hesitação, frase partida (2) | "there were moments where… Really? So I'm, you…" (Ferrell, 10–11 s) | Cortar entre palavras (fim ≥ fim da palavra + 0,3 s) |
Também: lower-thirds ou datas da fonte nos primeiros 2 s (Joel, Dolly, McKellen "@stephensackur") → começar depois ou escolher outro corte.

## 5 aberturas boas (copiar)
1. Crowe/LOTR 231 k, r3 0,75: "Was it Lord of the Rings you turned down?" "Yeah." "And they offered you 10%."
2. Jeff Daniels 123 k, r3 0,72: "Can you tell me a story about Clint Eastwood?" "Clint Eastwood, yes."
3. Springsteen 95 k, r3 0,75: "In terms of Elvis, is the story about Graceland true?"
4. Ferrell 29 k, r3 0,73: "But I heard, is this true, that when you were shooting Elf, you were worried…"
5. Burt Reynolds 11 k, r3 0,72: "There's a story I heard that you and Clint Eastwood were both fired…"

## 5 aberturas más (evitar)
1. Moody 350, r3 0,53: a anfitriã lê "So Captain Moody came onto the PA system…"; o protagonista não aparece (−24 p.p. aos 2 s).
2. M. Douglas 207, r3 0,63: "I remember sneaking into a studio when I needed to visit dad…"
3. Statham 347, r3 0,63: "Yeah, I got a close shave. I mean, we was filming on the edge of the dock…"
4. Dolly 2,7 k, r3 0,61: um preâmbulo longo do Stern e a data "NOVEMBER 15, 2023" no ecrã.
5. Crowe/Gladiator 654, r3 0,68: foto de arquivo e "It started with the little one saying all his friends…"

## Lista de verificação (Caçador/editor antes do render; o Crítico confirma)
- [ ] Nos primeiros 3 s ouve-se o nome da lenda (ou do 2.º famoso) e a premissa.
- [ ] Procurei uma pergunta "is it true / story" até 30 s antes do segmento.
- [ ] Entre os 3 e os 10 s não há datas, locais, "Right."/"Yeah.", 2.ª pergunta nem hesitações.
- [ ] Não há lower-third nem data da fonte nos primeiros 2 s.
- [ ] Se for hook3 (T12b), o texto tem o 2.º nome ou um número.
