# Workflow design notes (v0 draft; the README is current)

One of three drafts to be merged into the final spec. Status of each stage: **built**, **to build**.

## The job

Input a local business's website, its main service and its city. Get back the five problems most likely costing it calls, ranked, with the evidence for each and how to verify it.

**Outside-in and free:** everything comes from public sources. No paid APIs, no Search Console, analytics or call tracking. Steps Google's terms don't let a script do (rankings, map pack, AI Overviews) are done by hand with a template. The memo says what access would confirm.

## Stages

| # | Stage | Input | Output | Tool | Status |
|---|---|---|---|---|---|
| 1 | **Inputs** | domain, service, city, industry profile | `run.json` | CLI arguments, `profiles/*.json` | built (args) |
| 2 | **Search set** | service, city, profile | 8–12 searches at three stages: ready to call, can I pay, researching | script + profile templates | to build |
| 3 | **Collect results** | search set | for each search: organic top 20, map pack, AI Overview; AI-assistant answers and their sources; the Business Profile | **by hand** (no paid APIs): `tools/search_urls.py` + `research/_template/evidence.md`. A SERP API could automate it later | built (manual) |
| 4 | **Benchmark (skyscraper)** | top 3 organic + top 3 map-pack competitors | the same audit on their ranking pages; a feature matrix: what winners have that the site lacks | `audit.py` on each competitor | to build (audit built) |
| 5 | **Site audit** | domain, priority pages | crawler access, competing pages, caller facts per page, hidden/duplicate text, forms, tap-to-call, schema, speed | `audit.py` | built |
| 6 | **Page capture** | ranking and landing pages | full-page screenshots, mobile and desktop; first-screen text | `tools/capture.mjs` (Playwright) | built |
| 7 | **Conversion review** | screenshots, first-screen text, forms | path to the call, friction, trust, message match from search to page | `cro` skill (vendored), applied as a call path by `audit-site` | built |
| 8 | **Diagnose and rank** | everything above | problems grouped by stage **found → chosen → called**; rank = impact on calls × confidence (effort shown, not ranked on) | `write-memo` skill (ranking folded in) | built |
| 9 | **Verify** | ranked problems | for each: how to check it by hand, known false positives | `audit-site` skill + `checklists/checks.md` false positives | built |
| 10 | **Memo** | verified top 5 | one page: the 5 problems, evidence, fix, quick wins, what access would confirm | `write-memo` skill | built |

## Rules the workflow follows

- **Measured, derived or inferred:** every finding carries one label. Correlation is never stated as cause.
- **The script measures, a person judges.** Scripts collect and count; skills reason over the evidence; a person verifies the top 5.
- **Benchmarks come from the results, not from opinion.** "What a good page needs" is whatever the pages winning the search have, measured the same way.
- **Polite and legal collection.** Small crawls with delays and an honest user agent; never scrape Google, never fake a crawler's identity.
- **Industry lives in a profile, not in code.** A new industry is a new `profiles/*.json`.

## Known false positives (from the first run)

- Menus and footers repeat site-wide facts (insurance, accreditation) on every page. Read the page's own content.
- Hidden blocks (`display:none`) can hold keyword lists. Report them separately; never count them as content.
- A bot-challenge page returns HTTP 200. Detect it before analysing.
- A firewall may treat a script differently from real crawlers. Robots.txt rules are measurable; firewall behaviour is not.
