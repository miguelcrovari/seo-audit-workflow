# SEO audit evidence: https://desertcoverecovery.com/

Run 2026-12-16T18:25:07 · query **alcohol detox phoenix** · service **detox** · city **phoenix** · 3 pages fetched · user agent `seo-audit-workflow/0.1 (+https://github.com/miguelcrovari/seo-audit-workflow)`

Everything below was **measured by the script** from the site's public HTML. It is evidence, not a diagnosis: the `audit-site` skill turns it into findings, and a person checks them.

## 1. Can crawlers get in?

- Homepage fetch: status 200, bot challenge page: **no**.
- robots.txt: status 200. Sitemaps declared: 1.

| Agent | What it is | Named in robots.txt | Allowed (homepage) | Audited URLs blocked |
|---|---|---|---|---|
| GPTBot | OpenAI training crawler | no | yes | 0 |
| OAI-SearchBot | ChatGPT search index | no | yes | 0 |
| ChatGPT-User | ChatGPT fetching a page for a user | no | yes | 0 |
| ClaudeBot | Anthropic crawler | no | yes | 0 |
| Claude-SearchBot | Claude search index | no | yes | 0 |
| Claude-User | Claude fetching a page for a user | no | yes | 0 |
| PerplexityBot | Perplexity index | no | yes | 0 |
| Perplexity-User | Perplexity fetching a page for a user | no | yes | 0 |
| Google-Extended | Gemini / Google AI training control (not Search) | no | yes | 0 |
| Googlebot | Google Search (also feeds AI Overviews / AI Mode) | no | yes | 0 |
| Bingbot | Bing (also feeds Copilot) | no | yes | 0 |
| Applebot-Extended | Apple AI training control | no | yes | 0 |
| CCBot | Common Crawl (used to train many models) | no | yes | 0 |

> robots.txt is only the stated rule. A firewall or bot-protection service (e.g. Cloudflare) can still block real AI crawlers. That is **not testable from outside**; check the firewall/bot logs with access.

## 2. Site size, main service pages and templated pages

- Main service pages in the site's own menus: **22** (audited first, after the homepage)
  - Detox Referrals: https://desertcoverecovery.com/detox/
  - Detox / Stabilization: https://desertcoverecovery.com/teen/programs/detox-stabilization/
  - Programs ▼: https://desertcoverecovery.com/programs/
  - Extended Care: https://desertcoverecovery.com/programs/extended-care/
  - Treatment Schedule: https://desertcoverecovery.com/programs/treatment-schedule/
  - Treatments ▼: https://desertcoverecovery.com/addiction-treatment/
  - Drug ▼: https://desertcoverecovery.com/arizona-drug-treatment/
  - Scottsdale Drug Rehab: https://desertcoverecovery.com/drug-rehab/
  - Scottsdale Inpatient Drug Rehab Center: https://desertcoverecovery.com/inpatient-drug-rehab/
  - Alcohol ▼: https://desertcoverecovery.com/arizona-alcohol-treatment/
  - Scottsdale Alcohol Rehab: https://desertcoverecovery.com/alcohol-rehab/
  - Dual Diagnosis: https://desertcoverecovery.com/dual-diagnosis/
  - Intensive Outpatient (IOP): https://desertcoverecovery.com/arizona-iop-recovery-center/
  - Scottsdale Heroin Rehab Center: https://desertcoverecovery.com/heroin-rehab/
  - Addiction Treatment Options at Our Scottsdale Center: https://desertcoverecovery.com/treatment-center/
  - Facility ▼: https://desertcoverecovery.com/rehab-facility/
  - Tour: https://desertcoverecovery.com/rehab-facility/tour/
  - Programs ▼: https://desertcoverecovery.com/teen/programs/
  - Outpatient – IOP/PHP: https://desertcoverecovery.com/teen/programs/outpatient-iop-php/
  - Residential Treatment: https://desertcoverecovery.com/teen/programs/residential-treatment/
- Sitemap URLs found: **880** (from 7 sitemap files).
- URL families that share one pattern with one varying word (often location or doorway pages):
  - `*/rehab`: 10 URLs, e.g. https://desertcoverecovery.com/alcohol-rehab/, https://desertcoverecovery.com/chandler-rehab/, https://desertcoverecovery.com/drug-rehab/, https://desertcoverecovery.com/gilbert-rehab/
  - `*/addiction/treatment`: 8 URLs, e.g. https://desertcoverecovery.com/adolescent-addiction-treatment/, https://desertcoverecovery.com/chandler-addiction-treatment/, https://desertcoverecovery.com/gilbert-addiction-treatment/, https://desertcoverecovery.com/glendale-addiction-treatment/
  - `*/detox`: 8 URLs, e.g. https://desertcoverecovery.com/arizona-detox/, https://desertcoverecovery.com/chandler-detox/, https://desertcoverecovery.com/gilbert-detox/, https://desertcoverecovery.com/glendale-detox/
  - `*/inpatient`: 7 URLs, e.g. https://desertcoverecovery.com/chandler-inpatient/, https://desertcoverecovery.com/gilbert-inpatient/, https://desertcoverecovery.com/glendale-inpatient/, https://desertcoverecovery.com/mesa-inpatient/

## 3. Which pages compete for "alcohol detox phoenix"

| URL | Service term in | City term in | Main words | H1 |
|---|---|---|---|---|
| https://desertcoverecovery.com/arizona-alcohol-detox/ | title, h1, url | - | 1436 | Arizona Alcohol Detox |
| https://desertcoverecovery.com/detox/ | title, h1, url | - | 549 | Drug and Alcohol Detox Referrals |

- Pages with **both** the service and the city in title, H1 or URL: **0**. More than one is a cannibalisation risk (Google has to pick which page answers the search). Confirm with a `site:` search and Search Console's Pages report for the query.
- Internal links between these competing pages: 1.

## 4. The facts a caller needs, page by page

| Page | public_insurance | private_insurance | accreditation | state_license | levels_of_care | admissions | License no. |
|---|---|---|---|---|---|---|---|
| https://desertcoverecovery.com/arizona-alcohol-detox/ | **none** | **none** | **none** | **none** | detox, detoxification, inpatient, outpatient, residential | 24/7 | - |
| https://desertcoverecovery.com/ | **none** | **none** | Joint Commission, LegitScript | **none** | detox, detoxification, inpatient, outpatient, residential | 24/7 | - |
| https://desertcoverecovery.com/detox/ | **none** | **none** | **none** | **none** | detox, detoxification | **none** | - |

Only in the menu, header or footer (repeated site-wide, not this page's content):
- https://desertcoverecovery.com/arizona-alcohol-detox/: levels_of_care: IOP, PHP, intensive outpatient
- https://desertcoverecovery.com/: levels_of_care: IOP, PHP, intensive outpatient
- https://desertcoverecovery.com/detox/: levels_of_care: IOP, PHP, inpatient, intensive outpatient, outpatient, residential

Only in image alt text (an image badge, not readable text):
- https://desertcoverecovery.com/arizona-alcohol-detox/: accreditation: JCAHO, LegitScript
- https://desertcoverecovery.com/: accreditation: JCAHO
- https://desertcoverecovery.com/detox/: accreditation: JCAHO, LegitScript

> The table is the page's own content (menus, header, footer and forms removed). A badge that is only an image with no alt text is invisible to this check. Removing the menu relies on standard HTML tags; on an unusual theme, compare one page by hand.

## 5. Page by page

### https://desertcoverecovery.com/arizona-alcohol-detox/

- Title (57 chars): Arizona Alcohol Detox - Addiction Detox Treatment & Rehab
- H1: Arizona Alcohol Detox
- Meta description: Looking for Arizona Alcohol detox information? Here's our guide on alcohol detox in Arizona. Contact us for more information.
- Canonical: https://desertcoverecovery.com/arizona-alcohol-detox/ · noindex: no
- Main-content words: 1436
- "detox": title yes, H1 yes, URL yes, 12× (0.84 per 100 words)
- "phoenix": title no, H1 no, URL no, 0× (0.0 per 100 words)
- Service + city phrases: 0 · "near me": 0
- Tap-to-call links: 4 (8442352768) · phone numbers in text: 8442352768
- Form 1: 4 fields, 4 required
- Structured data types: Article, BreadcrumbList, ContactPoint, GeoCoordinates, ImageObject, ListItem, MedicalClinic, OpeningHoursSpecification, Organization, Person, PostalAddress, WebPage, WebSite
- Images: 7, missing alt: 1

### https://desertcoverecovery.com/

- Title (59 chars): Drug and Alcohol Rehab Center Arizona- Desert Cove Recovery
- H1: Desert Cove Recovery - Rehabilitation Arizona
- Meta description: Desert Cove Recovery Scottsdale is the best alcohol & drug Rehab Center designed to help every patient break free from addiction in Arizona.
- Canonical: https://desertcoverecovery.com/ · noindex: no
- Main-content words: 2007
- "detox": title no, H1 no, URL no, 5× (0.25 per 100 words)
- "phoenix": title no, H1 no, URL no, 0× (0.0 per 100 words)
- Service + city phrases: 0 · "near me": 0
- Tap-to-call links: 5 (8442352768) · phone numbers in text: 8442352768
- Form 1: 4 fields, 4 required
- Structured data types: Answer, Article, BreadcrumbList, ContactPoint, FAQPage, GeoCoordinates, ImageObject, ListItem, MedicalClinic, OpeningHoursSpecification, Organization, Person, PostalAddress, Question, SearchAction, WebPage, WebSite
- Images: 22, missing alt: 15

### https://desertcoverecovery.com/detox/

- Title (60 chars): Drug & Alcohol Detox Referral Service | Desert Cove Recovery
- H1: Drug and Alcohol Detox Referrals
- Meta description: At Desert Cove Recovery, we offer a referral professional detox service to the individual, if it suggested by our admission specialist. Get your recovery!
- Canonical: https://desertcoverecovery.com/detox/ · noindex: no
- Main-content words: 549
- "detox": title yes, H1 yes, URL yes, 9× (1.64 per 100 words)
- "phoenix": title no, H1 no, URL no, 0× (0.0 per 100 words)
- Service + city phrases: 0 · "near me": 0
- Tap-to-call links: 4 (8442352768) · phone numbers in text: 8442352768
- Form 1: 4 fields, 4 required
- Structured data types: Answer, Article, BreadcrumbList, ContactPoint, FAQPage, GeoCoordinates, ImageObject, ListItem, MedicalClinic, OpeningHoursSpecification, Organization, Person, PostalAddress, Question, WebPage, WebSite
- Images: 8, missing alt: 2

## 6. Duplicates and hidden text across pages

- Pages with text hidden from visitors: 0 of 3
- Titles used on more than one page: 0
- H1s used on more than one page: 0
- Meta descriptions used on more than one page: 0

## 7. Mobile speed (Google PageSpeed Insights)

- Not run (`--no-pagespeed`).

## 8. Not checked by this script: check by hand

- Google rankings, the map pack and AI Overviews: `tools/serp.py` (SerpApi free tier) or by hand; never scrape Google.
- AI answers: `tools/ai_answers.py` for Gemini (free tier); ChatGPT, Perplexity, Claude and AI Mode by hand.
- Google Business Profile: name, category, landing URL, reviews, photos, Q&A.
- Directory listings AI answers cite (FindTreatment.gov, Psychology Today, state lists).
- Whether real AI crawlers get past the firewall / bot protection (needs the firewall logs).
- Content loaded by JavaScript after page load (this script reads the HTML as served).
- With access: Search Console (queries and pages for the service + city), call tracking by landing page, GBP calls, form completions.
