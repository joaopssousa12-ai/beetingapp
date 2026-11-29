# MIC DROP: investigação de alternativas ao sistema de conteúdo

**Data:** 29/11/2026. Todas as páginas foram consultadas nesta data.

**Ponto de partida:** a auditoria ao vidIQ (`MIC_DROP_AUDITORIA_VIDIQ.md`). Não a repito aqui.

**O que não fiz:**
- não criei contas;
- não comprei nada nem gastei créditos;
- não instalei conectores nem mexi nas ferramentas existentes;
- não publiquei nem agendei nada.

**Marcadores usados:**
- **[V]** = verificado por mim nesta data, na fonte oficial ou com um teste.
- **[T]** = fonte de terceiros, não confirmada na fonte oficial.
- **[?]** = não consegui confirmar.

---

## 0. Conclusão curta

1. **O ponto fraco do sistema não está na descoberta nem na transcrição.** Essas duas partes já funcionam sem custo:
   - pesquisa no YouTube + avaliação pelo Claude segundo o Brief e o Playbook;
   - Whisper large-v3-turbo local, com verificação de energia nos cortes.

   **O ponto fraco são os ficheiros originais e os direitos.** Hoje, todos os vídeos produzidos estão com os direitos *por verificar*. O acesso técnico que temos aos vídeos **não é uma autorização**.
2. **Nenhuma ferramenta de análise, outliers ou transcrição resolve os direitos.** Só há duas formas de os resolver:
   - **ficheiros fornecidos pelo titular**, através de campanhas de clipping ou de programas do próprio criador;
   - **autorização escrita direta** do titular.
3. **As campanhas do Content Rewards (CR) dão uma licença limitada, não um catálogo.** Os termos oficiais dos clippers (§17.1) dizem que a marca dá *"a limited, revocable, non-exclusive license to use that footage **only to create and post the Campaign's Clip**"* [V].
   - Ou seja, não podemos guardar esses ficheiros para os reutilizar fora da campanha.
   - Além disso, a marca fica com uma licença **perpétua e sublicenciável** sobre o nosso clip, incluindo para publicidade (§17.3) [V].
4. **A melhor combinação:**
   - manter o pipeline atual;
   - juntar-lhe **duas vias autorizadas de ficheiros**: campanhas CR de comédia e podcasts, escolhidas a dedo; e pedidos de autorização direta, com rascunhos no Gmail e receção pelo Google Drive. Os dois conectores já estão ligados;
   - trocar a pesquisa por raspagem pela **YouTube Data API**, que é gratuita mas precisa de uma chave tua.

   O custo mensal fica em **0 €**. As subscrições (Podscan, OutlierKit) só se justificam quando houver um problema concreto que resolvam, e hoje não há.

---

## 1. Resumo das melhores alternativas

| # | Alternativa | Que problema resolve | Veredicto |
|---|---|---|---|
| 1 | **Autorização direta** (Gmail para pedir, Drive para receber) | Direitos de catálogo próprio, com ficheiros na qualidade original | ✅ É a melhor via de direitos. É lenta e depende de respostas. |
| 2 | **Content Rewards**, campanhas de comédia e podcast | Ficheiros fornecidos pelo titular e algum rendimento | 🟡 Útil, mas a licença só cobre a campanha. Hoje há poucas campanhas de comédia (ver §3). |
| 3 | **YouTube Data API v3** | Descoberta estruturada (pesquisa, estatísticas, canais) sem raspar a página | ✅ Gratuita. Precisa de uma chave tua. |
| 4 | **Whisper local** (o que já usamos) | Transcrição com tempos por palavra | ✅ Mantém-se. Nenhuma API paga traz um ganho que se note. |
| 5 | **Podscan** (MCP oficial) | Pesquisa em transcrições de podcasts em áudio, útil para o Pilar 4 | 🟡 Opcional. Não dá ficheiros de vídeo. 100 $/mês. |
| 6 | **OutlierKit** (MCP e API) | Encontrar vídeos que rendem muito acima da média do canal | ⚪ Não é necessário. A descoberta não é o nosso ponto fraco. |
| 7 | **vidIQ Free** | Já está ligado. O import é grátis. | 🟡 Mantém-se para tarefas pontuais. O import **não é autorização**. |
| 8 | Licenciamento UGC (Jukin, Storyful) | Licenças de vídeos virais amadores | ❌ Não serve: não tem stand-up nem talk shows profissionais. |
| 9 | Redes de marca (FindClout e afins) | Campanhas pagas por comediantes | ⚪ A elegibilidade de um operador fora dos EUA está por confirmar [T]. |
| 10 | APIs de transcrição (AssemblyAI, Deepgram) | Separação de oradores na nuvem | ⚪ Não compensam: a chave e a faturação dão mais trabalho do que o ganho. |

---

## 2. Tabela comparativa completa

| Ferramenta | Função principal | Integração Claude | Descoberta | Transcrição | Ficheiros originais | Direitos | Qualidade | Custos | Limitações | Adequação |
|---|---|---|---|---|---|---|---|---|---|---|
| **Pipeline atual** (ytsearch_rel.py + Whisper + prod.py) | Pesquisa, transcrição, produção e QC | Direta: corre neste ambiente | Média: raspagem da página de resultados, frágil | Alta: turbo e large-v3, tempos por palavra, verificados com rms.py | Não resolve | Não resolve | 1080×1920, −18 LUFS, já validado | 0 € | A raspagem pode partir. A transcrição local é lenta (CPU). | **Manter: é o núcleo** |
| **YouTube Data API v3** | Metadados oficiais: pesquisa, vídeos, canais | API que o Claude chama com curl. Falta uma chave guardada como segredo do ambiente. | Alta e estável. search.list tem um limite próprio de 100 chamadas/dia, a 1 unidade cada; o resto usa 10 000 unidades/dia [V, corrigido a 29/11] | Não: as legendas de vídeos de terceiros não estão abertas [?] | Não | Não | — | 0 € (quota grátis) | ~100 pesquisas por dia. Precisa de um projeto Google Cloud. | **Adotar** |
| **Content Rewards** | Marketplace de campanhas de clipping | Nenhuma: não há MCP nem API pública conhecida. O Claude só lê páginas públicas. | Lista pública de campanhas, legível sem login [V] | Não | **Sim: a marca fornece o material** | **Licença limitada à campanha, revogável** (§17.1) [V] | Depende do material (Drive, Dropbox) | Entrada grátis. 10 % sobre os pagamentos CPM [V] | Briefs ditam tags e sons. Quotas de submissão. Sem comédia hoje (ver §3). | **Usar com seleção** |
| **Autorização direta** (Gmail + Drive) | Pedir e receber autorização e ficheiros | **Conectores Gmail e Google Drive já ligados.** O Drive já foi usado (Jo Koy). | — | — | **Sim: o titular envia** | **A melhor: licença escrita própria** | Original | 0 € | Lenta e incerta. Precisa de um modelo de pedido e da tua aprovação antes de enviar. | **Adotar como via principal de direitos** |
| **Podscan** | Pesquisa e alertas em 4 M de podcasts e transcrições | **MCP oficial** (https://podscan.fm/mcp), OAuth [V] | Alta para podcasts em áudio | Sim (transcrições próprias; o formato dos tempos está por confirmar [?]) | **Não: só áudio e texto** | Não | — | Premium 100 $/mês, 2000 pedidos/dia; Professional 200 $; teste de 10 dias sem cartão [V] | Não dá vídeo. Precisa de conta. | **Opcional (cenário C)** |
| **OutlierKit** | Vídeos fora da curva e análise de concorrência | **MCP e API** (Bearer token) [V] | Alta (outliers) | Não confirmado | Não | Não | — | Hobby 29–49 $/mês, 100 créditos; Pro 49–79 $/mês, 500 créditos, "MCP server & API access"; teste com 30 créditos [V] | Créditos por pedido (2 a 10). Precisa de conta. | **Não necessário agora** |
| **vidIQ Free** (MCP ligado) | Pesquisa, import, publicação | **MCP já ligado** | Média. As ferramentas pagas falham ("Not enough credits"). | Paga (créditos) | Import técnico grátis | **Não é autorização.** A própria ferramenta diz "Only import videos the user owns or may reuse." | Varia com a duração | 0 €, 0/150 créditos até 19/12 | ~10 jobs em paralelo | **Manter só para tarefas pontuais** |
| **AssemblyAI** | Transcrição na nuvem | API com chave (não procurei MCP oficial) | — | Alta, com separação de oradores | — | — | — | ~0,21 $/h + 0,02 $/h de separação [T] | Chave e faturação. Envia áudio para fora. | **Não compensa** |
| **Deepgram Nova-3** | Transcrição na nuvem | API com chave | — | Alta | — | — | — | ~0,0043 $/min; separação ~0,002 $/min [T] | Idem | **Não compensa** |
| **Jukin Media** | Licenciamento de vídeos virais | Nenhuma | Catálogo próprio | — | Sim, mediante licença | Licença paga por canal (49 $, 99 $ ou 299 $ em 2020) [T] | — | Por vídeo | Só vídeos amadores, não comédia profissional | **Abandonar** |
| **FindClout** | Rede de páginas pagas por marcas e comediantes | Nenhuma | — | — | Fornecidos pela campanha | Material aprovado pela equipa do comediante [T] | — | Teto de CPM 0,20 $ [T] | Operadores "real Americans" com KYC [T] | **Fora de alcance [?]** |
| **Apify** (outlier actors) | Raspagem de outliers | API e MCP do Apify | Média | — | — | — | — | Pago por execução [?] | Raspagem por terceiros: mesma fragilidade de termos | **Não usar** |

> Não dou pontuações numéricas. A coluna "Adequação" resume o encaixe com os critérios do Mic Drop.

---

## 3. Clipadoo e Content Rewards: análise sem assumir que servem

### 3.1 O que o relatório de 22/11 (era Clipadoo) já mostrava
- **Autorização não é distribuição.** Vários clips de campanhas com licença tiveram **0 visualizações no Instagram** por causa da penalização a conteúdo "não original" e a contas agregadoras: Kitsch, Concessions e Jo Koy já publicados pela Netflix.
- **Publicar no TikTok por API dá 0 visualizações.** Só funciona à mão. Isto já é a nossa regra.
- **Os briefs limitam a edição:** som oficial obrigatório (Weeknd, Lainey); proibição de alterar a imagem (Concessions); quotas de clips por aprovar (Jo Koy).
- **As campanhas eram sobretudo de música e de marcas.** A única de comédia foi o Jo Koy, e o especial já estava publicado pela Netflix.

### 3.2 Termos oficiais atuais (lidos em contentrewards.com/terms-of-service/clippers) [V]

| Cláusula | O que diz | O que significa para nós |
|---|---|---|
| §17.1 | Licença **limitada, revogável e não exclusiva**, "**only to create and post the Campaign's Clip**" | **Não serve para construir catálogo.** Os ficheiros não podem ser reutilizados fora da campanha. |
| §17.2 | O clipper garante que limpou **todos os direitos de terceiros** (música, etc.) | O risco da música (ex.: Phil Collins) fica do nosso lado. |
| §17.3 | Depois da aprovação, damos à marca e ao CR uma licença **perpétua, mundial, sem royalties e sublicenciável**, incluindo publicidade | A nossa edição, com a marca Mic Drop, pode ser usada pela marca em anúncios. |
| Instruções | "All campaign instructions must be followed exactly" | Tags, hashtags, sons e formato vêm do brief. A liberdade editorial varia de campanha para campanha. |
| Limites | Submissões pendentes, rejeitadas e apagadas contam para o limite | Repete-se o problema do Jo Koy. |
| Pagamento | CPM sobre as views do nosso post; 10 % de comissão; levantamento pelo Whop | Rendimento possível, mas incerto. Mediana de 1,09 $/1k em 707 campanhas [T]. |

### 3.3 Teste real (29/11): a lista pública de campanhas
- Li a página https://contentrewards.com/discover sem login. A parte que carrega sem JavaScript é parcial.
- **"comedy", "comedian" e "stand-up" aparecem 0 vezes.**
- Há campanhas de podcasts: "Podcast Clipping | Patricia AI App" (1,50 $/1k), "MAYDAY PODCAST" (0,50 $/1k), "Let Him Mansplain Podcast" (0,50–1 $/1k), "It's Personal Podcast" (2 $/1k).
- Não consegui confirmar se algum destes é de comédia. Os briefs só se veem com conta.
- A maioria das campanhas visíveis é de GTA 6, música e marcas. O **The Clip Ship** aparece como **organizador de campanhas dentro do CR** (GTA 6, música, edits), não como plataforma à parte [V]. Não encontrei campanhas de comédia dele.

### 3.4 Avaliação para o Mic Drop

| Critério | CR, em geral | Notas |
|---|---|---|
| Criadores e fontes de comédia | Poucos hoje | Varia de semana para semana. Precisa de monitorização. |
| Escolher livremente os momentos | Normalmente sim, dentro do material fornecido | Depende do brief |
| Editar com a identidade Mic Drop | Normalmente sim | Alguns briefs proíbem alterações |
| Publicar nos nossos canais | Sim: é o próprio mecanismo | — |
| TikTok, Instagram, YouTube | Varia por campanha | — |
| Exclusividade, tags, hashtags | Definidas pelo brief | Pode chocar com a marca |
| Duração e formato | Definidos pelo brief | — |
| Guardar e reutilizar ficheiros | **Não** (§17.1) | — |
| Pagamento | CPM, com 10 % de comissão | — |
| Custo para participar | 0 € | — |

**Conclusão:**
- O CR é uma **autorização limitada à campanha**, não uma licença de catálogo.
- Serve como **fonte complementar**, desde que três condições se verifiquem:
  1. a campanha é de comédia ou de um podcast compatível com os 4 pilares;
  2. o brief permite a nossa edição;
  3. não obriga a sons ou tags que mudem a marca.
- **Não substitui** uma via de direitos própria.
- **Clipadoo:** mantém-se no mínimo, e não deve ser modelo para o Mic Drop.

---

## 4. Melhor para descoberta

- **YouTube Data API v3 (gratuita)** em vez da raspagem.
  - Dá pesquisa por canal ou termo, estatísticas (views, likes, duração) e listagens de canais oficiais.
  - **[Corrigido a 29/11]** search.list tem um **limite próprio de 100 chamadas/dia**, a 1 unidade cada, e cada página adicional conta como chamada. Os outros endpoints partilham **10 000 unidades/dia**; videos.list custa 1 [V].
  - Na versão anterior estava "100 unidades por pesquisa". Estava errado.
- **O que é preciso para ligar:**
  1. Crias um projeto no Google Cloud e ativas a API. Gera uma chave.
  2. Guardas a chave no **formulário seguro do ambiente**, nunca no chat. Eu peço-a com a ferramenta de credenciais, só com a tua aprovação.
  3. Eu escrevo um script de ~50 linhas que substitui o ytsearch_rel.py.

  Não é preciso OAuth.
- **Podscan** só para o Pilar 4, quando a pesquisa for por temas falados ("worst job", "met a celebrity") dentro de podcasts. É a única via com pesquisa em transcrições de terceiros em grande escala e com MCP oficial.

---

## 5. Melhor para transcrição e momentos

- **Manter o Whisper local** (large-v3-turbo, e large-v3 nos casos duvidosos) com verificação por rms.py.
  - Já dá tempos por palavra, custa 0 € e o áudio não sai do ambiente.
  - Já sabemos onde falha: os tempos ao nível da frase, que corrigimos com a energia do áudio.
- **APIs na nuvem** (AssemblyAI ~0,21 $/h, Deepgram ~0,0043 $/min [T]):
  - a única vantagem real é a **separação de oradores**, útil em podcasts com 3 ou mais pessoas;
  - não justifica criar conta, chave e faturação;
  - se for preciso, há separação de oradores open-source (pyannote), mas também exige aceitar termos no Hugging Face. Não o fiz.
- **Identificar momentos:** continua a ser o Claude a ler a transcrição e a avaliar pelo Brief e pelo Playbook. Nenhuma ferramenta de "auto-clip" conhece os nossos critérios: setup e payoff completos, 4 pilares, vetos.

---

## 6. Melhor para aquisição autorizada

1. **Autorização direta (via principal).** O pedido segue para:
   - o canal oficial ou o podcast (Modern Wisdom, Off Menu, Hamish & Andy, etc.);
   - ou o agente ou a editora do comediante.

   O pedido diz o que queremos: clips verticais editados, com crédito, nos nossos 3 canais, sem monetização direta se for preciso.

   **Integração real:**
   - **Gmail:** eu preparo o rascunho, tu aprovas e envias. Não envio nada sem autorização.
   - **Google Drive:** o titular partilha uma pasta e eu descarrego pelo conector, que já usámos com o Jo Koy.

   O resultado é uma licença escrita que guardamos, com ficheiros na qualidade original.
2. **Content Rewards**, campanhas de comédia e podcast, escolhidas a dedo (§3).
3. **Programas do próprio criador.** Alguns podcasts e comediantes têm programas de clippers com material na Drive. Não encontrei nenhum programa oficial de comédia aberto, verificável a 29/11 [?].
4. **Não recomendo:**
   - descarregar com ferramentas que contornem proteções (yt-dlp e afins);
   - usar o import do vidIQ como se fosse autorização;
   - licenciamento UGC (Jukin), que não tem este tipo de conteúdo.

---

## 7. Integrações reais com o Claude (o que funciona hoje e o que falta)

| Ferramenta | MCP | Conector | API pública | Pesquisar | Transcrição | Ficheiros | Mover para produção | Autenticação | Funciona já? |
|---|---|---|---|---|---|---|---|---|---|
| Google Drive | ✅ ligado | ✅ | ✅ | ✅ | — | ✅ download | ✅ (já feito) | OAuth (já feito) | **Sim** |
| Gmail | ✅ ligado | ✅ | ✅ | ✅ | — | Anexos | ✅ | OAuth (já feito) | **Sim** (rascunhos) |
| vidIQ | ✅ ligado | ✅ | — | ✅ (limitado) | Paga | Import técnico | ✅ | OAuth (já feito) | Sim, com limites |
| YouTube Data API | — | — | ✅ | ✅ | ❌ (terceiros) | ❌ | — | Chave | **Falta a chave** |
| Podscan | ✅ oficial | — | ✅ | ✅ | ✅ (texto) | ❌ vídeo | — | OAuth e conta | Falta a conta e a ligação |
| OutlierKit | ✅ | — | ✅ | ✅ | ? | ❌ | — | Conta e Bearer | Falta a conta (Pro) |
| Content Rewards | ❌ | ❌ | ❌ conhecida | Página pública | — | Pela Drive ou Dropbox da campanha | Pelo conector Drive, se for Drive | Conta tua | Parcial: tu entras, eu leio o brief que me mandares |
| AssemblyAI, Deepgram | ? | — | ✅ | — | ✅ | — | — | Chave e faturação | Falta a chave |

**"Ter API" não é o mesmo que "estar integrado".**
- **YouTube Data API:** para funcionar é preciso guardar a chave como segredo do ambiente e escrever o script. É trabalho meu de ~1 hora, depois de teres a chave.
- **Podscan:** é preciso adicionar o MCP como conector na claude.ai (OAuth com a tua conta). O conector fica ligado à sessão.

---

## 8. Três cenários de custo

| | **A: 0 € extra** | **B: custo baixo** | **C: o melhor possível** |
|---|---|---|---|
| Ferramentas | Pipeline atual + YouTube Data API (grátis) + Gmail e Drive (pedidos de autorização) + CR selecionado + vidIQ Free | A + **OutlierKit Hobby ou Pro** *ou* teste de 10 dias do Podscan, para validar | A + **Podscan Premium** + OutlierKit Pro + licenças negociadas diretamente |
| Custo mensal | **0 €** | **~29–79 $** (OutlierKit) [V] | **~180 $** (100 $ Podscan + 79 $ OutlierKit) **+ licenças** (valor negociado; não invento) |
| Prós | Resolve o ponto fraco real (direitos) sem gastar. Tudo integrado. | Descoberta de outliers mais rápida | Descoberta máxima no Pilar 4. Catálogo com licenças. |
| Limites | Autorizações lentas. Descoberta manual. | **Não resolve direitos nem ficheiros** | Custo alto para uma página nova sem receita |
| Autonomia do Claude | Alta. Tu só aprovas os envios e os teus logins. | Alta | Alta |
| Qualidade dos ficheiros | Original (Drive ou campanha) | Igual a A | Original |
| Estado dos direitos | **Autorizado** nos ficheiros recebidos. Por verificar no resto. | Igual a A | Autorizado |

**Recomendação:** cenário **A** já. Passar ao B ou C só se, ao fim de 2 a 3 semanas, a descoberta se tornar o fator que nos limita. Hoje não é.

---

## 9. Fluxo de trabalho recomendado

| # | Passo | Quem | Ferramenta |
|---|---|---|---|
| 1 | Descobrir fontes e candidatos | Claude | YouTube Data API (ou ytsearch até haver chave) + CR público; Podscan no cenário C |
| 2 | Identificar momentos | Claude | Whisper sobre um excerto de baixa resolução, só para avaliação editorial |
| 3 | Transcrição e tempos | Claude | Whisper turbo/large + rms.py |
| 4 | Avaliar pelo Brief e pelo Playbook | Claude | Ficha de 17 campos, 4 pilares, vetos |
| 5 | **Obter ficheiros por via autorizada** | Claude prepara, **tu aprovas** | Rascunho no Gmail para o titular, receção pela Drive; ou brief CR que me mandas |
| 6 | Produzir | Claude | prod.py |
| 7 | QC | Claude | qc.py, joins.py, music.py, vsheet.py |
| 8 | Entregar vídeos, capas e legendas | Claude | Envio de ficheiros (vídeos primeiro, legendas por ordem) |
| 9 | Aprovar | Tu | — |
| 10 | Publicar à mão | Tu | Apps nativas |

**Mudança-chave:** o passo 5 passa a ser **uma condição** para o passo 6.
- Só vai para produção "com direitos" o que tiver autorização ou campanha.
- O que não tiver autorização fica marcado como **"direitos por verificar"**, e a decisão de risco é tua.

---

## 10. As 3 ferramentas a testar primeiro

Testei cada uma contra as 6 perguntas pedidas.

| Pergunta | 1. Autorização direta (Gmail + Drive) | 2. Content Rewards | 3. YouTube Data API |
|---|---|---|---|
| Descobrir um podcast | — (o pedido parte da descoberta) | Parcial: lista pública [V] | Sim, com chave. Sem chave → 403 [V em 28/11] |
| Encontrar um momento | Pela nossa transcrição | Pela nossa transcrição, sobre o material da campanha | Não (só metadados) |
| Transcrição e tempos | Whisper local ✅ | Whisper local ✅ | Não |
| Ficheiro original em boa qualidade | ✅ se o titular partilhar (Drive testado com o Jo Koy) | ✅ material da campanha | ❌ |
| Autorização | ✅ escrita | 🟡 só para a campanha (§17.1) | ❌ |
| Sem operares outra app | Quase: aprovas e envias o email. A Drive é automática. | ❌ entras no CR, aceitas a campanha e submetes os links | Sim, depois de guardares a chave |

**O que é preciso, exatamente (não avancei):**
1. **Autorização direta:** só a tua aprovação. Preparo um modelo de pedido em inglês e uma lista de 5 a 10 titulares, como rascunhos no Gmail. Não envio.
2. **Content Rewards:**
   - tu entras na conta que já tens;
   - mandas-me o link ou o texto do brief de campanhas de comédia ou podcast;
   - eu avalio-as segundo os critérios do §3.4.
3. **YouTube Data API:** crias um projeto no Google Cloud e uma chave de API; guardas a chave pelo formulário seguro do ambiente (eu abro o pedido quando aprovares); eu escrevo e testo o script.

O **Podscan** fica em 4.º lugar: teste de 10 dias sem cartão, mas exige criar conta.

---

## 11. O que manter

- Todo o pipeline de produção e QC (prod.py, mkcaps.py, qc.py, joins.py, music.py, vsheet.py).
- O Whisper local para a transcrição.
- O Claude como avaliador editorial, com a ficha, os pilares e os vetos.
- O vidIQ Free, só para tarefas pontuais.
- A publicação à mão, sobretudo no TikTok.
- O Metricool apenas para leitura. Os rascunhos antigos de gaming para 30/11 continuam por confirmar por ti.

## 12. O que abandonar ou substituir

- **Substituir** a raspagem (ytsearch_rel.py) pela YouTube Data API, quando houver chave.
- **Abandonar** a ideia de que o import do vidIQ ou a publicação num canal oficial equivalem a autorização.
- **Não contratar** APIs de transcrição, OutlierKit, Apify nem licenciamento UGC, por agora.
- **Não basear o Mic Drop em campanhas CR.** Usá-las só quando uma campanha de comédia encaixa na marca.

---

## Recomendação final

**A combinação certa é o pipeline atual + autorização direta (Gmail e Drive) + Content Rewards selecionado + YouTube Data API gratuita.**

Porquê:
- **Ataca o ponto fraco real**, que são os direitos e os ficheiros originais, e não o que já funciona.
- **Custa 0 €.**
- **Usa integrações que já estão ligadas** (Gmail, Drive, vidIQ). A única nova é uma chave gratuita.
- **Mantém a identidade editorial do Mic Drop**: só aceitamos campanhas cujo brief o permita.

Aguardo a tua aprovação antes de implementar qualquer parte.

---

## Fontes (todas consultadas a 29/11/2026)

- Content Rewards, termos dos clippers: https://www.contentrewards.com/terms-of-service/clippers [V]
- Content Rewards, lista pública de campanhas: https://contentrewards.com/discover [V]
- Content Rewards, campanhas de podcasts: https://contentrewards.com/articles/podcast-clipping-campaigns
- Content Rewards, sobre a plataforma: https://contentrewards.com/about
- Whop, documentação do Content Rewards: https://docs.whop.com/manage-your-business/growth-marketing/content-rewards
- Opus, sobre o Content Rewards e as agências: https://www.opus.pro/blog/whop-content-rewards · https://www.opus.pro/blog/best-clipping-agencies [T]
- FindClout, clipping de comediantes: https://findclout.com/blog/best-comedian-clipping [T]
- Podscan, preços: https://podscan.fm/pricing [V]
- Podscan, servidor MCP: https://podscan.fm/docs/mcp-server [V]
- OutlierKit, preços: https://outlierkit.com/pricing [V]
- OutlierKit, API: https://outlierkit.com/api-docs [V]
- OutlierKit, sobre o 1of10: https://outlierkit.com/resources/1of10-mcp/ [T]
- YouTube Data API, custos de quota: https://developers.google.com/youtube/v3/determine_quota_cost [V]
- AssemblyAI, preços: https://www.assemblyai.com/pricing (+ https://www.assemblyai.com/pricing.md) [T: os valores diferem entre fontes]
- Deepgram, preços: https://deepgram.com/pricing [T]
- Jukin Media, licenças: https://www.tubefilter.com/2020/08/11/jukin-launches-self-service-platform-license-videos/ [T, 2020]
- Relatório interno de 22/11: `Relatorio_Clipping_MicDrop_Clipadoo.md` (scratchpad)
