# Mic Drop (@themicdrop.tv): monetisation, growth, hooks and originality

Research notes for a small TikTok entertainment-clips page (stand-up, podcast moments, celebrity interviews, unbelievable stories, rankings and comparisons). The audience is in the UK and US. The operator lives in **Luxembourg**.

Compiled 1 December 2026.

**Labels**
- **[OFFICIAL]**: read first-hand on a TikTok, YouTube, Whop, Content Rewards or Vyro page, quoted or closely paraphrased.
- **[THIRD-PARTY]**: press, academic papers, blogs or trade sources.
- **[ESTIMATE]**: a number derived or approximated by me or a third party.
- **[HYPOTHESIS]**: my inference, to be tested.

**How the pages were read**
- `support.tiktok.com/...creator-rewards-program` redirects to `tiktok.com/support/faq_detail?id=7581821550694013452`. That page is rendered entirely by JavaScript and returned no readable article text, so it was not used.
- Creator Academy articles (`tiktok.com/creator-academy/en/article/<slug>`) embed their full text as JSON in the HTML. All Creator Academy quotes below come from that embedded text, read on 1 Dec 2026.
- TikTok legal pages (`tiktok.com/legal/page/...`) and Community Guidelines pages (`tiktok.com/safety/...`) were read directly.
- `ads.tiktok.com` help pages were read directly.
- `clipping.com` returned a Cloudflare block (403). `clipping.net` returned a Vercel bot checkpoint, which needs JavaScript. Neither was read.

---

## 0. Executive summary for a Luxembourg-based operator

| Route | Available from Luxembourg? | Threshold actually stated | Fit for a clips page |
|---|---|---|---|
| Creator Rewards Program (CRP) | **No.** Only the US, UK, DE, JP, KR, FR, MX and BR. You must be *based* in one of these and have the account *registered* there. | 18+, 10k followers, 100k views in 30 days, Personal account | Poor. Unoriginal content and Duets/Stitches are excluded, and each video must run over 1 minute. |
| LIVE Gifts / LIVE rewards | **Likely yes.** The EEA/UK/CH Rewards Policy covers residents of the EEA, which includes Luxembourg. | 18+ (no follower number found in the official text read) | Medium. Needs real-time, interactive hosting. Restreaming clips is FYF-ineligible and a copyright risk. |
| Subscription | Region list not found | 18+, >10k followers, >100k views in the last calendar month | Low until there is a community, and sub-only posts must be original. |
| Series (paid) | Region list not found | 10k followers, 18+, account 30+ days old, 3 posts and 1,000 views in 30 days | Low. Paid collections of third-party clips are not viable. |
| TikTok One / Creator Marketplace | EEA/CH/GB/IL terms exist (updated Nov 2026), but whether TikTok One has launched in Luxembourg is **unconfirmed** | 18+; **projects need 1,000+ followers** as a baseline, plus brand-specific extras | Medium once the niche is clear. Branded and sponsored posts have *different* region lists. |
| TikTok Shop affiliate | **Not live in Luxembourg** (10 European markets as of 15 June 2026) | 18+ (Creator Academy); other rules are market-specific | Low and structurally blocked for now. |
| Clipping campaigns (Content Rewards via Whop, Vyro, others) | Content Rewards: anyone 18+ who passes sanctions screening, so **probably yes**. Vyro: "territories we have made the Platform available" (list not found). | 18+; no follower minimum in Content Rewards' terms | **High.** This is the cleanest licensed source of podcast and streamer footage and pays per verified view. |
| Direct podcast and comedian partnerships | Yes, by contract | None | **High** strategically: a licence plus a revenue or fee split. |

The pivotal finding is that the CRP does not cover Luxembourg. TikTok ties eligibility to where the creator is **based** *and* where the account is **registered**. Do not misstate location: TikTok's Rewards Policy requires verification of identity, age and location before any payout.

---

## 1. Monetisation from Luxembourg

### 1.1 Creator Rewards Program (CRP)

- **[OFFICIAL]** Eligible countries and the residence and registration rule, verbatim: "The program is currently open to creators in the United States, the United Kingdom, Germany, Japan, South Korea, France, Mexico, and Brazil, so you must be based in one of these countries and have an account registered there."
  - Source: https://www.tiktok.com/creator-academy/en/article/eligibility
  - The same text appears at https://www.tiktok.com/creator-academy/en/article/creator-rewards-program
  - **Luxembourg is not listed.**
- **[OFFICIAL]** Other requirements: a Personal account only (Business and organisation accounts are not eligible), 18+, "at least 10,000 followers and 100,000 video views in the last 30 days", good standing, and a public account. After switching from Business to Personal you must wait 30 days before applying. (Same URLs.)
- **[OFFICIAL]** Each video must be "original, high-quality content over 1 minute long", have "at least 1,000 views on the For You feed", not be a Duet or Stitch, not be made in Photo Mode, and not be an ad or sponsored. Resolution must be 1080p or higher for Additional Reward. — https://www.tiktok.com/creator-academy/en/article/creator-rewards-program
- **[OFFICIAL]** Qualified views must come from CRP countries: "Must be from where the Creator Rewards Program is available: the United States, Mexico, Brazil, South Korea, Japan, Germany, the United Kingdom, and France". A qualified view needs 5 seconds of watch time, or 30 seconds for search views. Repeat views from the same account count once, and views with an "I'm not interested" tap are excluded. (Same URL.)
- **[OFFICIAL]** The ineligibility reasons that matter for a clips page:
  - "Unoriginal: Your account info or video content is copied from others or has minimal original input or edits."
  - "Low quality: … split screens, meaningless reactions, low-quality images, or slide videos."
  - "Clickbait: … lacks meaningful value and is primarily designed to attract followers, likes, or advertisement clicks."
  - Also: 5 video violations in 30 days makes an account ineligible, and 5 total account violations makes it permanently ineligible.
  - Source: https://www.tiktok.com/creator-academy/en/article/eligibility
- **[OFFICIAL]** "content ineligible for the For You feed will not be eligible for the Creator Rewards Program". So FYF ineligibility automatically removes CRP eligibility. — https://www.tiktok.com/creator-academy/en/article/creator-rewards-program
- **[OFFICIAL]** The 2024 launch named four reward-formula metrics: "originality, play duration, search value and audience engagement". Play duration "accounts for both watch time and finish rate". — https://newsroom.tiktok.com/introducing-the-new-creator-rewards-program?lang=en (18 March 2024)
- **[THIRD-PARTY]** Third-party lists of CRP countries disagree with each other and with TikTok, for example by adding Canada, Italy, Spain or Australia. Ignore them and use the Creator Academy list above.
  - https://quasa.io/media/tiktok-creator-rewards-program-eligible-countries-in-2026
  - https://ttcalculator.net/learn/creator-fund-countries/
- **[HYPOTHESIS]** Registering the account "in the UK" while living in Luxembourg would breach the "based in" condition. It would also risk forfeiting rewards, because the EEA/UK Rewards Policy requires location verification (see 1.3). Treat the CRP as unavailable unless the operator actually relocates to an eligible country.

### 1.2 Subscription (non-LIVE)

- **[OFFICIAL]** Requirements: "Have over 10k followers; Have over 100k video views during the last calendar month; Adhere to TikTok Terms of Services and Community Guidelines; Be at least 18 years old." — https://www.tiktok.com/creator-academy/en/article/Setting-up-your-Subscription
- **[OFFICIAL]** Revenue split: "After app store fees, you'll receive 70% of the revenue share", with a possible 20% bonus (up to 90%) for creators with >10k followers and >100k views last month who post sub-only videos. Price range is $2.99–$99.99 per month (default $5.99). — https://www.tiktok.com/creator-academy/en/article/Subscription
- **[OFFICIAL]** "Accounts or content containing unoriginal, low quality, or advertising content will not be eligible for Subscription. Sub-only content cannot include Duets, Stitches… Sub-only posts can only use copyright-free sounds." (Same URL.)
- **[OFFICIAL]** The Creator Academy pages read do not publish a country list for Subscription. The page says "TikTok users will pay in their local currency". **Availability in Luxembourg: unconfirmed.** Check in TikTok Studio → Monetization.
- **[HYPOTHESIS]** Subscription only works once Mic Drop has original, exclusive material such as extended breakdowns, early access to rankings or subscriber-voted topics. Re-posting full clips behind a paywall would be both unoriginal and a licensing problem.

### 1.3 LIVE Gifts, Diamonds and LIVE rewards (incl. Super Fan)

- **[OFFICIAL]** The EEA/CH/UK Rewards Policy (last updated July 2025) governs reward programmes for "users living in the European Economic Area (EEA), Switzerland and the UK". Eligibility: "Live in the UK, Switzerland or the EEA. The EEA includes countries in the European Union…; For individuals, be at least 18 years old." To receive a Reward Payment you must provide "information we request (including to verify your identity, age and location)". — https://www.tiktok.com/legal/page/global/rewards-policy-eea/en
  - **This is the main official basis for saying Luxembourg residents can earn LIVE rewards.**
- **[OFFICIAL]** LIVE reward factors "may include: your popularity on the Platform (measured in Diamonds collected), LIVE duration, the number of new unique followers while you are LIVE, the number of active members or subscribers to your community, the number of days you have gone LIVE, your league or ranking, and the quality and safety of your LIVE content." (Same URL.)
- **[OFFICIAL]** The EEA/CH/UK Virtual Items Policy (last updated 16 February 2026) says: "You must be at least 18 years old to buy, use or collect certain Virtual Items, including… Coins and Diamonds." Diamonds measure popularity and "do not automatically entitle a user to receive" rewards. — https://www.tiktok.com/legal/page/eea/virtual-items/en
- **[OFFICIAL]** Going LIVE requires being "18 years old or meet the age of majority in your country". LIVE must be "real-time and interactive… avoiding prolonged inactivity, static or looping visuals, or content that isn't actively directed by you." — https://www.tiktok.com/creator-academy/en/article/Going-LIVE
- **[OFFICIAL]** Under the 2025H2 and 2026H2 Community Guidelines, LIVE content that streams "unoriginal content without new or creative edits" is FYF-ineligible. The IP Policy also allows LIVE access to be restricted for copyright infringement.
  - https://www.tiktok.com/legal/page/global/copyright-policy/en
  - Earlier archive: https://github.com/OpenTermsArchive/contrib-versions/blob/main/TikTok/Community%20Guidelines.md
- **[OFFICIAL]** Super Fan (LIVE) costs $9.99 per month. "TikTok shares 50% of its net revenue with you, after the iOS/Google platform payment fee of 15-30%." — https://www.tiktok.com/creator-academy/en/article/subscription-or-superfan
- **[OFFICIAL]** Scaled LIVE Rewards: weekly missions run on the account-region time zone, and mission targets "may vary by region". From 9 November 2026 a random test group in some regions receives rewards on a delayed schedule. — https://www.tiktok.com/creator-academy/en/article/scaled-live-rewards
- **[THIRD-PARTY / not verified]** The often-quoted "1,000 followers to go LIVE" threshold did not appear in the official pages read. Confirm in-app.
- **[HYPOTHESIS]** A workable LIVE format for Mic Drop would be a "Mic Drop Tribunal": the host ranks and debates moments, viewers vote with Gift Vote, and the clips are referenced or described rather than restreamed. Showing long stretches of third-party footage on LIVE is the riskiest form of use.

### 1.4 TikTok One / Creator Marketplace (sponsored and branded posts)

- **[OFFICIAL]** Eligibility: "TikTok One launched in your country or region. You must be at least 18 years old. Meet our Community Guidelines and Branded Content Policy." Also: "To participate in projects, creators must have at least 1,000+ followers and other requirements. These requirements vary by project." — https://ads.tiktok.com/help/article/how-creators-can-sign-up-for-tiktok-one?lang=en
- **[OFFICIAL]** "Branded posts and sponsored posts have different region lists, so check both before applying." "Projects require at least 1,000 followers as a baseline, plus whatever the brand adds on top." Access is via TikTok Studio → Creator Marketplace. — https://www.tiktok.com/creator-academy/en/article/tiktok-one
- **[OFFICIAL]** There is a separate "TikTok One Creator Program Terms (EEA/CH/GB/IL), Last updated: November 2026" for residents of the EEA, Switzerland, the UK or Israel. Minimum eligibility: "be at least 18 years old; and be resident in a country where TikTok offers the Creator Program." — https://ads.tiktok.com/help/article/tiktok-one-creator-program-terms?lang=en
- **[OFFICIAL, older]** The earlier Creator Marketplace article says it "is currently available in 24 countries/regions" and that Business accounts are not eligible. — https://www.tiktok.com/creator-academy/en/article/TTCM-introduction
- **[HYPOTHESIS]** Whether TikTok One has launched in **Luxembourg** could not be confirmed. No official country list was found. Opening TikTok Studio → Creator Marketplace on a Luxembourg-registered account is the definitive test.
  - Brands targeting UK/US audiences may still book a Luxembourg-resident creator **off-platform** (direct contract).
  - In that case, use TikTok's "Content disclosure" toggle. Undisclosed commercial content "may not be eligible for the For You Feed". — https://www.tiktok.com/creator-academy/en/article/create-branded-content

### 1.5 Series (paid video collections)

- **[OFFICIAL]** Requirements: "at least 10,000 followers; 18 years of age or older; account at least 30 days old; public Personal Account (Business Accounts are eligible in select regions); three public posts or more in the last 30 days; 1,000 views or more in the last 30 days; good standing". A Series can hold up to 80 videos of up to 20 minutes each, and goes through a "Safety and Music review". Music must be "available for commercial use". — https://www.tiktok.com/creator-academy/en/article/monetization-series-overview
- **[OFFICIAL]** No country list is published on that page. **Availability in Luxembourg: unconfirmed.**
- **[HYPOTHESIS]** Series only fits if Mic Drop produces fully owned or licensed long-form material, for example a paid "Best of [licensed podcast] season, annotated" made with the rights holder's written permission.

### 1.6 TikTok Shop and affiliate

- **[OFFICIAL]** "From 15 June, TikTok Shop will be available to shoppers and retailers in Austria, Belgium, the Netherlands, and Poland, joining existing markets in France, Germany, Ireland, Italy, Spain, and the UK." The release also says "approved creators across the EU [can] promote products and earn commissions" through the creator affiliate network, and that the cross-border "Sell Across Europe" feature activates after launch. — https://newsroom.tiktok.com/tiktok-shop-expands-across-europe?lang=en-150 (28 May 2026)
  - **Luxembourg is not in the list.**
- **[OFFICIAL]** Creator Academy: "If you're over 18 and have a community on TikTok, you can showcase and sell products… collect affiliate earnings from products sold through your account." — https://www.tiktok.com/creator-academy/en/article/monetization-offerings-overview
- **[THIRD-PARTY]** Trade press confirms the 10-market footprint. — https://www.retaildetail.eu/news/general/tiktok-shop-to-launch-in-belgium-and-the-netherlands-in-june/
- **[HYPOTHESIS]** A Luxembourg-registered account is unlikely to get the affiliate showcase. In any case, an entertainment-clips audience converts poorly to products. Low priority.

### 1.7 Sponsored partnerships (off-platform)

- **[OFFICIAL]** TikTok requires the branded-content disclosure toggle. Content promoting another business is labelled accordingly, and non-disclosure risks FYF ineligibility. — https://www.tiktok.com/creator-academy/en/article/create-branded-content
- **[OFFICIAL]** "Follower count matters, but niche expertise and posting consistent high quality often matter more." Make contact easy with a business email in the profile. — https://www.tiktok.com/creator-academy/en/article/monetize-content-brand-deals
  - Note a conflict: CRP rules treat personal or business contact info in the profile as an "Advertising" ineligibility factor. This matters only if the operator ever becomes CRP-eligible.
- **[HYPOTHESIS]** For a UK/US entertainment page, the likeliest sponsors are comedy-tour promoters, podcast networks promoting new shows, streaming-service launches and ticketing apps. Each sponsor is also a potential **licensor** of footage.

### 1.8 Authorised clipping campaigns

#### Content Rewards (contentrewards.com; payouts processed by Whop)

- **[OFFICIAL]** Whop's documentation describes the "Content clipping" campaign type: "Creators turn your existing long-form content (podcasts, livestreams, webinars) into short clips for TikTok, YouTube Shorts, X, and Instagram Reels." It describes the payout mechanics this way:
  - The campaign owner sets a rate per 1,000 views.
  - A minimum payout threshold applies (example: "$3 reward rate and $6 minimum payout, only videos with at least 2,000 views enter your review queue").
  - A maximum payout per video applies (example: "$3,000 maximum payout and $3 reward rate… stops earning once their video hits 1 million views").
  - An optional flat fee can be added.
  - The brand chooses which platforms are accepted.
  - Pay happens "only after you approve their post".
  - Source: https://docs.whop.com/memberships-and-access/third-party-apps/content-rewards.md
- **[OFFICIAL]** Content Rewards Creator Terms (last updated 30 November 2026), https://www.contentrewards.com/terms-of-service/clippers:
  - **Eligibility:** "Strict 18+". There is **no follower minimum** in the terms. Creators must pass sanctions screening and not be resident in a "comprehensively sanctioned or otherwise prohibited jurisdiction". On that reading **Luxembourg is not excluded**. [HYPOTHESIS, unverified in the product.]
  - **Views:** "CR verifies views through the social platforms' APIs". **TikTok is a supported platform when the brand selects it.** "A CPM Campaign may pay different rates by country, based on where a Clip's viewers are… Views whose country is unknown earn its base rate."
  - **Fees:** a 10% creator fee on CPM and Pool campaigns, and 0% on Per-post or Retainer campaigns with budgets of $5,000 or more.
  - **Timing:** "CPM payout rounds normally consist of a 7-day earning period followed by a 3-day hold". "You must submit a post within 30 minutes of publishing it." "A post can be submitted to one Campaign only."
  - **Fraud:** there is a "Bot Score" from 0 to 100, and "Botting decisions… are made by a person". Related accounts can be actioned together.
  - **Rights:** "Where a Brand provides footage… the Brand grants you a limited, revocable, non-exclusive license to use that footage only to create and post the Campaign's Clip." You warrant you "have cleared all third-party rights it uses, including music". Approved clips grant the Brand and Content Rewards "a perpetual, worldwide, royalty-free, non-exclusive and sublicensable license… including in paid advertising."
  - **People:** "If your Clip shows an identifiable person, you are responsible for any required rights or releases."
  - **Withdrawal:** through Whop, with KYC.
- **[OFFICIAL]** Content Rewards FTC terms (13 November 2026) treat every campaign post as a "Material Connection requiring disclosure". On TikTok this means the "Paid Partnership" or "Sponsored Content" toggle, plus oral or text disclosure "within the first 10 seconds", plus written disclosure in the caption. "#Collab", "#Sp" or a bare brand tag are non-compliant. — https://www.contentrewards.com/terms-of-service/ftc-compliance
- **[THIRD-PARTY / ESTIMATE]** Content Rewards' own November 2026 snapshot gives a median advertised TikTok clipping rate of **$1.00 per 1,000 views** (651 live campaigns). These are listed rates, not realised earnings. Podcast campaigns typically pay about $1.50 per 1,000 views, with a top rate around $2.50.
  - https://contentrewards.com/articles/tiktok-clipping-cpm-rates
  - https://contentrewards.com/articles/podcast-clipping-campaigns
- **[ESTIMATE]** A clip with 200k views at $1.00 per 1,000 views earns about $200 gross, or about $180 after the 10% fee, before any per-clip cap.

#### Vyro (MrBeast / Beast GCP, LLC)

- **[OFFICIAL]** Vyro Creator Terms (last modified 23 November 2026), https://vyro.com/creator-terms:
  - **Eligibility:** "be a legal resident in the territories and jurisdictions in which we have made the Platform available, (b) be 18 years of age or older…, and (c) … registering at least one (1) social media account on the eligible social media platforms." No territory list was found. **Luxembourg availability: unconfirmed.**
  - **Campaign types:** "Clipping Campaigns" (sharing, reposting or clipping Client Content) and "UGC Campaigns".
  - **Pay:** "View Payouts" are calculated on views "counted from the time of posting past the campaign minimum threshold", plus optional Selection and Whitelisting payouts. Vyro and the Client may change per-view rates and thresholds "at any time… including during an active Client Campaign".
  - **Authorisation:** creators "will not enter into any separate agreement directly with the Client regarding a Client Campaign".
- **[OFFICIAL]** Vyro's homepage markets "Clipping… Creators post on their own accounts" and "300+ clips from 1 episode". — https://vyro.com/
- **[THIRD-PARTY]** At launch (October 2025), one campaign paid "$3 for every 1,000 hits"; MrBeast and Mark Rober were among the listed creators. — https://www.tubefilter.com/2025/10/14/mrbeast-vyro-clipping-platform-viewstats-expansion/

#### Clipping.com and Clipping.net

- **[OFFICIAL – not reachable]** Neither site could be read (Cloudflare block and Vercel JavaScript checkpoint).
- **[THIRD-PARTY]** One source says Clipping.net advertises $0.40–$3 per 1,000 views, and that many campaigns require 10k–100k views before any payout. Bloomberg (as cited) gave typical rates of $0.30–$1.50. Verify before use. — https://www.socialync.io/blog/clipping-campaigns-pay-per-view-2026

#### How campaign views interact with TikTok's own rules

- **[OFFICIAL]** Sponsored or paid content cannot earn CRP rewards ("Ads, paid promotions, and sponsored content don't qualify for rewards"). Campaign clips are disclosed paid content, so they cannot double-dip with the CRP. This is moot from Luxembourg anyway. — https://www.tiktok.com/creator-academy/en/article/creator-rewards-program
- **[HYPOTHESIS]** A licence from the rights holder through a campaign solves the **copyright** question. It does **not** guarantee **FYF eligibility**: TikTok's originality test is about "creative edits", not permission. YouTube states this outright for its own reused-content policy ("This policy applies even if you have permission from the original creator"), and TikTok's wording logically works the same way. Campaign clips still need a hook, captions, re-framing and a visible editorial angle. See section 4.

### 1.9 Direct partnerships with podcasts and comedians

- **[HYPOTHESIS]** The template:
  1. Get written permission (email is enough to start) naming the show, the episodes, the platforms (TikTok, Shorts, Reels), whether the page may monetise, the credit format, and takedown on request.
  2. Offer value back: tag and handle in the caption, a pinned comment with the link, and monthly performance reports.
  3. Graduate to paid retainers or revenue shares once view data proves the page works.
  - The Content Rewards Retainer model (paid per Cycle against a delivery quota) is a ready-made contract structure that can be copied off-platform.
- **[OFFICIAL]** TikTok's own guidance for podcasters says: "Editing your TikToks to be just over one minute long… try splitting your longer content into multiple videos… include shareable clips of key moments that your audience can relate to." — https://www.tiktok.com/creator-academy/en/article/sports-podcast-interview
  - This is the pitch to podcasters: Mic Drop does that work for them.
- **[OFFICIAL]** TikTok's Content library offers pre-authorised film and TV clips. It is available to creators with "over 10,000 followers and have shown creativity in the Film & TV sector". Even then: "your content still needs to be original… You should appear on screen or include your original voiceover for the majority of your video." — https://www.tiktok.com/creator-academy/en/article/content-library

---

## 2. Audience acquisition: what the evidence supports

### 2.1 Playlists and series

- **[OFFICIAL]** Playlists: "When you add a video to a Playlist, it will then feature a link to view the full set." Viewers "can swipe through all of your videos in that Playlist, just like they would on their For You feed."
  - **Gate:** "currently only available to creators with over 10k followers".
  - Names can be up to 25 characters, and each video can be in only one playlist.
  - Source: https://www.tiktok.com/creator-academy/en/article/tool-playlists-intro
- **[OFFICIAL]** "Viewers are more likely to follow your account if they know what type of content to expect… A great way to do this is to start a series." — https://www.tiktok.com/creator-academy/en/article/get-more-followers
- **[OFFICIAL]** "Most viewers need to see you deliver more than once, whether that's a story they want to keep up with, a niche they're obsessed with, or a format you reliably nail." (Same URL.)
- **[HYPOTHESIS]** Before 10k followers, simulate playlists with numbered recurring formats such as "Mic Drop Ranked #14" or "Comedian vs Comedian Round 3", a consistent cover template, and pinned "start here" videos. After 10k, put each format into its own playlist.

### 2.2 Follow prompts, CTA and profile conversion

- **[OFFICIAL]** The Hook-Hold-Act format: "End with one specific ask… 'Like and follow' is forgettable. A specific prompt — a save tied to a real moment, a comment tied to a real situation — turns a passive viewer into someone who acts." — https://www.tiktok.com/creator-academy/en/article/build-a-repeatable-format
- **[OFFICIAL]** Profile conversion: "your nickname and your bio are the most important for driving profile traffic." Pin top videos and use uniform cover titles. — https://www.tiktok.com/creator-academy/en/article/maximize-profile-traffic
- **[OFFICIAL]** Do not overdo follow-baiting: "Content that tries to manipulate people into giving gifts or inflating likes or follows isn't eligible for the FYF." — https://www.tiktok.com/safety/en/policies-and-engagement/integrity-authenticity?cgversion=2026H2update
- **[HYPOTHESIS]** A compliant follow prompt ties to the series, for example "Part 2 of the ranking drops tomorrow, follow so you don't miss #1". Avoid "follow or you'll regret it" or gift-for-follow mechanics.

### 2.3 Comment-reply videos

- **[OFFICIAL]** "creating videos with 'reply to comment'" is listed under strengthening your community. — https://www.tiktok.com/creator-academy/en/article/get-more-followers
- **[OFFICIAL]** For Film & TV content: "Using the reply-to-comment feature is an easy way to generate video ideas that engage with your audience and make them feel seen." — https://www.tiktok.com/creator-academy/en/article/introducing-fan-content
- **[OFFICIAL]** In Pick-Hook-Native: "layer in TikTok-native elements — Green Screen, polls, or a comment reply — so the clip feels built for the feed". — https://www.tiktok.com/creator-academy/en/article/long-to-short-form
- **[HYPOTHESIS]** Comment replies are also an originality signal. The viewer's comment plus Mic Drop's answer is new framing around an old clip.

### 2.4 Collabs, Duets and Stitches

- **[OFFICIAL]** Duets and Stitches are excluded from CRP rewards and from sub-only content. Neither restriction affects reach. — https://www.tiktok.com/creator-academy/en/article/creator-rewards-program ; https://www.tiktok.com/creator-academy/en/article/Subscription
- **[OFFICIAL]** "Split screens" and "meaningless reactions" are CRP low-quality factors. — https://www.tiktok.com/creator-academy/en/article/eligibility
  - Duet-style reactions without substance therefore carry a quality risk.
  - TikTok's podcast guidance *recommends* split screen for host and guest: "just be sure to fit your content to your frame and avoid black margins". — https://www.tiktok.com/creator-academy/en/article/sports-podcast-interview
- **[THIRD-PARTY]** TikTok tested an Instagram-style "Collaboration" co-author post (up to 5 accounts) in 2024. No official 2026 global launch announcement was found. — https://www.lindseygamble.com/blog/tiktok-testing-a-collaboration-feature-similar-to-instagrams-collabs-that-lets-creators-collaborate-on-posts
- **[HYPOTHESIS]** The most valuable "collab" for a clips page is with the **source**: comedians and podcasts stitching or reposting Mic Drop's edit of their moment. Pitch them a ready-to-post vertical edit with captions.

### 2.5 Cross-platform distribution (YouTube Shorts, Instagram Reels)

- **[OFFICIAL – TikTok]** "Drive more people to your account by sharing your profile link on other social platforms." — https://www.tiktok.com/creator-academy/en/article/get-more-followers
- **[OFFICIAL – YouTube]** The reused-content policy (YouTube Partner Program):
  - Reused content is "content that's already on YouTube or another online source without adding significant original commentary, substantive modifications, or educational or entertainment value."
  - "applies to your channel as a whole".
  - "This policy applies even if you have permission from the original creator… it's not based on copyright, permission, or fair use."
  - **Allowed** examples: "Using clips for a critical review", "Reaction videos where you comment on the original video", "Edited footage from other creators where you add a storyline and commentary".
  - **Not allowed** examples: "Clips of moments from your favorite show edited together with little or no narrative", "Short videos you compiled from other social media websites", "Content that gets views from mostly non-verbal reactions… without added voice commentary".
  - On 15 July 2025 YouTube said there was "no change to our reused content policy which reviews content like commentary, clips, compilations, and reaction videos."
  - Source: https://support.google.com/youtube/answer/1311392?hl=en
- **[THIRD-PARTY – Instagram]** On 30 April 2026 Instagram said accounts that regularly repost content they didn't create are removed from recommendations (Reels already, now photos and carousels too). "Materially edited" content counts as original. "low-effort edits, such as adding watermarks or changing the speed of a video, don't count". Aggregator content still reaches existing followers. — https://techcrunch.com/2026/04/30/instagram-restricts-reach-of-content-aggregators-in-new-crackdown/
- **[THIRD-PARTY]** Instagram replaces reposted Reels with the original in recommendations when it detects duplicates (2024). — https://techcrunch.com/2024/04/30/instagram-is-updating-its-ranking-systems-to-surface-more-content-from-smaller-original-creators
- **[OFFICIAL – TikTok]** A watermark is the named example of FYF-ineligible reuse: "Reused or unoriginal content posted without creative edits, such as clips that show someone else's watermark or logo". — https://www.tiktok.com/safety/en/policies-and-engagement/integrity-authenticity?cgversion=2026H2update
- **[HYPOTHESIS]** Export one master edit without watermarks and post natively to each platform. Never cross-post a file carrying the TikTok or CapCut watermark to Reels or Shorts, or a Shorts or Instagram watermark to TikTok. YouTube Shorts is the only one of the three main platforms with a revenue programme (YPP) that is plausibly open to a Luxembourg resident; verify in YouTube Studio. That makes Shorts the monetisation hedge for the CRP gap, but only if each Short clears the "meaningful difference" bar.

### 2.6 Search, trends and hooks (discovery levers)

- **[OFFICIAL]** "Search value is a metric assigned to content based on popular search terms" (CRP formula). Creator Search Insights shows trending searches. — https://newsroom.tiktok.com/introducing-the-new-creator-rewards-program?lang=en
- **[OFFICIAL]** The Trending Topics tab is "only available to creators in the US, GB, DE, BR, JP, KR, and ID". A Luxembourg account may not see it. — https://www.tiktok.com/creator-academy/en/article/trending-topics
- **[OFFICIAL]** The recommendation system "takes into account your location and the region in which a video was posted" and ensures "videos in your FYF include content from creators in your region". — https://www.tiktok.com/creator-academy/en/article/guidelines-recommendation-system-intro
  - **[HYPOTHESIS]** A Luxembourg-posted account aimed at UK/US viewers may start with a regional distribution handicap. Mitigate with English-language, UK/US-relevant keywords, captions and topics. Do **not** use VPNs or location spoofing (see the deceptive-behaviour rules).

---

## 3. Viral content psychology and hooks: research and editorial criteria

### 3.1 Research base

| Finding | Source | Label |
|---|---|---|
| High-arousal emotions (awe, anger, anxiety) raise sharing. Low-arousal sadness lowers it. Positive content is more viral overall. Results hold controlling for surprise, interest and practical utility. Data: about 3 months of NYT articles plus experiments. | Berger & Milkman (2012), *JMR* 49(2):192-205. https://faculty.wharton.upenn.edu/wp-content/uploads/2011/11/Virality.pdf | [THIRD-PARTY] |
| Positive emotions (amusement, excitement, inspiration, warmth) increase sharing of video ads. Drama elements (surprise, plot, characters including **celebrities**, babies, animals) help. Early or persistent branding hurts sharing. Pure information content hurts sharing except in risky contexts. | Tellis, MacInnis, Tirunillai & Zhang (2019), *Journal of Marketing* 83(4). Summary: https://www.ama.org/2020/06/11/what-drives-virality-sharing-of-online-digital-content-the-critical-role-of-information-emotion-and-brand-prominence | [THIRD-PARTY] |
| Curiosity is an "information gap": attention rises when people know enough to notice a specific gap. | Loewenstein (1994), "The psychology of curiosity", *Psychological Bulletin* 116(1):75-98. https://doi.org/10.1037/0033-2909.116.1.75 | [THIRD-PARTY] |
| Curiosity peaks at intermediate confidence and improves memory for the answer. | Kang et al. (2009), *Psychological Science* 20(8). https://doi.org/10.1111/j.1467-9280.2009.02402.x | [THIRD-PARTY] |
| Curiosity states enhance learning via dopaminergic and hippocampal circuits. | Gruber, Gelman & Ranganath (2014), *Neuron* 84(2). https://doi.org/10.1016/j.neuron.2014.08.060 | [THIRD-PARTY] |
| Negative words in headlines raise click-through: about +2.3% per negative word and −1.0% per positive word (Upworthy RCTs, about 105k headline variants, 370M impressions). Sadness words helped, fear words hurt. Data is from 2013–15. | Robertson et al. (2023), *Nature Human Behaviour* 7:812-822. https://www.nature.com/articles/s41562-023-01538-4 (effect sizes via https://www.niemanlab.org/2023/03/negative-words-in-news-headlines-generate-more-clicks-but-sad-words-are-more-effective-than-angry-or-scary-ones/) | [THIRD-PARTY] |
| TikTok study (400 hand-coded videos): **text captions help virality**, unlike earlier image-meme findings. Creator follower count is a strong predictor. | Ling, Blackburn, De Cristofaro & Stringhini (2022), WebSci '22. https://arxiv.org/abs/2111.02452 | [THIRD-PARTY] |
| Ads with complete five-act dramatic structure (Freytag) were rated higher. | Quesenberry & Coolsen (2014), *Journal of Marketing Theory and Practice* 22(4):437-454. https://hub.jhu.edu/2014/01/31/super-bowl-ads/ | [THIRD-PARTY] |
| Moral-emotional words increase diffusion on social media. Out-group animosity drives engagement. Both are powerful and risky. | Brady et al. (2017), *PNAS* 114(28). https://doi.org/10.1073/pnas.1618923114 ; Rathje, Van Bavel & van der Linden (2021), *PNAS* 118(26). https://doi.org/10.1073/pnas.2024292118 | [THIRD-PARTY] |
| Remembered experience is weighted by its peak and its end ("peak-end rule"). | Kahneman et al. (1993), *Psychological Science* 4(6). https://doi.org/10.1111/j.1467-9280.1993.tb00589.x | [THIRD-PARTY] |
| Humour arises from a "benign violation". | McGraw & Warren (2010), *Psychological Science* 21(8). https://doi.org/10.1177/0956797610376073 | [THIRD-PARTY] |
| Moderate controversy increases conversation; high controversy suppresses it (discomfort). | Chen & Berger (2013), *Journal of Consumer Research* 40(3). https://doi.org/10.1086/671345 | [THIRD-PARTY] |
| "Over 63% of all videos with the highest click-through rate (CTR) highlight their key message or product within the first 3 seconds." (TikTok ads data, correlational) | TikTok Auction Ads Creative Tips. https://ads.tiktok.com/business/library/Auction_Ads_Creative_Tips.pdf | [OFFICIAL, ads context] |
| "Over 30% of TikTok users actually watch videos on mute and rely on captions." | https://www.tiktok.com/creator-academy/en/article/sports-podcast-interview | [OFFICIAL] |
| Hook-Hold-Act: "Open with the payoff, not the preamble"; "Change something on screen every few seconds"; "Saving the best moment of your video for the end as a reward — many viewers never reach it" is listed as a mistake. | https://www.tiktok.com/creator-academy/en/article/build-a-repeatable-format | [OFFICIAL] |
| Hook tactics: "Introduce a question that's answered as a viewer watches your video in full"; "Tease out the finished result"; "start at the end or in the middle of the climax, and then backtrack". Story = "motivation, obstacle, punchline". | https://www.tiktok.com/creator-academy/en/article/captivating-content-with-great-storytelling | [OFFICIAL] |
| Pick-Hook-Native for repurposing: one moment, a new hook "the original didn't have", 9:16 with captions and one native element. | https://www.tiktok.com/creator-academy/en/article/long-to-short-form | [OFFICIAL] |

**Caveats**
- **[HYPOTHESIS]** The Zeigarnik "open loop" effect is often cited in creator circles, but its replication record is weak. Treat it as a heuristic, not evidence.
- **[HYPOTHESIS]** Rewatchability and loops: no rigorous public study of TikTok loop edits was found. The supported mechanism is play duration ("watch time and finish rate"; newsroom 2024), which loops can inflate. Use loops where they are natural, such as a punchline that lands back on the setup. Avoid artificial loops that confuse viewers.

### 3.2 Translating the research into editorial criteria

Score every candidate clip from 0 to 2 on each criterion. Publish clips scoring 9 or more out of 14 [HYPOTHESIS – calibrate against your own analytics after 30 to 50 posts].

1. **Gap clarity (curiosity).** Can the first 1–2 seconds state a *specific* question the clip answers? "Why did Gervais refuse to apologise?" is specific; "you won't believe this" is not. Loewenstein's research and TikTok's hook guidance support specific gaps.
2. **Payoff proximity.** Does the payoff land within 15–25 seconds, or is a mini-payoff teased early? This follows TikTok's warning against back-loading the best moment.
3. **Arousal.** Does the clip trigger amusement, awe, outrage at injustice, or disbelief? Low-arousal "nice" moments score 0 (Berger & Milkman; Tellis).
4. **Surprise or benign violation.** Is there an expectation break: a reversal, a confession, an unexpected comeback?
5. **Shareability as social currency.** Would a viewer send it to a specific friend ("this is so you") or use it to signal taste? (Berger & Milkman; Tellis.)
6. **Story completeness.** Is there a clear setup → turn → punchline or resolution without needing the full episode? (Freytag; motivation-obstacle-punchline.)
7. **Mic Drop's added layer.** Does the page add an original element that cannot be removed without losing the point (ranking, verdict, context, comparison, fact-check, a "what happened next" coda)? This is the originality gate; see section 4.

**Format notes**

- **Stand-up** [HYPOTHESIS]
  - Cut to *one* bit with its tag. Open on the strongest line as text over a silent first beat, or on the crowd reaction, then replay from setup.
  - The Mic Drop layer is context: who, where and why the bit works, or a "bits about X ranked" series.
  - Keep the comedian's name and special title in the caption and on screen. Credit is not a licence, but it supports authorisation conversations.
- **Podcast moments** [OFFICIAL + HYPOTHESIS]
  - TikTok recommends "just over one minute", splitting long content, "shareable clips of key moments", captions and split screen without black bars.
  - The Mic Drop layer: an opening text hook written for the feed ("The moment Joe realised he'd been lied to for 10 years"), a 1–2 line on-screen context card, and a closing verdict prompt ("Was he right? 1 = yes, 2 = no").
- **Celebrity interviews** [THIRD-PARTY + HYPOTHESIS]
  - Celebrities are a documented driver of sharing (Tellis 2019).
  - Use moderate-controversy questions (Chen & Berger), not pile-ons. Avoid out-group framing that invites harassment, which is a Community Guidelines risk.
  - Never mislabel or alter quotes. The AI and edited-media rules require labelling "significantly edited content that shows realistic-looking scenes or people", and misleading edits about real people can be removed.
- **Unbelievable stories** [HYPOTHESIS]
  - Open in the middle of the climax ("…and that's when he realised the plane had no pilot"), then backtrack (TikTok storytelling guidance).
  - Add a source card. Unverified crisis claims are FYF-ineligible under the Integrity rules.
- **Rankings** [OFFICIAL + HYPOTHESIS]
  - TikTok explicitly lists "Trending Lists", "Film List Compilations" and "Reviews or Critiques" as commentary formats, and offers "TV Ranking" and "Movie vs Movie" templates. — https://www.tiktok.com/creator-academy/en/article/Elevate-your-Commentary-content-with-these-4-tips
  - Show the countdown structure up front ("#1 will start a fight"), deliver mini-payoffs at each rank, and invite a disagreement comment, which feeds comment-reply follow-ups.
- **Comparisons** [HYPOTHESIS]
  - Side-by-side (A vs B) where Mic Drop's verdict is the original element.
  - Avoid empty split screens; TikTok flags "split screens" and "meaningless reactions" as low quality for the CRP.

---

## 4. Copyright, originality and monetisation: three separate tests

### 4.1 The three tests, in TikTok's own words

| Test | Official wording | Consequence |
|---|---|---|
| **Copyright / IP compliance** (removal) | "You should only post content you created or have the right to share. We don't allow content that violates someone else's intellectual property (IP) rights. If we become aware of content that breaks these rules, we will remove it." — CG 2026H2, effective 24 September 2026. https://www.tiktok.com/safety/en/policies-and-engagement/integrity-authenticity?cgversion=2026H2update | Content is removed. Repeat infringers are banned: "we, in appropriate circumstances, ban the account of a user who repeatedly commits copyright infringement… immediately ban any account in cases of severe copyright violations." — IP Policy, effective 26 April 2025. https://www.tiktok.com/legal/page/global/copyright-policy/en |
| **For You feed eligibility** (reach) | "Content is also ineligible for the FYF if it includes unoriginal or reused material without anything new." FYF INELIGIBLE: "Reused or unoriginal content posted without creative edits, such as clips that show someone else's watermark or logo"; "Low-quality or minimally edited content, such as short clips made from GIFs only." (Same CG URL.) | The video stays up but is not recommended. "people may still find it through search or by going to a creator's account." Ineligibility shows in analytics. — https://www.tiktok.com/safety/en/policies-and-engagement/fyf-standards?cgversion=2026H2update |
| **Monetisation eligibility** (pay) | CRP: "Unoriginal: Your account info or video content is copied from others or has minimal original input or edits"; plus "content ineligible for the For You feed will not be eligible for the Creator Rewards Program". Subscription also excludes unoriginal content. | The video or account earns nothing. 5 violations in 30 days, or 5 in total, disqualify the account (the latter permanently). — https://www.tiktok.com/creator-academy/en/article/eligibility |

- **[OFFICIAL]** Originality policy definition of "unoriginal": "Content copied completely from others. Content that is largely repurposed from another source without adding any creative edits. Content combined from multiple sources with little or no additional information and/or content value. Content with someone else's visible watermark or superimposed logo." It also says "Unoriginal content may be removed from the For You feed… [and] is also ineligible for TikTok's monetization programs." — https://www.tiktok.com/creator-academy/en/article/tiktok-originality-policy
- **[OFFICIAL]** The IP Policy recognises exceptions: "not all unauthorized uses of copyrighted content constitute an infringement… These include the fair use doctrine in the United States, permitted acts of fair dealing in the European Union (EU), and other equivalent exceptions." Rights holders can ask TikTok to "prevent future copies of a video from re-appearing". EU rights holders can also request that works be "made unavailable in the EU" under Article 17 of Directive 2019/790. — https://www.tiktok.com/legal/page/global/copyright-policy/en

**How the tests interact**
- **[HYPOTHESIS]** They are independent:
  - A **licensed** but unedited clip passes copyright and can still fail FYF eligibility.
  - A heavily edited **unlicensed** clip can pass FYF eligibility and still be removed on a rights-holder report.
  - From Luxembourg, monetisation through the CRP fails on geography regardless of the other two tests.
- **[HYPOTHESIS]** Applicable law for an operator in Luxembourg posting to UK/US audiences: rights holders may invoke US fair use (17 U.S.C. §107), UK fair dealing (CDPA 1988 s.30 criticism/review/quotation, s.30A caricature/parody/pastiche), and Luxembourg's exceptions in Art. 10 of the amended Law of 18 April 2001 on copyright (implementing the EU InfoSoc Directive's quotation exception). These are narrow, fact-specific defences, not a business model. — Luxembourg law text: https://www.wipo.int/wipolex/fr/legislation/details/2932 [THIRD-PARTY reference; not legal advice]

### 4.2 What "meaningful editorial contribution" looks like (official cues)

TikTok's own Film & TV and commentary guidance is the closest official description of a transformative clip page:

- **[OFFICIAL]** "The majority of your video should be made up of your original commentary (either on-screen or through voiceover), performances…, or ideas (like putting a new spin on existing clips by editing them together to tell a different story)." — https://www.tiktok.com/creator-academy/en/article/introducing-fan-content
- **[OFFICIAL]** "Your dialogue or voiceover should make up the majority of your video, so your content is as original as possible." "always make sure that a good portion of your content is information outside of the plot!" — https://www.tiktok.com/creator-academy/en/article/Elevate-your-Commentary-content-with-these-4-tips
- **[OFFICIAL]** "Remember, your original takes should make up the majority of your content." — https://www.tiktok.com/creator-academy/en/article/Master-TikTok-most-popular-fan-content
- **[OFFICIAL]** Entertainment news: "setting up your script so that your commentary accounts for the majority of your video is the best way to do this. Add crystal clear voiceover when you're using clips…, then go on-camera for the rest." — https://www.tiktok.com/creator-academy/en/article/entertainment-news-content
- **[OFFICIAL]** Even with authorised Content-library clips: "You should appear on screen or include your original voiceover for the majority of your video." — https://www.tiktok.com/creator-academy/en/article/content-library
- **[OFFICIAL]** "Think your content is original, but still not getting many views? It may be due to a lack of community engagement rather than being ineligible for the FYF." — https://www.tiktok.com/creator-academy/en/article/tiktok-originality-policy

**Practical contribution ladder for Mic Drop** [HYPOTHESIS: ordered from weakest to strongest originality signal]

0. Raw re-upload with the source logo or watermark. TikTok's named FYF-ineligible example; do not post.
1. Crop, resize to 9:16, add burned-in captions, change speed. Likely still "minimally edited". Instagram explicitly says watermark removal and speed changes don't count.
2. Add a new text hook and context card. Necessary, probably not sufficient on its own.
3. Add a ranking or verdict structure, comment-reply framing, or a comparison with a second source plus the page's call. Moderate.
4. **Voiceover or on-camera host commentary forming most of the runtime**: analysis, backstory, "why this bit works", fact-check. This matches TikTok's "majority of your video" wording.
5. **Licensed footage (campaign, partner or Content library) plus level 4.** The strongest position: copyright-clean and FYF-original.

**Operational rules** [HYPOTHESIS, derived from the official wording above]
- No third-party watermarks or channel bugs. Blur or crop *and* transform; cropping alone does not fix originality.
- Get one written licence per source where possible, starting with podcasts and comedians who already run clipping campaigns.
- Keep a takedown log. If a rights holder objects, remove the clip immediately; repeat-infringer bans are account-level.
- Disclose every campaign or paid clip with TikTok's toggle plus on-screen and caption disclosure (Content Rewards FTC terms; TikTok branded-content rules).
- Do not run multiple near-identical accounts or automation. TikTok "strictly prohibit[s] automation tools, scripts, or other tricks designed to bypass our systems", and Content Rewards actions "related accounts" together.

---

## 5. Open questions to verify in-app (from a Luxembourg-registered account)

1. TikTok Studio → Monetization: which programmes are listed (Subscription, Series, LIVE Gifts, Video Gifts, Creator Marketplace / TikTok One)?
2. TikTok One: is the branded-post and sponsored-post region list visible, and does it include Luxembourg?
3. The LIVE follower minimum (no number appeared in the official text read).
4. The Vyro territory list; check its Help Center. Clipping.com and Clipping.net terms (blocked from this research session).
5. Whether YouTube Partner Program and Shorts revenue sharing accept a Luxembourg resident. YouTube's YPP country list was not fetched in this session.

## 6. Source index (official pages read first-hand, 1 Dec 2026)

- CRP: https://www.tiktok.com/creator-academy/en/article/creator-rewards-program ; https://www.tiktok.com/creator-academy/en/article/eligibility ; https://www.tiktok.com/creator-academy/en/article/creator-rewards-program-faq-2
- Monetisation overview: https://www.tiktok.com/creator-academy/en/article/monetization-offerings-overview
- Subscription: https://www.tiktok.com/creator-academy/en/article/Subscription ; https://www.tiktok.com/creator-academy/en/article/Setting-up-your-Subscription ; https://www.tiktok.com/creator-academy/en/article/subscription-or-superfan
- LIVE: https://www.tiktok.com/creator-academy/en/article/Going-LIVE ; https://www.tiktok.com/creator-academy/en/article/Unlocking-LIVE-monetization ; https://www.tiktok.com/creator-academy/en/article/scaled-live-rewards
- EEA/CH/UK legal: https://www.tiktok.com/legal/page/global/rewards-policy-eea/en ; https://www.tiktok.com/legal/page/eea/virtual-items/en
- Series: https://www.tiktok.com/creator-academy/en/article/monetization-series-overview
- Shop: https://www.tiktok.com/creator-academy/en/article/monetization-shop-overview ; https://newsroom.tiktok.com/tiktok-shop-expands-across-europe?lang=en-150
- TikTok One: https://www.tiktok.com/creator-academy/en/article/tiktok-one ; https://www.tiktok.com/creator-academy/en/article/TTCM-introduction ; https://ads.tiktok.com/help/article/how-creators-can-sign-up-for-tiktok-one?lang=en ; https://ads.tiktok.com/help/article/tiktok-one-creator-program-terms?lang=en
- Originality, FYF and IP: https://www.tiktok.com/creator-academy/en/article/tiktok-originality-policy ; https://www.tiktok.com/creator-academy/en/article/video-not-recommended ; https://www.tiktok.com/safety/en/policies-and-engagement/integrity-authenticity?cgversion=2026H2update ; https://www.tiktok.com/safety/en/policies-and-engagement/fyf-standards?cgversion=2026H2update ; https://www.tiktok.com/legal/page/global/copyright-policy/en
- Fan, commentary and podcast formats: https://www.tiktok.com/creator-academy/en/article/introducing-fan-content ; https://www.tiktok.com/creator-academy/en/article/Elevate-your-Commentary-content-with-these-4-tips ; https://www.tiktok.com/creator-academy/en/article/Master-TikTok-most-popular-fan-content ; https://www.tiktok.com/creator-academy/en/article/entertainment-news-content ; https://www.tiktok.com/creator-academy/en/article/sports-podcast-interview ; https://www.tiktok.com/creator-academy/en/article/content-library
- Growth: https://www.tiktok.com/creator-academy/en/article/get-more-followers ; https://www.tiktok.com/creator-academy/en/article/tool-playlists-intro ; https://www.tiktok.com/creator-academy/en/article/maximize-profile-traffic ; https://www.tiktok.com/creator-academy/en/article/build-a-repeatable-format ; https://www.tiktok.com/creator-academy/en/article/captivating-content-with-great-storytelling ; https://www.tiktok.com/creator-academy/en/article/long-to-short-form ; https://www.tiktok.com/creator-academy/en/article/trending-topics ; https://www.tiktok.com/creator-academy/en/article/guidelines-recommendation-system-intro
- Newsroom: https://newsroom.tiktok.com/introducing-the-new-creator-rewards-program?lang=en
- Clipping platforms: https://docs.whop.com/memberships-and-access/third-party-apps/content-rewards.md ; https://www.contentrewards.com/terms-of-service/clippers ; https://www.contentrewards.com/terms-of-service/ftc-compliance ; https://vyro.com/creator-terms
- YouTube: https://support.google.com/youtube/answer/1311392?hl=en
