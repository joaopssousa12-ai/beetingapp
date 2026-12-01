# How TikTok's For You algorithm works (late 2026): ranking signals, distribution, Search/SEO and Creator Rewards, for a small UK/US entertainment clips account

> **How these notes were made:** The research ran on 2026-12-01. Direct page fetching was blocked in this session, so these domains could not be opened: newsroom.tiktok.com, support.tiktok.com, buffer.com, blog.hootsuite.com and techcrunch.com. Every finding below comes from search-engine summaries of the cited pages, not from reading the full pages. Treat exact wording and numbers as needing a check against the original before anyone quotes them.
>
> **Labels used throughout:** **[OFFICIAL]** = a TikTok or joint-venture statement. **[PRESS]** = reputable news coverage. **[3P]** = third-party vendor, blog or data study.

## 1. Signals TikTok officially says it uses, and how they are weighted (official sources vs data studies)

### Takeaway
TikTok's only detailed official explanation is still the June 2020 Newsroom post. It names three groups of signals: user interactions, video information, and device/account settings. Its only official statement about weighting is qualitative: strong interest signals such as watching a longer video to the end count more than weak ones such as device or country. No official source ranks watch time against shares, saves, comments, likes or follows. The usual third-party order (watch time and completion first, then shares and saves, then comments, then likes) is informed opinion from vendors with no published method.

### Cited Findings
- [OFFICIAL, 2020, still the reference] The For You feed ranks videos using a combination of factors, starting from interests a new user picks and adjusting for "not interested" feedback. There are three signal groups:
  - **User interactions:** likes, shares, accounts followed, comments posted, content created.
  - **Video information:** captions, sounds, hashtags.
  - **Device/account settings:** language preference, country setting, device type.
  — [TikTok Newsroom, "How TikTok recommends videos #ForYou"](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you); signal lists via [Center Consulting summary](https://www.centerconsulting.com/ai-library/milestones/2020-tiktok-for-you-feed)
- [OFFICIAL] On weighting, the post says a strong indicator of interest "such as whether a user finishes watching a longer video from beginning to end" carries more weight than a weak one. Device and country settings get lower weight because they are used mainly for system optimisation. — [TikTok Newsroom](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you)
- [OFFICIAL] Neither follower count nor a history of high-performing videos is a direct ranking factor. Each video is judged on how viewers respond to it. The 2020 post also concedes that videos from accounts with more followers are likely to get more views, because more people follow them. — [TikTok Newsroom](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you), quoted secondhand in [Shortimize](https://www.shortimize.com/blog/how-many-views-to-get-on-for-you-page) and [fameflyer](https://fameflyer.com/blog/tiktok-for-you-page-algorithm-2026/)
- [OFFICIAL] Diversity rule: the feed generally will not show two videos in a row with the same sound or from the same creator. — [TikTok Newsroom](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you)
- [OFFICIAL] The "Why this video" panel (in the share menu) lists reasons such as:
  - content you watched, liked or shared
  - comments you posted
  - your searches
  - accounts you follow
  - recent content in your region
  - popular content in your region

  — [TikTok Newsroom, "Learn why a video is recommended For You"](https://newsroom.tiktok.com/en-us/learn-why-a-video-is-recommended-for-you)
- [OFFICIAL] TikTok's Transparency Center has a current "Introduction to the TikTok recommendation system" page. It could not be fetched here, so I could not check whether it changes the 2020 framing. — [TikTok Transparency Center](https://www.tiktok.com/transparency/en/recommendation-system)
- [3P] One 2026 explainer says that, beyond the 2020 post, TikTok has never explained For You ranking and does not confirm algorithm updates. — [Keywords Everywhere, "TikTok Algorithm in 2026"](https://keywordseverywhere.com/news/social-algorithm-updates/tiktok-algorithm/)
- [3P] Hootsuite's guide (dated Nov 2026) calls watch time and completion rate the strongest signals, with early watch time the single strongest. It says TikTok has not confirmed any point system and that exact weights are proprietary. — [Hootsuite](https://blog.hootsuite.com/tiktok-algorithm/)
- [3P] Buffer's 2026 guide treats actions as signals rather than literal points. It says TikTok doesn't promote content just because it has many likes or comments. — [Buffer](https://buffer.com/resources/tiktok-algorithm/)
- [3P] Sendible calls shares "the MOST IMPORTANT ranking factor", but its own list puts watch time first, so the guide contradicts itself. — [Sendible](https://www.sendible.com/insights/how-does-tiktok-algorithm-work?hs_amp=true)
- [3P, low credibility] A dev.to post says shares and saves have overtaken likes. It is unsourced. — [dev.to](https://dev.to/stklen/tiktok-algorithm-2026-why-shares-and-saves-matter-more-than-likes-2gb4)
- [3P] Darkroom (an agency) frames 2026 strategy around rewatches. — [Darkroom](https://www.darkroomagency.com/observatory/how-tiktok-algorithm-works-in-2026)
- [3P] Metricool's 2026 study (about 2.3M posts from about 92K accounts) found:
  - engagement rate held at 3.67% while views fell about 31% year on year
  - about 96% of a post's reach arrives within its first 10 days

  — [Metricool](https://metricool.com/tiktok-trends/)

### Inferences
- For a clips account, the levers that line up with the official "strong signal" are retention and completion, plus rewatches. Point-value schemes ("share = X points") circulating online are not backed by TikTok.
- Shares and saves are widely believed to outweigh likes. That is plausible, since both signal strong interest, but it is not officially confirmed.

### Gaps
- I found no official or peer-reviewed numbers for the relative weight of shares, saves, comments, likes, follows-from-video or profile visits. No independent 2025–26 study with a published method separates these signals' causal effects.
- I could not confirm whether the Transparency Center page adds signals such as search, skip/swipe-away or "not interested" beyond the 2020 post.
- Dash Hudson, Sprout Social and Later data did not appear in searches.

## 2. How new videos are distributed: test audiences, interest graph vs follower graph, For You vs Following

### Takeaway
Officially, distribution runs on an interest graph: each video is judged on how viewers respond, and follower count is not a direct factor. The For You feed supplies about 70% of views. The popular "test batch of 200–500 viewers, then wider waves" model and the claim that videos now go "follower-first" are third-party claims with no primary source.

### Cited Findings
- [OFFICIAL] Follower count and past hits are not direct ranking factors; each video is tested on how viewers respond. See section 1. — [TikTok Newsroom](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you)
- [3P data] Share of views from the For You page:
  - 72.70% of video views in Jan–Feb 2026 (2,314,756 posts, 92K+ accounts, comparing Jan–Feb 2025 with Jan–Feb 2026)
  - roughly 7 in 10 views, stable year on year
  - another Metricool page says 72.1%, so the figures differ slightly between pages

  — [Metricool](https://metricool.com/tiktok-trends/); [Metricool Instagram vs TikTok](https://metricool.com/instagram-vs-tiktok/)
- [3P, unverified] Claims that new videos go to followers first, with engagement in the first 1–3 hours deciding whether they reach the For You page. They come from growth and seller blogs with commercial interests and no primary source. — [posteverywhere.ai](https://posteverywhere.ai/blog/how-to-get-more-tiktok-followers); [fameflyer](https://fameflyer.com/blog/tiktok-for-you-page-algorithm-2026/)
- [3P, unverified] An initial test batch "typically 200–500 accounts". No primary source. — [Shortimize](https://www.shortimize.com/blog/how-many-views-to-get-on-for-you-page)
- [3P data] Socialinsider's study of about 2M videos gives 2025 average views per post by account size:
  - 1K–5K followers: about 350 views
  - 5K–10K followers: about 945 views
  - a secondary summary says the 1K–5K average fell from 860 (2024) to 350 (2025) while posting frequency rose

  — [Socialinsider via Shortimize/TTS Vibes summaries](https://www.socialinsider.io/blog/how-long-are-tiktok-videos/); [TTS Vibes](https://insights.ttsvibes.com/tiktok-follower-to-engagement-decay-rate/)
- [OFFICIAL, 2024] Rules for For You feed eligibility:
  - **Unoriginal content:** reproduced material with no new or creative changes is ineligible.
  - **Account-level penalty:** an account that repeatedly breaks the standards can be made temporarily ineligible as a whole.
  - **Warnings and strikes:** a first violation brings a warning, later ones strikes.
  - **Age rule:** content made by under-16s is ineligible.

  — [TikTok Community Guidelines: Integrity & Authenticity](https://www.tiktok.com/community-guidelines/en/integrity-authenticity/); [Engadget 2024](https://www.engadget.com/tiktok-is-trying-to-clean-up-its-for-you-recommendations-210057825.html); [Tubefilter 2024](https://www.tubefilter.com/2024/04/18/tiktok-moderation-problematic-content-accounts-on-for-you-page/)
- [OFFICIAL/PRESS] TikTok Studio's "Content Check Lite" checks uploads for For You eligibility before posting. — [Engadget](https://www.engadget.com/social-media/tiktok-content-check-tells-creators-if-their-videos-will-be-blocked-from-for-you-pages-110015168.html)

### Inferences
- A small account is not structurally capped by its follower count. Reach depends on early viewer response, mostly from non-followers on the For You page.
- The "unoriginal/reproduced content" rule bears directly on an entertainment clips account. Reposting TV or film clips without transformation risks being made ineligible for the For You feed (and, separately, IP takedowns). Adding commentary, edits or context is the official route to staying eligible.
- Average views for small accounts appear to have fallen in 2025. Benchmarks of a few hundred views per post for under-5K accounts look normal.

### Gaps
- TikTok does not officially describe test-batch sizes, wave mechanics or a follower-first stage.
- I found no official data on how much the Following feed contributes to views for small accounts.

## 3. What changed in 2025–2026

### Takeaway
The biggest structural change is the US joint venture (TikTok USDS Joint Venture LLC), which closed on 22 Jan 2026. It committed to "retrain, test, and update" the recommendation algorithm on US user data. Reliable sources do not confirm that the retraining is finished, or what it has changed. Product-level changes include:
- an AI-content slider in Manage Topics (Nov 2025)
- Footnotes, TikTok's crowdsourced notes system (US, July 2025)
- continued signals in favour of videos over 1 minute (Creator Rewards rules, data on longer videos)

### Cited Findings
- [PRESS] The deal was completed on 22 Jan 2026. Ownership:
  - Oracle, Silver Lake and MGX hold 15% each
  - ByteDance keeps 19.9%

  The new US entity will retrain the algorithm on US user data, and Oracle handles data storage and security. — [ABC News](https://abcnews.com/Business/tiktok-finalizes-deal-operating-us/story?id=129475609); [TechCrunch](https://techcrunch.com/2026/01/23/heres-whats-you-should-know-about-the-us-tiktok-deal); [Fortune, Dec 2025](https://fortune.com/2025/12/19/tiktok-agrees-u-s-joint-venture-deal-with-oracle-silver-lake-and-mgx/)
- [PRESS] A White House official described the US owners leasing or licensing the algorithm from ByteDance, with Oracle retraining it. Accounts of the mechanics conflict: a licensed copy vs a retrained copy. — [TechCrunch](https://techcrunch.com/2026/01/23/heres-whats-you-should-know-about-the-us-tiktok-deal); [Al Jazeera](https://www.aljazeera.com/news/2026/1/23/who-controls-tiktoks-us-platform-under-new-deal)
- [PRESS] ByteDance-controlled TikTok still runs e-commerce, advertising and marketing on the US platform. — [TechCrunch](https://techcrunch.com/2025/12/30/heres-whats-you-should-know-about-the-us-tiktok-deal)
- [OFFICIAL, as quoted] Joint-venture statement: it "will retrain, test, and update the content recommendation algorithm on U.S. user data". No timeline was published. — [Wikipedia: TikTok USDS](https://en.wikipedia.org/wiki/TikTok_USDS); [Keywords Everywhere](https://keywordseverywhere.com/news/social-algorithm-updates/tiktok-algorithm/)
- [PRESS] Late Jan 2026: users saw stale or irrelevant For You content. The joint venture blamed a power outage at a US data centre. — [Keywords Everywhere summary](https://keywordseverywhere.com/news/social-algorithm-updates/tiktok-algorithm/); [Men's Journal](https://www.mensjournal.com/news/tiktok-issues-statement-confirms-major-algorithm-problems-after-u-s-sale)
- [PRESS] Feb 2026: a TikTok spokesperson told NPR the algorithm had not changed since the new investors took over. Forrester said a "mass exodus… looks overblown" and that most users find the app largely the same. — [CNBC](https://www.cnbc.com/2026/02/16/tiktok-us-joint-venture-user-data-no-mass-exodus-oracle-mgx-silver-lake-larry-ellison-trump.html); NPR via [secondary summary](https://fastclips.app/learn/tiktok-us-algorithm-joint-venture)
- [PRESS] April 2026: user complaints about uncertainty, repeated videos and perceived political shifts in feeds. These are anecdotal. — [Spectrum News, 19 Apr 2026](https://spectrumlocalnews.com/nys/central-ny/news/2026/04/19/tiktok-users-face-uncertainty-as-platform-shifts-algorithm); [eMarketer](https://www.emarketer.com/content/trust-tiktok-s-growth-algorithm-sways-after-us-transition)
- [3P, conflicting] One tool's guide says the US moved to an "Oracle-retrained, US-only model" in April 2026. Another source says retraining was still not complete as of Nov 2026. Sen. Markey (29 May 2026) said the joint venture had not explained what "retraining" means. — [socialscalehub](https://www.socialscalehub.com/academy/tiktok-us-ownership-2026-how-algorithm-changes-impact); [fastclips](https://fastclips.app/learn/tiktok-us-algorithm-joint-venture); Markey release as summarised in search results (original not fetched)
- [OFFICIAL/PRESS] Nov 2025: TikTok added an AI-generated content (AIGC) slider to Manage Topics (Settings > Content Preferences > Manage Topics). Details:
  - it reduces AI content in the For You feed but cannot remove it entirely
  - it does not apply to Search or the Following feed
  - it relies on labels, C2PA Content Credentials and invisible watermarks

  — [TechCrunch](https://techcrunch.com/2025/11/18/tiktok-now-lets-you-choose-how-much-ai-generated-content-you-want-to-see/); [Engadget](https://www.engadget.com/social-media/tiktok-will-let-users-tone-down-the-amount-of-ai-content-in-their-feed-050100596.html); [MacRumors](https://www.macrumors.com/2025/11/19/tiktok-ai-content-limits/)
- [OFFICIAL] Footnotes:
  - test announced 16 Apr 2025; US public launch 30 Jul 2025
  - about 80,000 approved US contributors at launch
  - a footnote does NOT affect a video's For You eligibility or ranking
  - no commitment yet to launch outside the US

  — [TikTok Newsroom, Footnotes](https://newsroom.tiktok.com/en-us/footnotes); [TikTok Newsroom, US rollout](https://newsroom.tiktok.com/rolling-out-tiktok-footnotes-in-the-us?lang=en); [TechCrunch](https://techcrunch.com/2025/07/30/tiktoks-crowdsourced-fact-checks-called-footnotes-launch-in-the-u-s); [Axios](https://www.axios.com/2025/07/30/tiktok-app-update-footnotes-safety-settings)
- [3P data] Evidence on longer videos:
  - **Socialinsider (July 2026):** about 30-second videos get the highest engagement rate; 2–3-minute videos get the most views.
  - **eMarketer:** videos over 1 minute got 63.8% more watch time than 30–60s videos, though 86% of videos were under 1 minute.
  - **Buffer:** the biggest jump in reach comes past 60 seconds.
  - **Metricool 2026:** average length is about 45s and barely changing.

  — [Socialinsider](https://www.socialinsider.io/blog/how-long-are-tiktok-videos/); [eMarketer](https://www.emarketer.com/content/longer-tiktoks-perform-better-new-opportunities-advertisers); [Buffer](https://buffer.com/resources/longer-tiktoks-get-more-views-data/); [Marketing Dive](https://www.marketingdive.com/news/research-tiktok-longer-videos-get-more-reach/743067/); [Metricool](https://metricool.com/tiktok-trends/)

### Inferences
- For a UK/US account the joint venture matters unevenly. US viewers may now be served by a US-retrained model, while UK viewers are on the global system. Behaviour may differ between the two audiences, but no reliable source documents a measurable difference. Creators cannot see which model serves which viewer.
- No source shows TikTok directly boosting long videos in ranking. The push to over 1 minute is economic (Creator Rewards pays only for those) and correlational (more total watch time).

### Gaps
- Whether US retraining is complete, and how US ranking now differs from global, is not confirmed by any official source.
- I did not verify other official 2025–26 feed controls (keyword filters, "Refresh" feed, a "More/less of this topic" expansion) for this period.
- The Markey release and the NPR quote were not read in the original.

## 4. How TikTok Search works and what's known about keyword SEO

### Takeaway
TikTok officially promotes search through Creator Search Insights, and per its 2024 launch post Creator Rewards counts "search value". It has not published how search ranking works. The third-party consensus is that captions, on-screen text, spoken words and hashtags are all indexed, and that keywords placed early and consistently help. This is unconfirmed by TikTok, and no rigorous uplift data exists.

### Cited Findings
- [OFFICIAL/PRESS] Creator Search Insights shows creators what users search for:
  - reached by searching "Creator Search Insights" or via tiktok.com/inspiration
  - filterable by category, or by "For You" to match the creator's niche
  - later versions added trend insights; absolute search volumes are not shown
  - a personalised version was in testing in May 2026

  — [Search Engine Land](https://searchengineland.com/tiktok-creator-search-insights-content-opportunities-462520); [Influencer Marketing Hub](https://influencermarketinghub.com/tiktok-trend-insights-creator-analytics/); [onlinemarketing.de](https://onlinemarketing.de/social-media-marketing/tiktok-personalisierte-creator-search-insights)
- [OFFICIAL, 2024] The Creator Rewards launch post lists "search value" among its reward factors, so content on in-demand search topics can earn more. — [TikTok Newsroom, Creator Rewards (Mar 2024)](https://newsroom.tiktok.com/introducing-the-new-creator-rewards-program?lang=en); [Search Engine Land](https://searchengineland.com/tiktok-creator-search-insights-content-opportunities-462520)
- [OFFICIAL] The 2020 For You post lists captions, sounds and hashtags among the "video information" signals (section 1). — [TikTok Newsroom](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you)
- [3P] Guides describe search indexing as drawing on several inputs (spoken audio, on-screen text through OCR, metadata, engagement, visuals) and advise keywords in the first 3 seconds. They also warn against keyword stuffing. — [Metricool TikTok SEO](https://metricool.com/tiktok-seo/); [Hootsuite TikTok SEO](https://blog.hootsuite.com/tiktok-seo/); [CapCut](https://www.capcut.com/create/tiktok-caption-keywords-search-seo); [Search Engine Land](https://searchengineland.com/why-tiktok-deserves-seo-strategy-481345)
- [3P, unverified] Claims that only in-app text is read by OCR, and that spoken keywords are prioritised. I found no confirmation. — [CapCut](https://www.capcut.com/create/tiktok-caption-keywords-discoverability); [Toptal](https://www.toptal.com/creator/post/tiktok-seo)
- [3P, unverified] Claims that keywords lift visibility by 20–40% have no published method. — via search summary of SEO blogs ([Rise at Seven stats page](https://riseatseven.com/blog/tiktok-seo-statistics/))
- [3P survey] Adobe: 49% of US consumers have used TikTok as a search engine, up from 41% in the 2024 report. — [Adobe Express](https://www.adobe.com/express/learn/blog/using-tiktok-as-a-search-engine)
- [3P/PRESS] TikTok shows automated related-search links under videos and is testing AI overview summaries in search results. Availability varies by market. — [Search Engine Land](https://searchengineland.com/why-tiktok-deserves-seo-strategy-481345); [TikTok World 2026 Newsroom (May 2026)](https://newsroom.tiktok.com/tiktok-world-26-turning-discovery-into-business-growth-with-ai-powered-innovations-vertical-experiences-and-high-impact-brand-solutions?lang=en)
- [3P] Some studies suggest TikTok's use as a search engine may be declining even as TikTok expands search ads. — [eMarketer](https://www.emarketer.com/content/tiktok-expands-ai-ad-stack-defend-its-edge-social)

### Inferences
- For entertainment clips, the practical approach is to name the show, film, person or moment people search for. Put it in the caption, in on-screen text and spoken if possible, and use a few relevant hashtags. This helps search and also helps the classifier understand the video's topic for For You matching. It costs little even though the weighting is unconfirmed.
- Searches with high demand and few results (from Creator Search Insights) may also raise Creator Rewards earnings through "search value".

### Gaps
- I found no official TikTok documentation of search-ranking factors, or of whether spoken words and OCR text are weighted against captions.
- No credible controlled study quantifies the SEO uplift.

## 5. Creator Rewards Program: eligibility, qualified views, RPM

### Takeaway
Third-party guides consistently report these requirements, which match TikTok's 2024 terms:
- an adult personal account in an eligible country (UK and US included)
- 10K followers and 100K views in the last 30 days
- original videos of at least or over 1 minute

Only qualified For You views pay. These are unique views, reportedly 5+ seconds, after the first 1,000 on a video. Reported RPM is roughly $0.40–$1.00 per 1,000 qualified views, with US figures up to about $2. TikTok publishes no rate.

### Cited Findings
- [OFFICIAL, Mar 2024] The Creator Rewards Program replaced the Creator Fund and pays for videos over 1 minute. Rewards factors: originality, play duration, search value, audience engagement. — [TikTok Newsroom](https://newsroom.tiktok.com/introducing-the-new-creator-rewards-program?lang=en)
- [3P, multiple agree] Account requirements:
  - 18+
  - personal account (not Business, Organisation, Government or political)
  - 10,000 followers
  - 100,000 video views in the last 30 days
  - good standing

  — [Lilach Bullock](https://www.lilachbullock.com/tiktok-creator-rewards-by-the-numbers/); [Sirency](https://www.sirency.com/blog/tiktok-creator-rewards-program-eligibility); [Monetag](https://monetag.com/blog/tiktok-monetization-requirements/)
- [3P] Eligible countries: US, UK, Germany, Japan, South Korea, France, Mexico, Brazil. Creators must live in and register their account in one of these, and reportedly only views from those countries count. One guide adds Morocco, which is unconfirmed. Canada and Australia are not included. — [shortsfast](https://shortsfast.com/blog/tiktok-creator-rewards-eligibility-2026/); [vpntous](https://vpntous.com/guides/tiktok-creator-rewards-countries); [monetizednow](https://monetizednow.com/creator-rewards-countries)
- [3P] Video requirements:
  - **Length:** Creator Academy wording varies between "over 1 minute" and "at least 1 minute", so guides advise more than 60s to be safe.
  - **Originality:** videos must be original and posted after joining.
  - **Exclusions:** Duets, Stitches, photo posts and ads don't qualify.
  - **Threshold:** a video starts earning after 1,000 qualified For You views.

  — [Brillay](https://brillay.com/resources/tiktok-creator-rewards-requirements); [tallyterms](https://tallyterms.com/blog/tiktok-creator-rewards-program-requirements); [ManyChat](https://manychat.com/blog/tiktok-creator-rewards-program/)
- [3P] A qualified view is a unique For You feed view, reportedly watched for more than 5 seconds. Repeat views from the same account don't count again. — [ttcalculator](https://ttcalculator.net/learn/creator-rewards-program/); [Stack Influence](https://stackinfluence.com/blog/tiktok-pay-per-view-what-creators-earn-in-2026)
- [3P] Reported RPM per 1,000 qualified views:
  - $0.36–$1.04 ([Mubert](https://mubert.com/blog/?p=5211))
  - $0.40–$1.00 ([Soundstripe](https://www.soundstripe.com/blogs/how-much-does-tiktok-pay-per-view))
  - $0.50–$2.00 for US creators, self-reported ([ttcalculator](https://ttcalculator.net/learn/creator-rewards-program/))
  - about $0.80 average in a June 2026 analysis ([Stack Influence](https://stackinfluence.com/blog/tiktok-pay-per-view-what-creators-earn-in-2026))
- [3P] Some creator-focused outlets report US reach and payout drops after the joint venture. Weak sourcing. — [Keywords Everywhere summary](https://keywordseverywhere.com/news/social-algorithm-updates/tiktok-algorithm/)

### Inferences
- For a clips account, the originality requirement is the main risk. Lightly edited third-party clips are likely to fail both For You eligibility and Creator Rewards originality checks. Clips need substantial transformation such as commentary, compilation with narrative, or reaction.
- At about $0.40–$1.00 RPM, 1M qualified views would earn roughly $400–$1,000 (arithmetic on the reported ranges). Revenue only becomes meaningful at scale.

### Gaps
- I could not read TikTok's live Creator Academy or support pages, so the current thresholds, country list, qualified-view definition (the 5-second rule) and the over/at-least 1 minute wording are unverified against the official text.
- No official RPM data exists.
- I found no reliable data on UK vs US RPM differences, or on whether the joint venture changed US Creator Rewards terms.
