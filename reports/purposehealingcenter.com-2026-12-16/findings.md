# Findings: purposehealingcenter.com, alcohol detox in Phoenix

Run 2026-12-16 · main search **alcohol detox phoenix** · profile `profiles/treatment-center.json` · Draft: **not checked by a person yet.**

## Searches the site targets

From its titles, H1s, menu and Business Profile name (`serp.md`). In order of how directly they target detox in Phoenix:

1. **alcohol detox phoenix** (main): Business Profile name; `/phoenix-detox/`
2. phoenix detox: `/phoenix-detox/`, `/north-phoenix-detox/`, `/downtown-phoenix-detox/`
3. drug and alcohol rehab phoenix az: `/locations-arizona-phoenix/` (the Business Profile's landing page)
4. inpatient rehab phoenix: menu item "Phoenix Inpatient"
5. intensive outpatient program phoenix az: `/intensive-outpatient-program-phoenix-az/`
6. rehab that accepts AHCCCS phoenix: "AHCCCS Accepted" in several titles
7. purpose healing center (brand)

Only search 1 has a recorded position.

## Findings, grouped by root cause

Labels: **M** measured · **D** derived · **I** inferred.

### A. No single Phoenix detox page Google can pick

| Check | Stage | Seen | Evidence | Label |
|---|---|---|---|---|
| F1 | Found | The site isn't in the organic top 20 for "alcohol detox phoenix". A directory page about it (alcohol.org) ranks #12 | `serp.md` (one hand capture) | M |
| F2 | Found | 3 pages carry detox + Phoenix in title, H1 or URL: `/phoenix-detox/`, `/north-phoenix-detox/`, `/downtown-phoenix-detox/`. They share 72 internal links with the other detox pages | `report.md` §3 | M |
| F3 | Found | The Business Profile is named "…Drug and Alcohol Detox - Phoenix" but links to `/locations-arizona-phoenix/`. That page's H1 is "Break Free from Addiction With Our Phoenix Rehab Center", and "detox" appears in neither its title nor its H1 (5 uses in 2,828 words) | `serp.md`; `report.md` §5; `capture.json` h1 | M |
| C3 | Chosen | The landing page's H1 names rehab, not detox. `/medical-detox/`'s H1 names Arizona, not Phoenix | `report.md` §5 | M |
| F2 | Found | The menu item "Phoenix Inpatient" (`/phoenix-inpatient-rehab/`) redirects 301 to `/residential-inpatient-rehab-arizona/`, whose title says **Scottsdale** | `curl -I` 2026-12-16; `report.md` §6 (duplicate title) | M |
| — | Found | Both benchmark winners have one detox page each | `benchmark.md` | M |

Taken together, Google has 3 to 5 Purpose pages to choose from for detox in Phoenix, and none ranks (I). The `site:` check that would show which page Google picks wasn't recorded.

### B. The chat bubble covers the phone call bar

| Check | Stage | Seen | Evidence | Label |
|---|---|---|---|---|
| K1 | Called | On a 390×844 phone, the fixed "Call Us Now, We Can Help 480-579-3319" bar (a `tel:` link) is covered by the "Chat with us now?" bubble on all 4 pages captured. Only the bar's left edge shows | `screenshots/*-phone-first.png`; bar markup in `html/locations-arizona-phoenix.html` | M |
| K1 | Called | On the Business Profile landing page, `/phoenix-detox/` and `/medical-detox/`, the bar is the **only** call button on the first phone screen; every other `tel:` link is lower down. The homepage also has a "Call Now" button | `capture.json` (`tel[].first_screen`) | M |
| K1 | Called | The site's CSS tries to lift the chat bubble (`.zsiq_floatmain { margin-bottom: 18% }` under 768 px), but in the render it still overlaps the bar | `html/locations-arizona-phoenix.html` | M |
| — | — | `capture.json` reports `fixed_overlaps: []`: the overlap check missed this. The screenshots show it (a known trap) | `capture.json` vs screenshots | M |

### C. Hidden keyword lists added by an SEO automation script

| Check | Stage | Seen | Evidence | Label |
|---|---|---|---|---|
| R1, R2 | Risk | 9 of 25 pages hold `<p style="display:none" data-otto-pixel="dynamic-seo">` blocks that are keyword lists (e.g. homepage: "purpose healing center, arizona, scottsdale, … petrolatum, center, healing"; `/medical-detox/`: 96 words). They're plain paragraphs, not tabs or accordions | `report.md` §5, §6; `html/*.html` | M |
| R1 | Risk | Hidden "Related Pages" link blocks (`otto-inlinks-module`) on `/scottsdale-arizona-drug-detox/` and `/medical-detox/fentanyl/` | `report.md` §5 | M |
| R1 | Risk | All 25 pages carry the automation script's attributes (`data-otto`, `data-otto-pixel`) | `report.md` §6 | M |
| — | Risk | Both benchmark winners have 0 hidden blocks | `benchmark.md` | M |

Hidden keyword lists are what Google's spam policy calls hidden text and keyword stuffing (S1). That this costs rankings now is inferred (I); a manual action would show only in Search Console. Guard: a person should open the pages and confirm the blocks never show.

### D. Payment and license facts sit on one page, not the detox pages

| Check | Stage | Seen | Evidence | Label |
|---|---|---|---|---|
| C1 | Chosen | `/phoenix-detox/` names **no insurance** in its own content; AHCCCS and the private plans appear only in its menu. `/medical-detox/` and `/scottsdale-arizona-drug-detox/` are the same | `report.md` §4 | M |
| C2 | Chosen | State license numbers (BH8159, IFBH12074) appear only on `/locations-arizona-phoenix/`, 1 of 25 pages | `report.md` §4 | M |
| C1 | Chosen | None of the 4 first phone screens captured mentions insurance or AHCCCS. The homepage has a "Verify Insurance" button | `capture.json` `first_screen_text` | M |
| — | — | The benchmark winners don't show insurance or license numbers either. This is Purpose's edge to use, not a gap against the winners | `benchmark.md` | M |

### E. Missing from AI answers, and from the sources they cite

| Check | Stage | Seen | Evidence | Label |
|---|---|---|---|---|
| F4 | Found · AI | Named by Gemini (1 of 1, via Maps). Not named by Claude (0 of 1) or Google AI Mode (0 of 1). ChatGPT named no one. Perplexity not run | `ai_answers.md` | M (single runs) |
| F6 | Found · AI | Claude drew on Psychology Today and a local IHS list; AI Mode on FindTreatment.gov and a University of Arizona / Banner page. Purpose's Psychology Today listing is filed under Scottsdale, as "Rehab"; the other sources weren't checked | `ai_answers.md` | M / not checked |
| F5 | Found · AI | robots.txt allows every AI search crawler checked. Firewall behaviour isn't testable from outside | `report.md` §1 | M |

Gemini names Purpose from Maps, where it ranks #1. The answers that search the web don't, and the site itself doesn't rank organically. Root cause A probably feeds this, but that link is inferred (I).

### Smaller findings (not in the top five)

| Check | Seen | Evidence | Label |
|---|---|---|---|
| R4 | Repeated paragraphs: homepage 8, `/opioid-detox-mat/` 13, `/locations-arizona-phoenix/` 4 (4 reviews shown twice, possibly a review slider's clones; check by hand) | `report.md` §5 | M |
| R3 | Templated families: 16 city pages (`/drug-rehab-arizona/*`), 21 "how long does X stay in your system" pages | `report.md` §2 | M; risk I |
| K2 | No form in the HTML or the rendered page on the 4 pages captured; contact is by phone or chat. Nothing to fix | `capture.json` forms | M |
| K3 | Mobile speed not measured: PageSpeed Insights returned HTTP 429 (no `PSI_API_KEY`) | `report.md` §7 | — |

## Conversion review (`cro` skill: call business, phone first screen)

| Page | Promise | Proof on the first screen | Call button on the first screen | Payment |
|---|---|---|---|---|
| Homepage | "A Proven Path To Addiction Recovery"; "Admissions 24/7" | "Accredited" in H1 band | **Yes**: "Call Now" (201×41 px), plus the covered bar | "Verify Insurance" button |
| `/locations-arizona-phoenix/` (Business Profile) | "Break Free from Addiction…Rehab Center": rehab, not the detox the profile promised | "JCAHO-accredited" band | **Covered bar only** | None on the first screen |
| `/phoenix-detox/` | "Our Phoenix Detox Center Services", then "A Detox Near Me in Phoenix" (written for a keyword, not a person) | None | **Covered bar only** | None on the first screen |
| `/medical-detox/` | "JCAHO-Accredited Medical Detox in Arizona" | JCAHO in H1 | **Covered bar only** | None on the first screen |

Google reviews appear on the location page (`evidence.md`) but not on any first phone screen captured (`capture.json` `first_screen_text`) (M). The 4.6★ rating from the map pack isn't shown near any call button (M).
