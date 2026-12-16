# SEO audit evidence: https://calvarycenter.com/

Run 2026-12-16T17:30:36 · query **alcohol detox phoenix** · service **detox** · city **phoenix** · 3 pages fetched · user agent `seo-audit-workflow/0.1 (+https://github.com/miguelcrovari/seo-audit-workflow)`

Everything below was **measured by the script** from the site's public HTML. It is evidence, not a diagnosis: the `audit-site` skill turns it into findings, and a person checks them.

## 1. Can crawlers get in?

- Homepage fetch: status 200, bot challenge page: **no**.
- robots.txt: status 200. Sitemaps declared: 0.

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

- Main service pages in the site's own menus: **11** (audited first, after the homepage)
  - Locations: https://calvarycenter.com/locations/
  - Calvary Healing Center Main Campus: https://calvarycenter.com/locations/calvary-healing-center-main-campus/
  - Calvary Healing Center – West Valley: https://calvarycenter.com/locations/calvary-healing-center-west-valley/
  - Calvary Healing Center – Metro Outpatient: https://calvarycenter.com/locations/calvary-healing-center-metro-outpatient/
  - Addiction Treatment: https://calvarycenter.com/programs-and-services/
  - Addiction Therapies: https://calvarycenter.com/addiction-treatment-programs/
  - CBT Treatment: https://calvarycenter.com/addiction-treatment-programs/cbt-therapy/
  - Dialectical Behavior Therapy: https://calvarycenter.com/addiction-treatment-programs/dialectical-behavior-therapy/
  - MAT Therapy: https://calvarycenter.com/addiction-treatment-programs/mat-therapy/
  - Group Therapy: https://calvarycenter.com/addiction-treatment-programs/group-therapy-for-addiction/
  - Substance Treatment: https://calvarycenter.com/substance-treatment/
- Sitemap URLs found: **64** (from 4 sitemap files).

## 3. Which pages compete for "alcohol detox phoenix"

| URL | Service term in | City term in | Main words | H1 |
|---|---|---|---|---|
| https://calvarycenter.com/programs-and-services/detox-program/ | h1, url | title | 762 | Drug and Alcohol Detox |

- Pages with **both** the service and the city in title, H1 or URL: **1**. More than one is a cannibalisation risk (Google has to pick which page answers the search). Confirm with a `site:` search and Search Console's Pages report for the query.

## 4. The facts a caller needs, page by page

| Page | public_insurance | private_insurance | accreditation | state_license | levels_of_care | admissions | License no. |
|---|---|---|---|---|---|---|---|
| https://calvarycenter.com/programs-and-services/detox-program/ | **none** | **none** | **none** | **none** | detox, detoxification, inpatient, intensive outpatient, outpatient | **none** | - |
| https://calvarycenter.com/ | **none** | **none** | **none** | **none** | detox, detoxification, inpatient, medication-assisted, outpatient | **none** | - |
| https://calvarycenter.com/blog/important-questions-to-ask-a-phoenix-treatment-center/ | **none** | **none** | **none** | **none** | detox, inpatient, intensive outpatient, outpatient | **none** | - |

Only in the menu, header or footer (repeated site-wide, not this page's content):
- https://calvarycenter.com/programs-and-services/detox-program/: levels_of_care: MAT
- https://calvarycenter.com/: levels_of_care: MAT, intensive outpatient
- https://calvarycenter.com/blog/important-questions-to-ask-a-phoenix-treatment-center/: levels_of_care: MAT

> The table is the page's own content (menus, header, footer and forms removed). A badge that is only an image with no alt text is invisible to this check. Removing the menu relies on standard HTML tags; on an unusual theme, compare one page by hand.

## 5. Page by page

### https://calvarycenter.com/programs-and-services/detox-program/

- Title (64 chars): Drug & Alcohol Treatment in Phoenix, AZ | Calvary Healing Center
- H1: Drug and Alcohol Detox
- Meta description: Find support and recovery from drug and alcohol addiction at Calvary Healing Center in Phoenix, AZ. We offer a range of programs to help individuals achieve lasting sobriety. Call now for a confidential consultation.
- Canonical: https://calvarycenter.com/programs-and-services/detox-program/ · noindex: no
- Main-content words: 762
- "detox": title no, H1 yes, URL yes, 16× (2.1 per 100 words)
- "phoenix": title yes, H1 no, URL no, 2× (0.26 per 100 words)
- Service + city phrases: 2 · "near me": 0
- Tap-to-call links: 7 (8332835100, 8884925113) · phone numbers in text: 8332835100, 8884925113
- Form 1: 1 fields, 0 required
- Form 2: 1 fields, 0 required
- Form 3: 4 fields, 0 required
- Structured data types: **none**
- Images: 6, missing alt: 4

### https://calvarycenter.com/

- Title (59 chars): Calvary Healing Center | Drug & Alcohol Rehab | Phoenix, AZ
- H1: Calvary Healing Center
- Meta description: Drug and alcohol rehab begins at Calvary Healing Center in Phoenix, AZ. We support dual diagnosis and addiction treatments.
- Canonical: https://calvarycenter.com/ · noindex: no
- Main-content words: 996
- "detox": title no, H1 no, URL no, 5× (0.5 per 100 words)
- "phoenix": title yes, H1 no, URL no, 0× (0.0 per 100 words)
- Service + city phrases: 0 · "near me": 0
- Tap-to-call links: 4 (8884925113) · phone numbers in text: 8884925113
- Form 1: 1 fields, 0 required
- Form 2: 1 fields, 0 required
- Form 3: 4 fields, 0 required
- Structured data types: ImageObject, InteractionCounter, ItemList, Organization, Person, VideoObject, WatchAction
- Images: 34, missing alt: 32

### https://calvarycenter.com/blog/important-questions-to-ask-a-phoenix-treatment-center/

- Title (63 chars): Important Questions to Ask a Phoenix Treatment Center | Calvary
- H1: Important Questions to Ask a Phoenix Treatment Center
- Meta description: There are several important questions that you should ask when looking for a treatment center in Phoenix, AZ.
- Canonical: https://calvarycenter.com/blog/important-questions-to-ask-a-phoenix-treatment-center/ · noindex: no
- Main-content words: 615
- "detox": title no, H1 no, URL no, 1× (0.16 per 100 words)
- "phoenix": title yes, H1 yes, URL yes, 6× (0.98 per 100 words)
- Service + city phrases: 0 · "near me": 0
- Tap-to-call links: 6 (6027554466, 8332835100, 8884925113) · phone numbers in text: 8332835100, 8884925113
- Form 1: 1 fields, 0 required
- Form 2: 1 fields, 0 required
- Form 3: 4 fields, 0 required
- Structured data types: **none**
- Images: 5, missing alt: 3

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
