# Purpose Healing Center: the five problems most likely costing calls and admissions

**Summary.** Outside-in audit of purposehealingcenter.com, 2026-12-16, from public information and free tools. The site targets **detox and rehab in Phoenix** (its own titles, H1s and Business Profile name); the main search checked was *alcohol detox phoenix*. Purpose is **#1 in the Google map pack** for it, but its own website isn't in the top 20, and most AI assistants leave it out. Ranked by likely cost in calls and admissions, not traffic. Labels: *M* measured · *I* inferred.

| # | Problem | Stage | Why it costs calls and admissions | Evidence | Fix | Effort |
|---|---|---|---|---|---|---|
| 1 | **Three pages compete for "detox Phoenix", and the profile named "Detox - Phoenix" sends people to a rehab page.** None ranks in the top 20 *(M)*; a directory page about Purpose ranks above them *(M)* | Found | People searching for detox in Phoenix are the closest to calling. They click competitors and a directory that may send them elsewhere *(I)* | F1–F3, R4 · `report.md` §3, `research/purpose-healing-center/evidence.md` | One Phoenix detox page; merge the others into it with redirects; put detox in the landing page's H1 or link the profile to the detox page | Days |
| 2 | **Hidden keyword lists, including competitor names, injected by an SEO tool across the site**, plus 595 pages with large template families *(M)* | Risk | Google's spam policies prohibit hidden text and keyword stuffing (S1). If acted on, visibility can drop site-wide *(I)*: the one risk that can take everything else down | R1–R3 · `report.md` §2, §5–6 | Turn off the tool's hidden injections; remove competitor names; review template families for unique value, merge or noindex the thin ones | Hours (tool) · weeks (templates) |
| 3 | **Detox pages don't say who pays.** AHCCCS, insurers and the state license numbers appear only on the location page *(M)* | Chosen | "Will my insurance cover it?" decides the call *(I)*. A visitor who can't see it on the detox page may call the next center | C1, C2 · `report.md` §4 | A short block near the top of every detox and rehab page: AHCCCS + carriers, license numbers, Joint Commission, and a "verify your insurance" call button | Hours |
| 4 | **On a phone, the page Google Maps sends people to hides the call button.** No call button on the first screen; the fixed call bar is covered by the chat bubble *(M, screenshot)* | Called | Every Maps visitor who checks the website before calling lands here *(I)* | K1 · `screenshots/locations-arizona-phoenix-phone-first.png` | Move the chat bubble off the call bar; add a call button to the first screen | Hours |
| 5 | **AI answers leave Purpose out.** Claude and Google AI Mode don't name it; ChatGPT names no centers; only Gemini names it, through Google Maps *(M, 1 run each)*. The answers cite directories and authority lists *(M)* | Found · AI | Families asking an assistant get a shortlist without Purpose *(I)* | F4–F6 · `evidence.md` | Claim and complete listings on the directories the answers cite (FindTreatment.gov, Psychology Today, city and state lists); keep facts in page text; confirm in the firewall logs that AI search crawlers aren't challenged | Days |

**Quick wins.** #3 and #4 (hours each); turning off the hidden injections in #2.

## With Search Console and call tracking access

- **Search Console first:** the queries and pages for detox and rehab in Phoenix. Which of the competing pages Google shows, for what, and whether clicks moved when pages were added (#1). Any manual action or spam notice (#2). Indexing of the template families (#2).
- **Call tracking:** calls by landing page and by source: Business Profile call button vs. website. That shows whether the website loses the calls Maps wins (#1, #4), and whether detox-page visitors call less than location-page visitors (#3).
- **Analysis it would add:** a real estimate of calls lost per problem (clicks × the page's call rate) instead of "likely", and a before/after read for each fix.
- **Firewall logs:** whether OAI-SearchBot, Claude-SearchBot and PerplexityBot are let through (#5).

## Limitations

- Outside-in only: no Search Console, analytics or call tracking, so impact is ranked as *likely*, not counted.
- Google results were recorded by hand on one day for one search; positions vary by device, time and location.
- AI answers: one run per assistant. The workflow calls for 3; this run's #5 rests on single runs.
- The site's bot protection blocked automated browser captures after the first page; 3 of 4 pages were checked from manual screenshots.
- Not measured: mobile speed (no PageSpeed key in this run), the benchmark against winning pages (no competitor pages recorded), directory listings' status.
