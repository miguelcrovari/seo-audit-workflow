# Findings: Purpose Healing Center, 2026-12-16 (second run)

Stage 9 of `audit-site`. One line per problem. Check IDs are from `checklists/checks.md`. Evidence files are in this folder unless noted. Labels: **M** measured · **D** derived · **I** inferred.

Run inputs:
- Search, AI answers and Business Profile: `research/purpose-healing-center/evidence.md`, recorded by hand earlier the same day. No SerpApi, Gemini or PageSpeed key was set, so `serp.md`, `ai_answers.md` and speed are absent.
- Site measurements: `audit.py` (25 fetches, 24 distinct pages; `report.md`, `data.json`).
- Captures: `capture.mjs` (`capture.json`, `screenshots/`).
- Benchmark: `benchmark.md`.
- Conversion review: the `cro` skill (below).

## What the site targets (stage 3)

Its own titles, H1s, URLs and Business Profile name *(M, `report.md` §2–3, `evidence.md`)* target two things:
- **Detox in Phoenix:** `/phoenix-detox/`, `/north-phoenix-detox/` and `/downtown-phoenix-detox/`. The menu item "Phoenix Detox" points to the first. The Business Profile is named "Purpose Healing Center Drug and Alcohol Detox - Phoenix".
- **Rehab in Phoenix and Arizona:** `/locations-arizona-phoenix/`, `/alcohol-rehab-arizona/`, the homepage H1, and the menu items "Phoenix Inpatient" and "Phoenix Outpatient".

Main search for this run: *alcohol detox phoenix*. Only that search has Google results recorded. The others the site targets (*drug rehab phoenix*, *inpatient rehab phoenix*, *rehab that accepts ahcccs phoenix*, the brand) were not recorded.

## Findings

| # | Check | Stage | What was seen | Evidence | Label |
|---|---|---|---|---|---|
| 1 | F1 | Found | Own site not in Google's top 20 for *alcohol detox phoenix*. A directory page about Purpose (alcohol.org) ranks #12. Purpose is #1 in the map pack | `research/purpose-healing-center/evidence.md` §Google | M (1 hand-recorded search) |
| 2 | F2 | Found | 3 pages have *detox* **and** *Phoenix* in title, H1 or URL (`/phoenix-detox/`, `/north-phoenix-detox/`, `/downtown-phoenix-detox/`). 10 more have *detox* in title, H1 and URL. 72 internal links run between these competing pages. Benchmark: Calvary has 1 such page, Desert Cove 0 | `report.md` §3, `benchmark.md` | M |
| 3 | F3, C3 | Found | The Business Profile says "Detox - Phoenix". The page it links to has H1 "Break Free from Addiction With Our Phoenix Rehab Center", no *detox* in title, H1 or URL, and 5 uses of *detox* in 2,828 words | `evidence.md`, `report.md` §5, `capture.json` h1 | M |
| 4 | F2 | Found | The menu item "Phoenix Inpatient" (`/phoenix-inpatient-rehab/`) redirects to `/residential-inpatient-rehab-arizona/`, titled "Residential Inpatient Rehab in **Scottsdale**, AZ" | `data.json` redirects, `report.md` §5 | M (redirect) · I (effect) |
| 5 | R4 | Found | Repeated paragraphs: `/phoenix-detox/` 3, `/locations-arizona-phoenix/` 4 (review quotes), homepage 8. None on either winner's pages | `report.md` §5, `benchmark.md` | M |
| 6 | R1, R2 | Risk | Hidden text (inline `display:none`) on **8 of 24** pages. Every block carries an `otto-*` class (`otto-nlp-module`, `otto-missing-keywords-module`, `otto-inlinks-module`) and holds a keyword list or link list. Competitor names appear in it: "desert mountain health" on `/medical-detox/` and "american addiction centers" on `/residential-inpatient-rehab-arizona/`. The raw HTML of `/medical-detox/` also lists "royal life centers", "haven detox" and "aliya health group" in the hidden block and as structured-data `Thing` entries. Neither winner has hidden text | `report.md` §5–6, `data.json` hidden_text_blocks, `html/medical-detox.html` (local, not committed), `benchmark.md` | M |
| 7 | R2 | Risk | SEO-automation code (`data-otto`, `data-otto-pixel`, `data-metasync-*`) on **24 of 24** pages. It is the source of the hidden blocks in #6. Neither winner has it | `report.md` §6, `benchmark.md` | M (presence) · I (which product) |
| 8 | R3 | Risk | 595 sitemap URLs, in template families: 21 "how long does X stay in your system", 16 "drug-rehab-arizona/[city]", 15 "insurance-coverage-rehab/[carrier]", 5 "what do drugs smell like/[drug]" | `report.md` §2 | M (families) · I (thin or not: not read page by page) |
| 9 | C1 | Chosen | No insurance named in the content of `/phoenix-detox/` (the menu's Phoenix detox page), `/medical-detox/`, `/scottsdale-arizona-drug-detox/`, `/medical-detox/cocaine/` or `/alcohol-rehab-arizona/`. AHCCCS appears there only in the menu. AHCCCS is in the content of the location page, the homepage, `/north-phoenix-detox/` and `/downtown-phoenix-detox/`. Benchmark: neither winner names insurance in content either, so this is **not a gap against the winners** | `report.md` §4, `benchmark.md` | M |
| 10 | C2 | Chosen | State license numbers (AZDHS BH8159, IFBH12074) appear on 1 of 24 pages, the location page. Not on either winner's page | `report.md` §4, `benchmark.md` | M |
| 11 | K1 | Called | On the Business Profile's landing page, the first phone screen has no call button in the content. The only call element is the fixed "Call Us Now, We Can Help 480-579-3319" bar, and the "Chat with us now?" bubble covers it so that only "C" shows. On desktop the bar is clear. The homepage's phone bar is covered the same way, but its first screen has a "Call Now" button | `screenshots/locations-arizona-phoenix-phone-first.png`, `screenshots/home-phone-first.png`, `screenshots/locations-arizona-phoenix-desktop-first.png`, `capture.json` (tel `first_screen`: false on the location page) | M (2 runs' captures, same day) |
| 12 | K1 (guard) | Called | `capture.json` reports `fixed_overlaps: []` for both pages, although the screenshots show the overlap. The chat widget is probably not detected as a fixed element. The screenshot is the evidence | `capture.json`, screenshots | M |
| 13 | K2 | Called | The insurance form on detox pages requires date of birth and member ID. The form loads by script, and `audit.py` found no form fields in the raw HTML | Manual full-page screenshots from the first run (2026-12-16, not in this folder) | M (one manual capture) |
| 14 | F4 | Found · AI | *What are the best alcohol detox centers in Phoenix?* Gemini named Purpose (via Google Maps). Claude and Google AI Mode did not. ChatGPT named no centers. Perplexity not run. One run per assistant | `evidence.md` §AI answers | M (1 run each) |
| 15 | F6 | Found · AI | The answers cite directories and authority lists: Psychology Today, an IHS resource list, the University of Arizona's resource page, FindTreatment.gov and USA.gov. Purpose has a Psychology Today listing (seen in this run's web searches, filed under Scottsdale). Whether it is listed on the others was not checked | `evidence.md`; web search results | M (citations) · not checked (most listings) |
| 16 | F5 | Found · AI | robots.txt allows every AI crawler checked. The site's bot protection served a "Please wait while your request is being verified…" page to the browser on `/phoenix-detox/` (3rd page captured). Whether real AI crawlers get through is unknown from outside | `report.md` §1, `capture.json`, `screenshots/phoenix-detox-bot-check-phone.png` | M · I (effect on AI crawlers) |
| 17 | K3 | Called | Mobile speed not measured: PageSpeed returned HTTP 429 without a free key | `report.md` §7 | not checked |

## Conversion review (stage 8, `cro` skill; call business)

The checks are K1–K3 and C1–C3. Forms were inspected, not submitted.

- **Homepage, first phone screen** (`home-phone-first.png`):
  - Promise: "A Proven Path To Addiction Recovery".
  - 24/7 admissions line.
  - A **Call Now** button and a Verify Insurance button above the fold.
  - Transportation offer.
  - Proof: only "Accredited", in the band at the bottom of the screen. No rating or review count, although the Business Profile shows 4.6★ from 114 reviews.
  - The fixed call bar is covered by the chat bubble (K1, partial).
- **Business Profile landing page, first phone screen** (`locations-arizona-phoenix-phone-first.png`):
  - Promise: "Break Free from Addiction With Our Phoenix Rehab Center". It says rehab, not the detox the Profile name promises (C3).
  - Proof: a JCAHO-accredited band.
  - **No call button**, and the call bar is covered (K1).
  - No insurance or payment line on the first screen, although AHCCCS and license facts are further down (C1, C2 placement).
  - Visitors from Maps arrive ready to call. This screen asks them to scroll or open chat *(I)*.
- **`/phoenix-detox/`:** not captured. The bot check never cleared. From the raw HTML: 6 tap-to-call links, no insurance in content (C1), H1 matches the search (C3 ok).
- **Quick wins:** move the chat bubble above or beside the call bar on phones; add a call button and an "AHCCCS and most insurance accepted" line to the first screen of the location page; show the Google rating near the call button.
- **Test idea:** location page hero H1 "Drug & Alcohol Detox and Rehab in Phoenix", with call button and insurance line, vs. the current hero. Measure calls from the Business Profile website clicks.

## Root causes (grouped)

- **A. Phoenix detox has no single page, and Maps lands on a rehab page:** 1, 2, 3, 4, 5
- **B. Hidden keyword stuffing (including competitor names) and templated volume from SEO automation:** 6, 7, 8
- **C. The call button on the Maps landing page is hidden on phones:** 11 (12 is a tool limit)
- **D. Payment and license facts missing where detox searchers land:** 9, 10
- **E. Missing from AI answers and the sources they cite:** 14, 15, 16
- **F. Form friction:** 13
- Not ranked: 17 (not measured)

## Changes since the first run (earlier on 2026-12-16)

- **Hidden text:** now found on 8 of 24 pages (first run: 4 of 25). This run's page set differs: 30 menu pages were found and audited first.
- **New finding:** "Phoenix Inpatient" redirects to a Scottsdale-titled page (#4).
- **Captures:** the homepage and the location page were captured by the automated browser this time (first run: manual screenshots after the first page). `/phoenix-detox/` was still blocked by the bot check.
- **Benchmark:** now measured on 2 of 4 winners. It shows no feature gap in Purpose's disfavour. The payment and license finding (D) therefore drops from #3 to #4, below the call-button finding (C), which is now confirmed on two captures.
- **Calvary:** served its pages to the script this run. The evidence file recorded a bot check earlier the same day.
