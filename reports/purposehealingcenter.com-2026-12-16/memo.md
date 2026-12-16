# Purpose Healing Center: the five problems most likely costing calls and admissions

> **Draft for a person to check before it goes anywhere.** Nothing here has been verified by hand beyond the evidence cited.

**Summary.** This is an outside-in audit of purposehealingcenter.com, run on 2026-12-16 (second run that day) from public information and free tools. The site targets **detox and rehab in Phoenix**: its own titles, H1s, menus and Business Profile name say so. The main search checked was *alcohol detox phoenix*. Purpose is **#1 in the Google map pack** for it, but its own website isn't in the top 20, and most AI assistants leave it out. The two winning competitors audited the same way have no on-page feature Purpose lacks. What sets Purpose apart is extra competing pages and hidden keyword lists. Problems are ranked by likely cost in calls and admissions (impact × confidence), not by traffic. Labels: *M* measured · *D* derived · *I* inferred.

| # | Problem | Stage | Why it costs calls and admissions | Evidence | Fix | Effort |
|---|---|---|---|---|---|---|
| 1 | **No single Phoenix detox page, and the Business Profile named "Detox - Phoenix" sends people to a rehab page.** 3 pages compete for detox + Phoenix (the winners have 1 and 0) *(M)*. None ranks in the top 20; a directory page about Purpose ranks #12 *(M)*. The landing page's H1 says "Rehab" *(M)*. "Phoenix Inpatient" in the menu redirects to a Scottsdale-titled page *(M)* | Found | People searching for detox in Phoenix are the closest to calling. They click competitors, or a directory that may send them elsewhere *(I)* | F1–F3, R4 · `findings.md` #1–5, `report.md` §3, `benchmark.md`, `evidence.md` | One Phoenix detox page; merge the other two into it with 301 redirects; put "detox" in the landing page's H1 or point the Profile to the detox page; give Phoenix Inpatient a Phoenix page or relabel the menu | Days |
| 2 | **Hidden keyword lists, including competitor names, injected by an SEO automation tool**: hidden blocks on 8 of 24 pages, automation code on all 24 *(M)*. Plus 595 sitemap URLs in template families *(M)*. Neither winner has hidden text or this code *(M)* | Risk | Google's spam policies prohibit hidden text and keyword stuffing (S1). If Google acts on it, visibility can drop site-wide *(I)*. This is the one risk that can take everything else down | R1–R3 · `findings.md` #6–8, `report.md` §5–6 | Turn off the tool's hidden "NLP", "missing keywords" and "inlinks" modules; remove competitor names from page text and structured data; review the template families, merging or noindexing thin pages | Hours (tool) · weeks (templates) |
| 3 | **On a phone, the page Google Maps sends people to hides the call button.** No call button on the first screen; the chat bubble covers the fixed call bar *(M, two captures)*. The homepage call bar is covered the same way | Called | Every Maps visitor who checks the website before calling lands here, at the moment they're ready to call *(I)* | K1 · `screenshots/locations-arizona-phoenix-phone-first.png`, `home-phone-first.png`, `capture.json` | Move the chat bubble off the call bar on phones; add a call button and the Google rating to the first screen | Hours |
| 4 | **Detox pages don't say who pays.** `/phoenix-detox/` and `/medical-detox/` name no insurance in their content; AHCCCS appears there only in the menu. License numbers appear on 1 of 24 pages *(M)*. The winners don't show these either *(M)*, so this is a missed edge, not a gap behind them | Chosen | "Will my insurance cover it?" decides the call *(I)*. A visitor who can't see it on the detox page may call the next center | C1, C2 · `findings.md` #9–10, `report.md` §4, `benchmark.md` | Add a short block near the top of every detox and rehab page: AHCCCS and carriers, AZDHS license numbers, Joint Commission, and a "verify your insurance" call button | Hours |
| 5 | **AI answers leave Purpose out.** Claude and Google AI Mode don't name it; ChatGPT names no centers; only Gemini names it, through Google Maps *(M, 1 run each; Perplexity not run)*. The answers cite directories and authority lists *(M)*. *Taken as #5 under the one-AI-problem rule; it scores below #1–4* | Found · AI | Families asking an assistant get a shortlist without Purpose *(I)* | F4–F6 · `findings.md` #14–16, `evidence.md` | Claim and complete listings on the sources the answers cite (FindTreatment.gov, Psychology Today, which currently lists Purpose under Scottsdale, city and state lists); keep facts in page text; confirm in the firewall logs that AI search crawlers aren't challenged | Days |

**Quick wins.**
- #3: move the chat bubble, add a first-screen call button. Hours.
- #4: the payment and license block. Hours.
- #2: turn off the hidden injection modules. Hours.

## With Search Console and call tracking access

- **Search Console first:**
  - Queries and pages for detox and rehab in Phoenix: which of the three competing pages Google shows, and for what (#1).
  - Any manual action or spam notice (#2).
  - Indexing and clicks of the template families (#2).
  - Clicks to `/phoenix-inpatient-rehab/` and where they land (#1).
- **Call tracking:**
  - Calls by landing page and by source, Business Profile call button vs. website. This shows whether the website loses calls that Maps wins (#1, #3).
  - Whether phone visitors on the location page call less than desktop visitors (#3).
  - Whether detox-page visitors call less than location-page visitors (#4).
- **What that access would add:** a real estimate of calls lost per problem (clicks × the page's call rate) instead of "likely", and a before/after read for each fix.
- **Firewall logs:** whether OAI-SearchBot, Claude-SearchBot and PerplexityBot get through the bot protection, which challenged our browser (#5).

## Limitations

- **Outside-in only.** There was no Search Console, analytics or call tracking, so impact is ranked as *likely*, not counted.
- **Google results.** They were recorded by hand on one day, for **one search** (*alcohol detox phoenix*), not in-market. The other searches the site targets (drug rehab, inpatient rehab, AHCCCS rehab, brand) and the `site:` check were not recorded. No SerpApi key was set.
- **AI answers: one run per assistant**, and Perplexity was not run. The workflow calls for 3 each. **#5 rests on single runs.** No Gemini key was set.
- **Captures.**
  - The site's bot protection blocked the automated browser on `/phoenix-detox/`, so that page was checked from raw HTML only.
  - #3 rests on screenshots from two runs on the same day.
  - The automated overlap check missed the chat bubble; the screenshots show it.
- **Form friction** (insurance form asking for date of birth and member ID) was seen once, on manual screenshots from the first run. It is not ranked and needs a recheck.
- **Benchmark.** It covers 2 of 4 winners (Calvary, Desert Cove). Desert Mountain Health's website and "The Phoenix Center" could not be identified. Desert Cove's audited page may not be the one that ranks, and that page says Desert Cove refers detox patients elsewhere.
- **Not measured:**
  - mobile speed (no PageSpeed key)
  - whether the template-family pages are thin (not read page by page)
  - Purpose's listing status on most directories the AI answers cite
