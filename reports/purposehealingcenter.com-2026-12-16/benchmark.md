# Benchmark: who wins "alcohol detox phoenix"

Competitors from `serp.md` (hand-recorded 2026-12-16). Each audited with `audit.py --max-pages 3 --no-pagespeed` on 2026-12-16; reports in `benchmark/<domain>-2026-12-16/`. Features only (yes/no, counts); no competitor text copied.

| | Purpose (`/locations-arizona-phoenix/`, `/phoenix-detox/`) | Calvary Healing Center (`/programs-and-services/`, main campus page, home) | Desert Cove Recovery (`/arizona-alcohol-detox/`, `/detox/`, home) |
|---|---|---|---|
| Where it wins | Map pack #1 | Map pack #2 (344 reviews), organic #11 | Organic page 1 |
| Insurance named in page content | Yes (GBP page: AHCCCS + 4 private); `/phoenix-detox/`: none | No (0 of 3 pages) | No (0 of 3 pages) |
| State license numbers in text | Yes (GBP page only: BH8159, IFBH12074) | No | No |
| Accreditation in text | Yes, most pages | No (0 of 3) | Home only (Joint Commission, LegitScript) |
| H1 has "detox" + "phoenix" | `/phoenix-detox/` yes; GBP page no ("…Phoenix Rehab Center") | No | No ("Arizona Alcohol Detox") |
| City in title | Yes | Home: "Phoenix, AZ" | No |
| Structured data | MedicalBusiness, Service, Offer, Organization… | Organization, ItemList, VideoObject (home); none (main campus) | MedicalClinic, FAQPage, Article, Organization… |
| Text hidden from visitors | **8 of 24 pages** (keyword lists) | 0 of 3 | 0 of 3 |
| Repeated text on a page | GBP page 4 blocks; home 8; `/opioid-detox-mat/` 13 | 0 | 0 |
| Tap-to-call links | 4–7 per page | 4–7 per page | 4–5 per page |

Not benchmarked:
- **Desert Mountain Health**: no official site found by web search; `desertmountainhealth.com` redirects to a domain-sale page.
- **The Phoenix Center**: no Arizona site found by web search.
- The evidence file says Calvary's site served a bot check to scripts earlier on 2026-12-16; in this run `audit.py` got its pages with no challenge.

## Gaps (winners have it, Purpose doesn't)

- **None on page facts.** The winners measured name fewer payment, license and accreditation facts than Purpose. *(D)*
- **Prominence:** Calvary has 3× the reviews (344 vs 114) *(D)*. Reviews count toward local prominence (S2).
- **Clean pages:** neither winner has hidden keyword text; Purpose has it on 8 pages *(M)*.
- Desert Cove wins page 1 with a page whose H1 has no city, so the H1 city match alone doesn't decide this search *(I)*.
