---
name: audit-site
description: The SEO audit workflow. Use for any request to audit a website, e.g. "audit example.com for detox in Phoenix, AZ": runs every stage from inputs to the memo with the five problems costing the business the most calls.
---

# The SEO audit workflow

A request names a site, a service and a city ("Audit example.com for detox in Phoenix, AZ"). Work out everything else. Read `CLAUDE.md` first: its rules apply to every stage. Stage numbers match the README. Everything goes in one run folder, `reports/<domain>-<date>/`.

**Each run is independent.** If an earlier run exists (in `reports/` or in git history), don't open its findings, memo or benchmark until this run's memo is written. Regenerate every file; compare with the earlier run only in the closing summary.

## 1. Inputs

From the request: domain, service, city. Work out:
- **Location**: Google's canonical name, `City,State,Country` (e.g. `Phoenix,Arizona,United States`).
- **Business name**: from the homepage title or the Business Profile in the evidence.
- **Profile**: the `profiles/*.json` that fits the industry. If none fits, copy the closest, adapt its facts, and say so.
- **Main search**: `<service> <city>` as people type it (e.g. "alcohol detox phoenix" for a detox center whose pages say alcohol detox).

## 2. Evidence check: always stop here

Before collecting or measuring anything, check what evidence exists: `SERPAPI_KEY` and `GEMINI_API_KEY` in the environment, and `research/<business>/evidence.md`. Then reply to the person and **stop until they answer**. This is the workflow's checkpoint: the person decides whether to go on.

The reply has three parts:

1. **Found:** what each source covers, with dates. Keys present (and what they will collect), and what the evidence file holds: which searches, the map pack and the Business Profile's landing page, the AI Overview, which AI assistants and how many runs each, the competitors winning the main search.
2. **Missing:** against what stages 3–4 and 7 need: each targeted search, the `site:` check, all five assistants (ChatGPT, Gemini, Claude, Perplexity, Google AI Mode) with 3 runs each, the competitors. Flag evidence older than 30 days (results may have moved).
3. **The choice:** carry on with what's there, with every gap listed in the memo's limitations, or record the missing items first.

If there is no evidence file and no key, first copy `research/_template/` to `research/<business>/`, fill in its searches, and run `tools/serp.py` without a key so the reply can include the exact Google links and the AI prompt to use.

Carry on only when the person answers.

## 3. Search results

Searches: the main search plus 3–7 the site itself targets (service + city combinations in its menu, titles and Business Profile name), across ready to call, can I pay or trust it, and brand.

```bash
python tools/serp.py --out reports/<run> --domain <domain> --location "<location>" --search "<search>" ...
```

From the results (or the evidence file): where the site ranks and with which page; the map pack, including the business's own listing and **the page its Business Profile links to**; the AI Overview and its sources; and the competitors winning the main search (organic and map pack).

## 4. AI answers

```bash
python tools/ai_answers.py --out reports/<run> --name "<business>" --domain <domain> --prompt "What are the best <service> centers in <city>?"
```

Gemini is scripted with a key; ChatGPT, Perplexity, Claude and Google AI Mode come from the evidence file. Report "named in X of 3" per assistant and every source cited.

## 5. Measure the site

```bash
python audit.py https://<domain> --query "<main search>" --service <service> --city <city> --url <page the Business Profile links to>
```

`audit.py` audits the homepage, the main service pages it finds in the site's own menus (those naming the service or city first), and sitemap pages matching the search. Read `report.md`: note bot challenges, sitemap errors and anything "not checked".

## 6. Capture what visitors see

```bash
node tools/capture.mjs reports/<run> <homepage> <page the Business Profile links to> <main service page> ...
```

Open every phone screenshot: the numbers miss what a screenshot shows (a chat bubble over the call bar). If bot protection blocks the browser, record it. If an earlier run's screenshots exist in the folder, keep them only for pages this run couldn't capture, and label them with their date. Never work around bot protection.

## 7. Benchmark (skyscraper, from data)

For each competitor winning the main search (from stage 3), find its page for the service on its own website (web search is fine for finding a URL, never as ranking data) and run `audit.py https://<competitor> --query "<main search>" --service <service> --city <city> --url <that page> --max-pages 3 --no-pagespeed`. Build `benchmark.md`: the site vs. each winner, yes/no and counts, for what the reports measure (insurance and license facts in content, H1 matches the search, structured data types, hidden text, repeated text, call links). A gap counts only if the winners have it and the site doesn't. Never copy competitors' text. Record any site that blocks the tools.

## 8. Conversion review

Apply the `cro` skill to the homepage, the page the Business Profile links to and the main service page, using the screenshots and `capture.json`, for a **call** business: the conversion is a phone call (a form only for those not ready to call). Focus on the first phone screen (promise, proof, call button), trust near the call button, payment clarity and form friction. Inspect forms; never submit them. Record against checks K1–K3 and C1–C3.

## 9. Findings

Write `findings.md`: first the searches the site targets (stage 3), then one line per problem: check ID from `checklists/checks.md`, stage, what was seen, evidence (file and field, or screenshot), label (measured / derived / inferred). Apply the known-trap guards. Group findings that share a root cause.

## 10. Rank and write

Use the `write-memo` skill. Then tell the person, briefly: the five in order, what changed since the previous run if there was one, and which findings rest on a single capture or a single AI run, so they check those by hand before the memo goes anywhere.
