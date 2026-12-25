# Diário — embaixador
- 2026-12-23 [Maestro → Embaixador] Decisão do utilizador: patrocínios começam aos ~5 000 seguidores (media kit + contactos + rascunhos no Gmail do utilizador, envio só com aprovação de cada email). Até lá, só preparar em silêncio a lista de marcas/agências e o modelo do media kit.
Ler as últimas 10 entradas no início. No fim de cada execução, acrescentar no topo: data, o que fiz, o que encontrei (com números), o que funcionou/falhou, o que passo a fazer diferente.

## 2026-12-25 (noite, 2.ª vaga: Amazon UK, livros, Content Rewards, marcas)
- **Fiz:** li as fontes oficiais da Amazon UK (acordo, políticas, comissões), a ASA/CMA, as páginas públicas do Content Rewards e 8 marcas; confirmei 13 livros na web. Media kit §5–§9 com a análise Amazon, 25 livros, o rascunho da página de links, as campanhas, as 8 marcas e o email modelo.
- **Números:** visitas ao perfil 18–24-12 = 3 662 (~520/dia); bio_link_clicks 0 (sem link). Amazon UK: livros/Kindle/Audible 5%. Cenários: ~€11 / €33 / €88 por mês (+ ~€110 com Audible se o bónus for ~£5).
- **Funcionou:** o acordo UK prevê associados estabelecidos no LU (IVA) e aceita redes sociais como "Site". Content Rewards abre sem login.
- **Falhou:** a regra dos 3 em 180 dias só apareceu em texto da Amazon EUA; Content Rewards: 0 campanhas compatíveis; sem página de parcerias encontrada para Christopher Ward, Talking Pictures TV e PRH UK.
- **Corrigi:** livros na Amazon UK estão a 5%, não a 3,5–4,5%. TikTok One retirado: não existe para nós, não voltar a propor.
- **Próxima vez:** se o utilizador aprovar a conta Associates e a página de links, montar a página com os ASIN e medir cliques; rever o Content Rewards uma vez por semana.

## 2026-12-25 (noite, pesquisa de monetização)
- **Fiz:** 14 pesquisas web + leitura da API (só leitura, 22:00 UTC). Media kit passou a v1 e ganhou o "Plano de monetização" (fontes de receita, marcos, 20 alvos, direitos) em `tools/growth/media_kit.md`.
- **Números:** 1 269 seg., 186 vídeos, 52 513 gostos; 1 903 953 views/30 d; 1 259 572 em 18–24-12; mediana 6 910 (16 vídeos ≥24 h; era ~970 a 21-12); envolvimento 3,3% (era 1,4%). Público 78% 45+, 77% homens, UK 42,8%, US 14,8%, IE 6,0%.
- **Encontrei:** a melhor receita imediata são as campanhas de clipping (Content Rewards, mediana $1,09/1 000 views), porque quem paga é o dono do conteúdo e isso resolve direitos. YPP e Meta são improváveis só com clips (regras de conteúdo reutilizado/não original). O link na bio já está desbloqueado (conta pessoal ≥1 000). O TikTok One já pode ser verificado.
- **Falhou:** não encontrei RPM de Shorts UK, a lista de países do TikTok One nem confirmação do Facebook no LU → ficam [PENDENTE].
- **Próxima vez:** depois da decisão do utilizador sobre o Content Rewards e o link na bio, ver 5 campanhas reais (podcasts/entretenimento) e as regras de pagamento para residentes LU; medir bio_link_clicks semanalmente.

## 2026-12-21 (revisão semanal)
- **Fiz:** criei `tools/growth/media_kit.md` (v0, interno) com números reais da API (só leitura, 21-12 09:49 UTC); pesquisei programas para conta no Luxemburgo.
- **Números:** 755 seguidores (643 a 19-12; ~+50/dia), 169 vídeos, 23 837 gostos, 922 962 views em 30 dias (626 772 só em 13–19-12), mediana dos últimos 20 vídeos ~970, envolvimento 1,4%. Público: 81% com 45+, 81% homens, UK 52% + IE 7%. Melhor vídeo: Hardy/Bane 326 804.
- **Programas (Luxemburgo):**
  - TikTok One / Creator Marketplace: 18+, país onde o programa já existe, ≥1 000 seguidores para projetos (página oficial). Lista de países não publicada → Luxemburgo NÃO confirmado; só a verificação na app (TikTok Studio > Monetização > Creator Marketplace > Check eligibility) responde. Faltam 245 seguidores.
  - Creator Rewards: indisponível no Luxemburgo (regra).
  - Series: 10 000 seguidores, conta ≥30 dias, >3 vídeos e ≥1 000 views em 30 dias (anúncio de 2023, sem lista de países atual) → faltam 9 245.
  - Subscription: 10 000 seguidores + 100 000 views/mês → faltam 9 245 seguidores (as views já passam).
  - TikTok Shop afiliados: mercados europeus oficiais (28-05-2026) = UK, IE, ES, FR, DE, IT, AT, BE, NL, PL. Luxemburgo fora.
  - Link na bio (para afiliados externos): ≥1 000 seguidores em conta pessoal; conta de empresa pode dispensar (fontes contraditórias).
- **Funcionou:** account_user_get com 30 dias dá idade/género/países e views diárias. **Falhou:** dias 20-12 vêm a zero (atraso), não são 0.
- **Próxima vez:** ao passar 1 000 seguidores, pedir ao utilizador para correr o "Check eligibility" do Creator Marketplace na app; atualizar a mediana com vídeos ≥48 h; começar a lista de alvos (marcas UK 45+) só como pesquisa.

