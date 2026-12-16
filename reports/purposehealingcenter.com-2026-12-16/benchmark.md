# Benchmark: Purpose vs. the pages winning *alcohol detox phoenix*, 2026-12-16

Stage 7 of `audit-site`. Each winner was audited the same way as Purpose (`audit.py --max-pages 3 --no-pagespeed`, query *alcohol detox phoenix*). Their reports are in `benchmark/<domain>-2026-12-16/`. This table compares features only: yes/no and counts. No competitor text is copied. Labels: **M** measured · **D** derived · **I** inferred.

## Who was benchmarked

| Competitor | Where it wins (from `research/purpose-healing-center/evidence.md`) | Page audited | Status |
|---|---|---|---|
| Calvary Healing Center | Map pack #2 (344 reviews); organic #11 with its **homepage** | `calvarycenter.com/programs-and-services/detox-program/`, its own detox page, found from its homepage menu | Audited. The pages were served to the script this run; the evidence file records a bot-check page earlier the same day |
| Desert Cove Recovery | Organic page 1, "with a dedicated detox page" | `desertcoverecovery.com/arizona-alcohol-detox/`, found by web search | Audited. **The ranking URL was not recorded**, so this may not be the page that ranks. The page itself says Desert Cove **refers** people to outside detox facilities *(M)* |
| Desert Mountain Health | Organic page 1 | Not audited | Its own website could not be found. `desertmountainhealth.com` is a parked domain, and directory listings give conflicting addresses and phone numbers |
| The Phoenix Center | Organic page 1 | Not audited | Could not be identified. A web search found only a "Phoenix Center Detoxification Unit" that appears to be outside Arizona |

## Feature comparison

| Measured | Purpose `/phoenix-detox/` (main service page) | Purpose `/locations-arizona-phoenix/` (Business Profile landing page) | Calvary detox page | Desert Cove alcohol detox page |
|---|---|---|---|---|
| Site pages with the service **and** the city in title, H1 or URL | **3** | (same site) | 1 | 0 |
| H1 names the service (detox) | yes | **no** ("Rehab") | yes | yes |
| H1 names the city | yes | yes | no | no ("Arizona") |
| Public insurance in the page's own content | none | AHCCCS, Medicaid | none | none |
| Private insurance in the page's own content | none | 4 carriers | none | none |
| Accreditation in text | Joint Commission | JCAHO, Joint Commission | none | none (image alt only) |
| State license numbers | none | BH8159, IFBH12074 | none | none |
| Structured data | MedicalBusiness, Service, OfferCatalog and more | MedicalBusiness, Service, PaymentMethod and more | **none** | MedicalClinic, Article, with geo and opening hours |
| Text hidden from visitors | 0 on this page (8 pages site-wide) | 1 block (a keyword list) | 0 of 3 pages | 0 of 3 pages |
| Repeated paragraphs on the page | 3 | 4 | 0 | 0 |
| SEO-automation code (`data-otto` etc.) | yes (on all 24 Purpose pages audited) | yes | no | no |
| Tap-to-call links | 6 | 4 | 7 | 4 |
| Main-content words | 2,899 | 2,828 | 762 | 1,436 |

All values are **M**, from each site's `report.md` §3–6 and `data.json`.

## What the benchmark shows

- **No feature gap in Purpose's disfavour.** The rule is that a gap counts only if the winners have something and Purpose doesn't. Nothing in the table meets that rule. Purpose has at least as much insurance, accreditation, license, structured-data and call-link content as both winners *(D)*. The Phoenix location page is the only page among these that states license numbers and insurance in its own text *(M)*.
- **Where Purpose differs, it has more, not less.** It has more pages competing for the search (3 vs. 1 and 0), hidden keyword blocks, repeated paragraphs and SEO-automation code. Neither winner has any of these *(M)*. Whether that is why Purpose's pages miss the top 20 cannot be shown from outside *(I)*. It is consistent with Google's guidance on doorway pages and hidden text (S1), and Search Console would show it.
- **The winners don't win on length.** Calvary's detox page has a quarter of the words on Purpose's page *(D: 762 vs 2,899)*.
- **Calvary ranks organically with its homepage and has 3× Purpose's reviews** (344 vs. 114, map pack, *M* from `evidence.md`). Purpose still holds map pack #1 *(M)*.

## Limits

- Two of the four winners were audited. One URL (Desert Cove) is not confirmed as the ranking page.
- One search was benchmarked: *alcohol detox phoenix*.
- Mobile speed was not measured for any site.
