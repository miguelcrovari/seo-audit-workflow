---
name: audit-site
description: Run the full local SEO + conversion audit on one business website, from inputs to the five problems costing it the most calls. Use when asked to audit a site, run the workflow, or find why a local business isn't getting calls.
---

# Audit a site

Follow the stages in order. Read `CLAUDE.md` first: its rules apply to every stage. Everything goes into one run folder, `reports/<domain>-<date>/`. The stage numbers match the README.

## 1. Inputs

Confirm: the domain, the main service, the city (as `City,State,Country`), the business name, and the industry profile (`profiles/*.json`; copy `treatment-center.json` for a new industry).

## 2. What the site targets

Run stage 5's `audit.py` first if needed, then read the titles, H1s and URLs of the main pages, and the Business Profile name from stage 3. List the searches **the site itself goes after** (service + city combinations). Pick 4–8 of them across three kinds: ready to call, can I pay or trust it, brand. Judge the site on those, not on searches you picked for it. Write the list at the top of `findings.md`.

## 3. Search results

```bash
python tools/serp.py --out reports/<run> --domain <domain> --location "<City,State,Country>" --search "<search>" ...
```

With `SERPAPI_KEY` (free tier) it writes `serp.md`. Without it, it prints the Google links; the person records them in `research/<site>/evidence.md` (copy `research/_template/`). Note from the map pack: the business's name, rating and reviews, and its website link (the page Google Maps sends people to). Note the 2–3 competitor pages that win the main search, for stage 7.

## 4. AI answers

```bash
python tools/ai_answers.py --out reports/<run> --name "<business>" --domain <domain> --prompt "What are the best <service> in <city>?"
```

With `GEMINI_API_KEY` (free tier) it writes `ai_answers.md` (3 runs). ChatGPT, Perplexity, Claude and Google AI Mode are asked by hand, 3 runs each, into `evidence.md`. Record "named in X of 3" and every source cited.

## 5. Measure the site

```bash
python audit.py https://<domain> --query "<main search>" --service <service> --city <city> \
  --url <the page Google Maps links to> --url <main service page> [--url ...]
```

Read `report.md`. Note bot challenges, sitemap errors and anything "not checked".

## 6. Capture what visitors see

```bash
node tools/capture.mjs reports/<run> <page Google Maps links to> <main service page> ...
```

Open every phone screenshot. The numbers miss things a screenshot shows (a chat bubble over the call bar). If bot protection blocks the browser, record it and use manual screenshots. Never work around it.

## 7. Benchmark (skyscraper, from data)

Run `audit.py` on each competitor page from stage 3 (`--url <page> --max-pages 3`, one run per competitor). Build a yes/no and counts table in `benchmark.md`: the site vs. each winner, for the checks the reports measure (insurance and license facts in content, H1 match, call button on the first phone screen, form fields, structured data types, hidden text). A gap counts only if the winners have it and the site doesn't. Never copy competitors' text. If no competitor pages were recorded, say so in the memo.

## 8. Conversion review

Apply the `cro` skill to the page Google Maps links to and the main service page, using the screenshots and `capture.json`, for a **call** business: the conversion is a phone call (a form only for those not ready to call). Focus on the first phone screen (promise, proof, call button), trust near the call button, payment clarity and form friction. Record against checks K1–K3 and C1–C3.

## 9. Findings

Go through `checklists/checks.md` row by row. For each problem, one line in `findings.md`: check ID, stage, what was seen, the evidence (file and field, or screenshot), the label. Apply the known-trap guards. Group findings that share a root cause.

## 10. Rank and write

Use the `write-memo` skill. The memo is a draft: tell the person running the audit which findings rest on a single capture or a single AI run, so they can check them by hand before it goes anywhere.
