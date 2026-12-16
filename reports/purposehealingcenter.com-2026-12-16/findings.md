# Findings: Purpose Healing Center, 2026-12-16

Stage 9 of `audit-site`. One line per problem; check IDs from `checklists/checks.md`. Evidence files are in this folder unless noted. Labels: **M** measured · **D** derived · **I** inferred.

## What the site targets (stage 2)

From its own titles, H1s, URLs and Business Profile name *(M, `report.md` §3, `evidence.md`)*: **detox in Phoenix** (`/phoenix-detox/`, `/north-phoenix-detox/`, `/downtown-phoenix-detox/`; the profile is named "Purpose Healing Center Drug and Alcohol Detox - Phoenix") and **rehab in Phoenix / Arizona** (`/locations-arizona-phoenix/`, `/alcohol-rehab-arizona/`, homepage H1). Main search for this run: *alcohol detox phoenix*.

## Findings

| # | Check | Stage | What was seen | Evidence | Label |
|---|---|---|---|---|---|
| 1 | F1 | Found | Own site not in Google's top 20 for *alcohol detox phoenix*; a directory page about Purpose (alcohol.org) ranks #12 | `research/purpose-healing-center/evidence.md` §Google | M |
| 2 | F2 | Found | 3 pages with *detox* and *Phoenix* in title, H1 or URL compete for the same search (plus `/medical-detox/` and `/detox-arizona/` for detox in Arizona) | `report.md` §3 | M |
| 3 | F3, C3 | Found | Business Profile says "Detox - Phoenix"; the page it links to has H1 "Break Free from Addiction With Our Phoenix Rehab Center" | `evidence.md`, `capture.json` (H1) | M |
| 4 | R4 | Found | `/phoenix-detox/` repeats paragraphs word for word (3 repeated blocks); `/locations-arizona-phoenix/` has 4 | `report.md` §5 | M |
| 5 | R1, R2 | Risk | Hidden text (`display:none`) on 4 of 25 pages; on `/medical-detox/` a 96-word keyword list that includes competitor names ("royal life centers", "haven detox", "aliya health group", "desert mountain health") | `report.md` §5–6, `data.json` hidden_text_blocks | M |
| 6 | R2 | Risk | Code from an SEO automation tool (`data-otto`, `data-metasync` attributes) on 24 of 25 pages; it injects the hidden blocks | `report.md` §6 | M (presence) · I (which tool) |
| 7 | R3 | Risk | 595 sitemap URLs; template families: 21 "how long does X stay in your system", 16 "drug-rehab-arizona/[city]", 15 "insurance-coverage-rehab/[carrier]" | `report.md` §2 | M |
| 8 | C1 | Chosen | No insurance named in the content of `/phoenix-detox/`, `/medical-detox/` or `/alcohol-rehab-arizona/` (AHCCCS only in the menu); AHCCCS is in the content of the location page and homepage | `report.md` §4 | M |
| 9 | C2 | Chosen | State license numbers (AZDHS IFBH12074, BH8159) only on the location page of the 25 audited | `report.md` §4 | M |
| 10 | K1 | Called | Location page (the Business Profile's landing page), first phone screen: no call button in the content; a fixed "Call Us Now, We Can Help 480-579-3319" bar at the bottom is covered by the "Chat with us now?" bubble | `screenshots/locations-arizona-phoenix-phone-first.png`; fixed bar detected by `capture.mjs` v2 (that run's file was overwritten by a later blocked run) | M (screenshot) |
| 11 | K2 | Called | Insurance form on detox pages requires date of birth and member ID | Manual full-page screenshots (2026-12-16); not seen by `audit.py` (form loads by script) | M (manual) |
| 12 | F4 | Found · AI | *What are the best alcohol detox centers in Phoenix?* Named by Gemini (via Google Maps); not named by Claude or Google AI Mode; ChatGPT named no centers. One run each | `evidence.md` §AI answers | M (1 run each) |
| 13 | F6 | Found · AI | The answers cite directories and authority lists: Psychology Today, an IHS resource list, the City of Phoenix, University of Arizona's resource page, FindTreatment.gov. Purpose's presence on them not checked | `evidence.md` | M (citations) · not checked (listings) |
| 14 | F5 | Found · AI | robots.txt allows every AI crawler checked. The site's bot protection challenged our tools (sitemap once; browser after the first page). Whether real AI crawlers get through is unknown | `report.md` §1, `capture.json` | M · I (effect) |
| 15 | K3 | Called | Mobile speed not measured (PageSpeed quota without a free key) | `report.md` §7 | not checked |

## Root causes (grouped)

- **A. One search, many pages, wrong landing page:** 1, 2, 3, 4
- **B. Hidden keyword stuffing and templated volume from automation:** 5, 6, 7
- **C. Payment and license facts missing where detox searchers land:** 8, 9
- **D. The call button on the Maps landing page is hidden on phones:** 10
- **E. Missing from AI answers and the sources they cite:** 12, 13, 14
- **F. Form friction:** 11
- Not ranked: 15 (not measured)
