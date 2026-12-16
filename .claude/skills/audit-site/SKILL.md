---
name: audit-site
description: Run the full local SEO + conversion audit on one business website, from inputs to the five problems costing it the most calls. Use when asked to audit a site, run the workflow, or find why a local business isn't getting calls.
---

# Audit a site

Follow the stages in order. Read `CLAUDE.md` first: its rules apply to every stage. Each stage writes into one run folder, `reports/<domain>-<date>/`.

## Inputs

Ask for, or confirm: the site's domain, the main service, the city (as `City,State,Country`), and the industry profile (`profiles/*.json`; copy `treatment-center.json` for a new industry). Nothing else is needed.

## 1. What the site targets

Fetch the homepage and the main service and location pages' titles and H1s (`audit.py` writes them). List the searches **the site itself is going after** (service + city combinations in its titles, H1s, URLs and Business Profile name). Judge the site on those, not on searches you picked for it.

## 2. Evidence collected by hand (free, no APIs)

Copy `research/_template/` to `research/<business>/`. The person running the audit fills it in:

- Google, per search: run `python tools/search_urls.py "<search>" "<City,State,Country>" --site <domain>` and record page 1, page 2, the map pack, the AI Overview and the `site:` result.
- AI answers: the template's prompt in ChatGPT, Gemini, Claude, Perplexity and Google AI Mode, **3 runs each**, with the sources each cites.
- Business Profile: name, category, rating, reviews, the page it links to, and the same for map-pack #1 and #2.
- Benchmark list: the 2–3 competitor pages that win the main search.

Wait for this before ranking. If a step was skipped, say so in the memo's data gaps.

## 3. Measure the site

```bash
python audit.py https://<domain> --query "<main search>" --service <service> --city <city> \
  --url <business-profile landing page> --url <main service page> [--url ...]
```

Read `report.md`. Note bot challenges, sitemap errors and anything "not checked".

## 4. Capture what visitors see

```bash
node tools/capture.mjs reports/<run> <landing page> <main service page> ...
```

Open every phone screenshot yourself. The numbers miss things a person sees (a chat bubble over the call bar). If the site's bot protection blocks the browser, record it and use manual full-page screenshots instead. Never work around it.

## 5. Benchmark (skyscraper, from data)

Run `audit.py` with `--url` on each competitor page from the benchmark list (one run per competitor domain, `--max-pages 5`). Build a yes/no and counts table: the site vs. each winner, for every check in `checklists/checks.md` that the reports measure (facts in content, license numbers, H1 match, call button on first screen, form fields, structured data types, hidden text). Write it to `reports/<run>/benchmark.md`. A gap counts only if the winners have it and the site doesn't. Never copy competitors' text.

## 6. Conversion review

Apply the `cro` skill to the landing page and the main service page, using the screenshots and `capture.json`, as a **call** business: the conversion is a phone call (or a form when they're not ready to call). Focus on the first phone screen (promise, proof, call button), trust near the call button, payment clarity, and form friction. Record findings against checks K1–K3 and C1–C3.

## 7. Findings

Go through `checklists/checks.md` row by row. For each problem, write one line in `reports/<run>/findings.md`: check ID, stage, what was seen, the evidence (file and field, or screenshot), the label (measured/derived/inferred). Group findings that share one root cause into one problem.

## 8. Verify (a person)

For the top 7 candidates, write in `reports/<run>/verification.md` how to check each by hand (open the page, the screenshot, the source) and the known false positive to rule out. The person marks each **confirmed**, **adjusted** or **dismissed**, with the reason. Keep dismissed ones listed.

## 9. Memo

Use the `write-memo` skill on the verified findings.
