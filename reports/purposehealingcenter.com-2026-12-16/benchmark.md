# Benchmark: the pages winning "alcohol detox phoenix"

Every competitor page below was audited by `audit.py --max-pages 3 --no-pagespeed` on 2026-12-16. Reports are in `benchmark/<domain>-2026-12-16/report.md`. Features are compared as yes/no and counts; no competitor text is copied. Winners come from `serp.md`.

| | **Purpose** `/phoenix-detox/` | **Purpose** `/locations-arizona-phoenix/` (Business Profile link) | Calvary `/programs-and-services/detox-program/` | Desert Cove `/arizona-alcohol-detox/` |
|---|---|---|---|---|
| Wins as | — | Map pack #1 | Map pack #2, organic #11 (homepage) | Organic page 1 |
| H1 names detox | Yes | **No** ("Rehab Center") | Yes | Yes |
| H1 names Phoenix | Yes | Yes | No (title does) | No (Arizona) |
| Pages on the site with detox + Phoenix in title, H1 or URL | **3** | — | 1 | 0 |
| Insurance named in page content | **No** | Yes (AHCCCS + 4 private) | No | No |
| State license numbers in text | No | Yes (2) | No | No |
| Accreditation in text | Yes | Yes | No | No (homepage yes) |
| Text hidden from visitors | 0 blocks | **1 keyword list** | 0 | 0 |
| Pages with hidden text (of pages audited) | **9 of 25** | | 0 of 3 | 0 of 3 |
| Repeated paragraphs on the page | **3** | **4** | 0 | 0 |
| Tap-to-call links | 6 | 4 | 7 | 4 |
| Form in the HTML | No | No | Yes (3 forms, 0 required fields) | Yes (4 fields, 4 required) |
| Structured data | MedicalBusiness and others | MedicalBusiness, Service, Offer and others | **None** | MedicalClinic, Article and others |
| Words of main content | 2,899 | 2,828 | 762 | 1,436 |

## Gaps that count (the winners have it, Purpose doesn't)

- **No hidden text.** Both winners have 0 hidden blocks; Purpose has 9 pages with them (R1).
- **One detox page.** Each winner has a single detox page; Purpose has 3 pages competing for detox + Phoenix (F2).
- **A detox H1 on the page searchers land on from the map.** Both winners' detox pages lead with detox; the page Purpose's Business Profile links to leads with "Rehab" (F3, C3).

## Not gaps

Insurance, license numbers and structured data: **Purpose has more than the winners** on its location page. Its detox page lacks insurance (C1), but that's a check failure, not a benchmark gap.

## Not benchmarked

- **Desert Mountain Health**: no website found. The likely domain is parked (desertmountainhealth.com redirects to a domain seller).
- **The Phoenix Center**: no Arizona detox site found by web search; thephoenixcenter.com is parked.
- **Calvary**: served a bot-check page to scripts on 2026-12-16 (`evidence.md`), but it answered normally to this run's audit. Its first organic result was the homepage, not the detox page audited here.
