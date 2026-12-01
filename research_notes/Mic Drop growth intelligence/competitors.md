# Mic Drop (@themicdrop.tv): competitor intelligence

Research date: 2026-12-01. Working notes are in English; the user-facing report will be in Portuguese.
Companion database: `competitors.csv` (30 accounts, 17 columns).

## 1. Method, sources and limits

- **No scraping of tiktok.com.** No TikTok page was opened or requested automatically. Every number comes from a third-party public page or from the press.
- **Sources that worked:**
  - **CreatorDB** (`creatordb.app/creatorstats/<slug>`): free public pages. They give per-platform followers, 30/90-day growth, posts per week, engagement and last upload. On many accounts the TikTok figure is rounded and shows "+0" growth over 30 days, so it may be stale. Treat it as approximate.
  - **TokPortal** (`tokportal.com/tool/tiktok-profile-analytics-checker/<handle>`): public cached snapshots, each with a "Scraped" date. They give followers, total videos, engagement rate (ER) and the average views, likes, comments and shares of the last 10 videos. I only read pages that already existed and were indexed; I did not trigger new checks.
  - **IQFluence** free reports: some are TikTok, some Instagram, and I label each one. The "popular posts" figures on its public page are unlabelled and probably mean likes and comments.
  - **Press and case studies:** Little Dot Studios (Graham Norton), LateNighter, The Hollywood Reporter (Fallon), Rolling Stone (Theo Von, Matt Rife), Tubefilter and Chortle (Chicken Shop Date), BBC via Yahoo UK (crowd work), and AutoClip and CoHost guides (clip craft; these are vendor sources, so lower weight).
- **Blocked or not usable:**
  - Social Blade returned HTTP 403 to fetches, and its host is not on the session allowlist for WebFetch. Social Blade figures appear only as search-engine snippets and are marked that way.
  - HypeAuditor returned 403. Exolyt renders client-side with no data.
  - If Social Blade is allowed in the network settings, a second pass could fill most of the gaps marked "not available".
- **Qualitative fields** (hook, cover, CTA) marked "[analyst observation, not verified on-platform]" are general knowledge of these brands. A human should check them in the app before quoting them. Gaps are written as "not available"; no numbers were made up.

## 2. Snapshot table (followers, with date and source)

| # | Account | Pillar | Ctry | Followers | Date | Source | Growth signal |
|---|---|---|---|---|---|---|---|
| 1 | @fallontonight | P3 | US | ~30M | 2026-09-09 | LateNighter | Most-followed TV show on TikTok |
| 2 | @matt_rife | P1 | US | 20,550,793 | 2026-11-08 | TokPortal | Avg views (last 10) 23.2M |
| 3 | @ladbible | P3/P4/F | UK | 16.2M | 2026-12-01 | CreatorDB | 7.2 posts/wk |
| 4 | @nbcsnl | P3 | US | 15.2M | 2026-12-01 | CreatorDB | +410K in 30d |
| 5 | @shxtsngigs | P2 | UK | 8.8M | 2026-12-01 | CreatorDB | +100K in 90d; ER 14.2% |
| 6 | @theovon | P2/P1 | US | 8.1M | 2026-12-01 | CreatorDB | 1.4 posts/wk |
| 7 | @sidemen | F | UK | 7.4M | 2026-12-01 | CreatorDB | ER 15.2% |
| 8 | @comedycentral | P1/P3 | US | 6.2M | 2026-12-01 | CreatorDB | 6.8 posts/wk |
| 9 | @bertkreischer | P2/P1 | US | 3.8M | 2026-12-01 | CreatorDB | |
| 10 | @jimmykimmellive | P3 | US | 3.3M | 2026-12-01 | CreatorDB | only 1.6 TikTok posts/wk |
| 11 | @betasquad | F | UK | 3,134,330 | 2026-07-02 | TokPortal | ER 18%; avg views 189K |
| 12 | Graham Norton Show | P3 | UK | 2.9M | ~2024-04 | Little Dot case study | 756.6M views over 14 months |
| 13 | @chickenshopdate | P3/F | UK | 2.3M | 2026-12-01 | CreatorDB | Series ended Nov 2026 |
| 14 | @funny.laugh55 | generic | ? | 1,689,384 | 2026-07-23 | TokPortal | Avg views 2.9M from only 260 videos |
| 15 | @doac.clips | P2 | UK | 915K | ≤2026-01-29 | CoHost screenshot | |
| 16 | @softwhiteunderbelly | P4 | US | 797K | 2026-11-25 | IQFluence | +12.06% in a month (734.5K on 2026-10-07, CreatorDB) |
| 17 | @jeffleesoncomedy | P1 | US | 217,190 | 2026-08-31 | TokPortal | Avg views 1.26M = 5.8x followers |
| 18 | @patsmithcomedy | P1 | US | 183,024 | 2026-09-28 | TokPortal | Avg views 143K |
| 19 | Flagrant (official) | P2 | US | 61.5K | ~2023 (stale) | NetInfluencer | weak official TikTok |
| 20 | @andrewlawrencecomedy | P1 | UK | 33,123 | 2026-08-31 | TokPortal | Avg views 30.8K |
| 21 | @viralpodcast_fyp | P2 | ? | 12,835 | 2026-11-07 | TokPortal | Avg views 46K = 3.6x followers |
| 22 | @finnfeeneycomedy | P1 | ? | 7,659 | 2026-09-28 | TokPortal | Avg views 322K = 42x followers (breakout) |
| 23 | @mic.drop.clips0 | P2/P4 | ? | 42 | 2026-10-28 | TokPortal | Namesake; brand-confusion risk |
| 24 | @andrewschulz | P1/P2 | US | not available (IG 4.6M, 2026-11-30) | | IQFluence (IG) | |
| 25 | Kill Tony | P1/P2 | US | not available (IG @killtonyshow 816K, 2026-11-26) | | IQFluence (IG) | |
| 26 | @hotones | P3/F | US | not available (385M TikTok views "this year", undated article) | | Yahoo/Variety | |
| 27 | @jubilee | P4/F | US | not available (1.5M, undated student paper) | | | 380M+ monthly views cross-platform |
| 28 | Paul Smith (UK) | P1 | UK | not available | | BBC/Yahoo UK | 1000+ crowd-work clips |
| 29 | Have A Word | P2 | UK | not available | | Rolling Stone UK | ~30K Patreon supporters |
| 30 | @themoth | P4 | US | not available | | | |

## 3. Profiles by pillar

### P2: Podcast clips

**@doac.clips** (The Diary of a CEO, official clips; UK host, global audience)
- 915K followers in a screenshot inside a CoHost article published 2026-01-29.
- Pins the best clips at the top of the grid as a "start here" shelf.
- Steven Bartlett also posts "guess the next guest" teasers (per CoHost). That is a native, comment-driving pre-release format.
- **Lesson:** use teaser posts before a Mic Drop series drop ("Who's on THE MIC DROP LIST this week?").

**@theovon** (This Past Weekend)
- 8.1M (CreatorDB, 2026-12-01), about 1.4 posts a week, engagement 9.0%.
- Rolling Stone (2023-04-27) reported 2 billion TikTok views, more than half of them from fan-edited clips.
- AutoClip (vendor) describes Theo as the "storyteller" archetype: 40–90s cuts that start on the first funny line and end after the laugh. These clips keep earning views for months.
- **Lesson:** the top shows are saturated. Mic Drop should own a narrow angle (e.g. "the guest that broke Theo") or curate across several shows.

**@shxtsngigs** (UK)
- 8.8M TikTok (CreatorDB, 2026-12-01; low-medium confidence), about 5.1 posts a week, engagement 14.2%. Instagram grew +229K in 30 days.
- Duo banter, with tours across South Africa, North America, the UK and Ireland.
- **Lesson:** UK viewers reward two-person back-and-forth. Favour clips with banter between two people over monologues.

**@bertkreischer**
- 3.8M (CreatorDB).
- "Party comic" archetype: 20–40s clips, the energy peak in the first frame, and views that die within a few weeks.
- **Lesson:** speed matters more than selection for this kind of source.

**Flagrant**
- The official TikTok looked small: 61.5K in an undated, roughly 2023 NetInfluencer profile.
- A "FLAGRANT CLIPS" aggregate channel shows 293.1M views on rosetta.to (platform unclear).
- **Lesson:** where a show under-serves TikTok, fan pages take the reach. Rights must be checked.

**@viralpodcast_fyp** (small fan page)
- 12,835 followers and 203 videos. Average views of the last 10 videos are 46,393; engagement 9.86% (TokPortal, 2026-11-07).
- Bio: "Funny podcast clips". No brand, no formats.
- **Lesson:** this is what a page with no brand achieves. Mic Drop's edge has to be its editorial identity.

**@funny.laugh55** (large generic aggregator)
- 1.69M followers and only 260 videos. Average views of the last 10 are 2.9M (TokPortal, 2026-07-23).
- **Lesson:** a few strongly selected clips can beat volume. It is a benchmark for selection quality, not a model for the brand.

**@mic.drop.clips0** (namesake)
- 42 followers and 15 videos (TokPortal, 2026-10-28).
- Bio: "Memorable podcast moments / Surprising stories & conversations / Clips worth hearing". That is almost the same positioning as Mic Drop P2 and P4.
- **Lesson:** protect the name and visual signature, and claim the handle on other platforms.

**Kill Tony**
- TikTok handle and number not available. Instagram @killtonyshow had 816K on 2026-11-26 (IQFluence).
- The "bucket pull" format is a rule anyone can explain in one line: an unknown comic gets one minute, then the panel reacts.
- **Lesson:** every Mic Drop format needs a rule that simple.

**Have A Word** (UK)
- TikTok not available. About 30K Patreon supporters (Rolling Stone UK); Chortle Best Podcast 2022.
- **Lesson:** mid-tier UK comedy podcasts are clipped far less than US shows. This is the least saturated P2 lane for a UK/US page, subject to permission.

### P1: Stand-up and crowd work

**@matt_rife**
- 20.55M followers and 418 videos. Average views of the last 10 are 23.2M; engagement 14.02% (TokPortal, 2026-11-08).
- Crowd work built his career: "Lazy Hero" got about 20M views within days (Rolling Stone).
- **Lesson:** title a clip by the audience member ("the guy who…"), not by the comic.

**@jeffleesoncomedy**
- 217K followers. Average views of the last 10 are 1.26M (5.8x followers) (TokPortal, 2026-08-31).
- Crowd work plus improv. His venue bio claims 50M+ clip views (self-reported).
- This is the fast-growth mid-tier profile Mic Drop should source from, with credit.

**@patsmithcomedy**
- 183K followers, average views 143K (TokPortal, 2026-09-28).
- Healthy mid-tier baseline: average views about 0.8x followers.

**@finnfeeneycomedy**
- 7.7K followers, 46 videos, average views 322K (42x followers) (TokPortal, 2026-09-28).
- Breakout pattern. Mic Drop can scout comics whose views far exceed their followers and feature them early.

**Paul Smith** (Liverpool)
- TikTok number not available. More than 1,000 crowd-work clips from Hot Water Comedy Club; now plays arenas (BBC/Yahoo UK).
- Edinburgh MC Liam Withnail copied the model, posting a crowd-work clip every day for 3 months.
- UK comedian Ali Woods has 17M+ likes but says live-clip comments are harsher than sketch comments.
- **Lesson:** a "UK crowd work of the week" series is a defensible UK lane. Moderate comments.

**@andrewlawrencecomedy** (UK)
- 33K followers, average views 30.8K (TokPortal, 2026-08-31).
- Small-UK-comic baseline.

**@comedycentral**
- 6.2M (CreatorDB), about 6.8 posts a week. Archive specials and roasts.
- The Daily Show separately reached 10M TikTok followers (LateNighter).

### P3: Talk shows and celebrities

**@fallontonight**
- About 30M (LateNighter, 2026-09-09). The most-followed TV show on TikTok, ahead of Stranger Things, Squid Game and Love Island.
- Top TikTok hits:
  - Stranger Things "Rap Recap": 197M views on TikTok (270M across platforms).
  - Malala "Beez in the Trap" trend clip: 109M views (THR).
  - Dolly Parton tribute posts: 100M+ across accounts.
- Strategy: YouTube carries long interviews; TikTok and Instagram carry short viral moments; Fallon himself brings TikTok trends into the show.
- **Lesson:** react within hours to cultural moments (deaths, premieres, trends) using archive clips.

**The Graham Norton Show** (UK, run by Little Dot Studios)
- 2.9M followers and 139.3M likes; 756.6M views between Feb 2023 and Apr 2024. Started from zero in Jan 2021.
- Strategy:
  - Repackage the archive with bespoke edits, sound effects and dynamic subtitles.
  - About 1/3 evergreen, 2/3 tied to current news.
  - Plan each quarter around the entertainment calendar, plus last-minute trend swaps.
  - Raised output from 8 to 30 posts a month when the 2023 strikes left a content gap.
  - Targets: at least 50% of viewers under 35, and at least 50% of viewing from outside the UK.
- Hits: Matthew Perry/Friends tribute about 15M views; Austin Butler 7M; Margot Robbie 5.1M; Zendaya 4M.
- **This is the closest blueprint for Mic Drop P3.**
- Related: BBC's Michael McIntyre's Big Show series 9 had 250M views, and its "Remember Me?" segment alone had 120M (Chortle, 2026-06-23).

**@jimmykimmellive**
- 3.3M (CreatorDB). Only about 1.6 TikTok posts a week, against 11.4 a week on YouTube.
- **Lesson:** posting cadence explains much of the gap with Fallon.

**@nbcsnl**
- 15.2M, +410K in 30 days, about 7.9 posts a week (CreatorDB).
- The weekly season rhythm works like an appointment, so Mic Drop formats should drop on fixed days.

**@chickenshopdate** (UK)
- 2.3M (CreatorDB), about 4.2 posts a week.
- The series ended after 12 years; the finale was released 2026-11-27 (Wikipedia/Tubefilter) after a cinema screening on 24 Nov.
- It was recognisable in one frame (the chicken shop setting) with a deadpan, awkward tone.
- Its end leaves a gap in UK awkward celebrity humour.

**@hotones**
- TikTok followers not available. A Yahoo/Variety piece (undated) cites 385M TikTok views "this year" and 8.6M followers across platforms.
- Named series: Versus and Game Night. New 1–5 minute social originals (First We Feast).
- The escalating structure (wings get hotter) suits countdowns.

### P4: Stories and conversations

**@softwhiteunderbelly**
- 797K, +12.06% in a month (IQFluence, 2026-11-25). CreatorDB had 734.5K on 2026-10-07, at about 2.8 posts a week.
- Grew from about 70K in Nov 2023 (Daily Dot).
- Format:
  - Title: "interview and portrait of [Name], [one-line identity]".
  - CTA: "Full video available on YouTube" plus very long hashtag stacks.
  - Top posts: 722k/17k (9 Aug) and 436k/4.2k (21 Jan). The public page does not label the metric.
- Criticised as "exploitative" (Daily Dot), which is a reputational risk to avoid.

**@jubilee**
- TikTok not available (1.5M in an undated student paper). 380M+ monthly views across platforms.
- Named formats: Surrounded, Middle Ground, Odd One Out. New short-form series: People Spotting and Dateable.
- Model: long-form first, clips used as distribution.

**@themoth**
- TikTok not available; only 644K+ combined socials (Apr 2024).
- Strong storytelling IP with a weak TikTok footprint, so the "true story cut at the twist" lane is under-served.

### Hybrid and editorial (clips plus original formats)

**@ladbible** (UK)
- 16.2M, about 7.2 posts a week (CreatorDB).
- Mixes viral clips, celebrity interviews and its own series. The closest structural analogue to Mic Drop's model.

**@betasquad** (UK)
- 3.13M, ER 18%, average views 189K (TokPortal, 2026-07-02).
- Competitive "who wins" challenges.
- **Lesson:** WHO WINS? should ask viewers to vote in the comments.

**@sidemen** (UK)
- 7.4M, about 6.8 posts a week, engagement 15.2% (CreatorDB).
- Named weekly series (Sidemen Sundays) build a viewing habit.

**Ranking / "Who wins" gap**
- No sizeable TikTok account was found that does comedian or podcast-guest rankings, top 5s or "who wins" match-ups.
- Searches surfaced only tiny accounts (@top5pg, 721 followers; @rankersgg, 93 followers; TokPortal) and print rankings (Complex, "Funniest People on the Internet, Ranked").
- **This is the clearest white space for Mic Drop's original formats.**

## 4. Cross-account patterns and lessons for Mic Drop (without copying)

1. **Clips without a brand plateau.** @viralpodcast_fyp and @funny.laugh55 show reach without identity. The accounts that compound (Graham Norton, Fallon, Jubilee, Kill Tony) attach clips to a recognisable frame. Mic Drop's TOP 5, WHO WINS?, THE MIC DROP LIST and RANKED should look the same every time: same title card, colour and day of the week.
2. **Views far above followers is the scouting signal.** @finnfeeneycomedy (42x) and @jeffleesoncomedy (5.8x) are breaking out. Featuring rising comics early, with credit and permission, earns goodwill and permission to repost.
3. **Reactive calendar.** Little Dot's "1/3 evergreen, 2/3 reactive" split and Fallon's same-day tributes. Keep a release and events calendar (specials, tours, premieres, award shows) and a searchable archive of clips you are allowed to use.
4. **Cadence.** Kimmel (1.6 posts a week, 3.3M) against Fallon and SNL (high cadence, 15–30M). The vendor guidance for clip pages is 2–4 posts a day, but consistency beats volume.
5. **Clip length by source type** (AutoClip, a vendor source):
   - Storyteller podcasts: 50–90s.
   - Party-comic podcasts: 20–40s.
   - Conversational podcasts: 60–120s.
   - Crowd work: start on the audience member's answer.
   - Do not mix archetypes randomly on one feed; group them into series.
6. **Rights.** AutoClip notes that permission, not fair use, is what protects a clip page, and that some shows enforce. Credit the show in every caption and keep a list of shows that tolerate or allow clipping.
7. **UK angle is under-served.** UK podcast and crowd-work clips (Have A Word, Paul Smith-style MC crowd work, Shxtsngigs-style banter) are far less clipped than US sources.
8. **Brand protection.** @mic.drop.clips0 shares Mic Drop's positioning, so a consistent name and visual identity across platforms matters.
9. **Comment-driving mechanics.** Jubilee-style "guess who" or "odd one out" premises and Beta Squad competitions suit WHO WINS? and RANKED. End on a question ("Who wins? Comment 1 or 2").

## 5. Open gaps (next pass)

- **Social Blade.** If socialblade.com and hypeauditor.com are allowed in the session's network settings, refresh follower counts and 30-day growth for every row and fill the "not available" handles: Hot Ones, Jubilee, The Moth, Graham Norton, Kill Tony, Andrew Schulz, Paul Smith and Have A Word.
- **Manual in-app check.** Someone should check the in-app details (covers, hooks, durations, CTAs) on 10 recent videos per account. This can only be done by a human using the TikTok app. Fields marked "[analyst observation]" need this check.
- **Small UK/US clip pages.** Search for more small clip pages, ideally with 10K–200K followers and recurring series.
