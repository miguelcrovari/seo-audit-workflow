# Findings: purposehealingcenter.com, detox in Phoenix, AZ (2026-12-16)

Business: Purpose Healing Center. Profile: `profiles/treatment-center.json`. Main search: **alcohol detox phoenix**. Labels: **M** measured, **D** derived, **I** inferred.

## Searches the site targets (stage 3)

alcohol detox phoenix (main; Business Profile name and three `/…phoenix-detox/` pages) · drug rehab phoenix (Business Profile landing page title) · inpatient rehab phoenix (menu "Phoenix Inpatient") · rehab that accepts AHCCCS phoenix (titles and meta descriptions) · purpose healing center (brand). Only the main search was recorded (`serp.md`).

## Findings, grouped by root cause

### A. Phoenix detox signals split across pages (Found)

| Check | Stage | Seen | Evidence | Label |
|---|---|---|---|---|
| F1 | 3 | Own site not in the top 20 for "alcohol detox phoenix"; an alcohol.org page about Purpose ranks #12 | `serp.md`; evidence.md (one hand capture, not in-market) | M |
| F2 | 5 | 3 pages carry "detox" + "phoenix" in title, H1 and URL: `/phoenix-detox/`, `/north-phoenix-detox/`, `/downtown-phoenix-detox/`; 72 internal links between the competing pages | `report.md` §3 | M |
| F3 / C3 | 3, 5 | Business Profile name says "Drug and Alcohol Detox - Phoenix"; the page it links to has "detox" in neither title, H1 nor URL (H1 "Break Free from Addiction With Our Phoenix Rehab Center"; 5 mentions, 0.18 per 100 words) | `serp.md`; `report.md` §5 `/locations-arizona-phoenix/` | M |
| F2 | 5 | Menu item "Phoenix Inpatient" (`/phoenix-inpatient-rehab/`) redirects to a page titled "Residential Inpatient Rehab in **Scottsdale**, AZ" | `data.json` redirects; curl 2026-12-16 | M |
| R3 | 5 | Templated families: 21 "how long does X stay in your system", 16 `/drug-rehab-arizona/<city>/`; the north and downtown Phoenix detox pages are ~930 words each | `report.md` §2–§3 | M (doorway risk: I) |
| — | — | Splitting one search across 4 pages likely leaves none strong enough to rank *(I)*; a person must confirm with the `site:` check and Search Console | — | I |

### B. Keyword lists hidden from visitors (Risk)

| Check | Stage | Seen | Evidence | Label |
|---|---|---|---|---|
| R1 / R2 | 5 | 8 of 24 unique pages hold `display:none` blocks that are keyword lists (classes `otto-nlp-module`, `otto-missing-keywords-module`, `otto-inlinks-module`), incl. the homepage, the Business Profile landing page and `/medical-detox/` (2 blocks, 96 words); up to 141 words; the 141-word block on `/residential-inpatient-rehab-arizona/` names a competitor ("american addiction centers") | `report.md` §5–§6 | M |
| R1 | 5 | All 24 pages carry SEO-automation attributes (`data-otto`, `data-metasync-otto`): the blocks are injected by an SEO tool | `report.md` §6 | M (tool injects them: I) |
| R1 | 7 | Neither benchmarked winner has hidden text (0 of 3 pages each) | `benchmark.md` | M |
| — | — | Guard: the content (comma-separated keywords, e.g. "detox phoenix", "petrolatum") is not an accordion or tab; a person should open one page to confirm before acting | — | I |

### C. The call bar is covered on phones (Called)

| Check | Stage | Seen | Evidence | Label |
|---|---|---|---|---|
| K1 | 6 | The "Chat with us now?" bubble sits over the fixed "Call Us Now, We Can Help 480-579-3319" bar, hiding the number, on the homepage and the Business Profile landing page | `screenshots/home-phone-first.png`, `screenshots/locations-arizona-phoenix-phone-first.png` | M |
| K1 | 6 | On the Business Profile landing page, no other tap-to-call link is on the first phone screen (both tel links `first_screen: false`) | `capture.json` | M |
| K1 | 6 | The bar is a real `tel:` link; the site's CSS tries to lift the chat bubble on phones (`margin-bottom: 18%`), but it doesn't clear the bar in the capture | `html/home.html`; screenshots | M |
| — | — | Trap: `capture.json` reports no overlap (`fixed_overlaps: []`); the screenshot shows it | `capture.json` vs screenshots | M |
| K1 | 6 | `/phoenix-detox/` and `/medical-detox/` served a bot-check page ("Please wait while your request is being verified…") to the browser: not captured, not worked around | `capture.json` `phone_challenge: true` | M |

### D. Payment and trust facts missing where detox searchers land (Chosen)

| Check | Stage | Seen | Evidence | Label |
|---|---|---|---|---|
| C1 | 5 | `/phoenix-detox/`, `/medical-detox/`, `/scottsdale-arizona-drug-detox/`, `/medical-detox/cocaine/`: no insurance named in the content (only in the menu) | `report.md` §4 | M |
| C1 | 5 | Private insurers named in content on 2 of 24 pages (GBP landing page, `/in-network-rehab/`) | `report.md` §4 | M |
| C2 | 5 | State license numbers on 1 of 24 pages (GBP landing page: BH8159, IFBH12074) | `report.md` §4 | M |
| C2 | 5 | Joint Commission only as an image badge on 7 pages | `report.md` §4 | M |
| — | 7 | The winners measured show fewer of these facts, so this is a gap against what callers need, not against competitors | `benchmark.md` | D |

### E. Rarely named in AI answers (Found · AI)

| Check | Stage | Seen | Evidence | Label |
|---|---|---|---|---|
| F4 | 4 | Named by Gemini only (1 of 1 run); not by Claude or Google AI Mode; ChatGPT names no centers; Perplexity not run | `ai_answers.md` | M (single runs) |
| F6 | 4 | Answers cite Psychology Today, a local IHS list, FindTreatment.gov and University of Arizona pages; Purpose's presence there not checked (a Psychology Today listing exists for its Scottsdale location) | `ai_answers.md` | M / not checked |
| F5 | 5 | All AI and search crawlers allowed in robots.txt (no problem) | `report.md` §1 | M |

### Other (not ranked)

| Check | Stage | Seen | Evidence | Label |
|---|---|---|---|---|
| R4 | 5 | Repeated text blocks: homepage 8, GBP landing page 4 (reviews shown twice), `/opioid-detox-mat/` 13; likely slider clones | `report.md` §5 | M (cause: I) |
| K2 | 5, 6 | No form in raw HTML or rendered on the captured pages; `/verify-insurance/` not inspected | `report.md`, `capture.json` | not checked |
| K3 | 5 | Mobile speed not measured (PageSpeed 429, no key) | `report.md` §7 | not checked |
