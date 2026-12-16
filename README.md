# seo-audit-workflow

A repeatable workflow, built with **Claude Code**, that finds **the five website problems most likely costing a local business calls**, ranked by that cost (and, for treatment centers, admissions), not by traffic. It uses public information and free tools only, and runs on any site.

**Example run:** [Purpose Healing Center, Phoenix → the memo](reports/purposehealingcenter.com-2026-12-16/memo.md). The Google and AI evidence it used was recorded by hand beforehand: [`research/purpose-healing-center/evidence.md`](research/purpose-healing-center/evidence.md).

## How it works

Scripts measure, skills judge, and a person checks the result before it goes anywhere. In Claude Code, ask for an audit in plain words; the `audit-site` skill runs these stages and writes everything into one run folder, `reports/<domain>-<date>/`.

| # | Stage | What happens | Tool | Output |
|---|---|---|---|---|
| 1 | Inputs | Domain, service and city from the request; it works out the location, business name and industry profile | `profiles/*.json` | — |
| 2 | Evidence check | **Always stops here:** reports what evidence it found (keys, the hand-recorded file) and what's missing; the person decides to carry on or record more | `audit-site` skill | reply to the person |
| 3 | Search results | The searches the site itself targets; Google from the city: organic 1–20, map pack, AI Overview and its sources; where the site ranks; who wins | `tools/serp.py` | `serp.md`, `serp.json` |
| 4 | AI answers | The same question to AI assistants, 3 runs each: named or not, and the sources cited | `tools/ai_answers.py` (Gemini) + by hand (the rest) | `ai_answers.md`, `research/<site>/evidence.md` |
| 5 | Measure the site | Homepage, the main service pages from the site's own menus, and matching sitemap pages: crawler access, competing pages, the facts a caller needs page by page, hidden and repeated text, forms, structured data, speed | `audit.py` | `report.md`, `data.json` |
| 6 | Capture what visitors see | Phone and desktop screenshots; call buttons, fixed bars and what covers them; forms as rendered | `tools/capture.mjs` | `screenshots/`, `capture.json` |
| 7 | Benchmark (skyscraper) | The same audit on the pages winning the search; yes/no and counts, never copied text | `audit.py` on competitors | `benchmark.md` |
| 8 | Conversion review | The page as a path to a call: first phone screen, trust, payment clarity, form friction | `cro` skill | in `findings.md` |
| 9 | Findings | Every problem against `checklists/checks.md`, labelled measured / derived / inferred, grouped by root cause | `audit-site` skill | `findings.md` |
| 10 | Rank and write | Impact on calls × confidence; five different root causes; at least one about AI answers | `write-memo` skill | `memo.md` |

## Where the data comes from

Public information and free tiers only. No paid tools, no account access, no forms submitted, nobody contacted.

| Data | Free source | Without a key |
|---|---|---|
| The site's pages, robots.txt, sitemap | Fetched directly, small and slow, honest user agent | — |
| What visitors see | A headless browser (Playwright) | Manual screenshots if the site's bot protection blocks it |
| Google results, map pack, AI Overview | **SerpApi free plan: 250 searches/month** (`SERPAPI_KEY`). About 2 per search, plus 1 per AI Overview that needs a second request | `serp.py` prints the exact Google links to record by hand. Google's terms forbid scripting Google directly |
| Gemini's answer | **Gemini API free tier**, grounded in Google Search (`GEMINI_API_KEY`). The free search quota depends on the model; Google's pages give different figures, so check yours | By hand |
| ChatGPT, Perplexity, Claude, Google AI Mode answers | No free API route | By hand, 3 runs each, in `research/<site>/evidence.md` |
| Mobile speed | **PageSpeed Insights API**, free key (`PSI_API_KEY`) | The report says it wasn't measured |
| Google Business Profile | Read on Google Maps (the Places API needs a billing account) | By hand |

Not available from outside, so the memo says what it would add: Search Console, call tracking, analytics, and the site's firewall logs (whether real AI crawlers get through; robots.txt is checked, firewall behaviour isn't).

## Built-in guards

- **Labels.** Every claim is measured, derived or inferred; every finding cites a check, every check cites a source (`docs/sources.md`: platform documentation → published data → practitioner consensus, each dated).
- **Known traps.** `checklists/checks.md` lists the ways automated audits mislead (menus counted as content, hidden text, script-loaded forms, covered call buttons, bot-check pages, single AI runs) and the guard for each.
- **Never faked or forced.** No fake crawler identities, no scraping Google, no getting around bot protection.
- **AI research isn't trusted on its own.** Claims from AI research reports stay out of the checks until traced to a primary source.

## Run it

Open the repo in Claude Code and ask for an audit in plain words:

```
Audit purposehealingcenter.com for detox in Phoenix, AZ, and push the results to main.
```

The workflow works out the rest. Its first reply is always an evidence check: what it found (API keys, evidence recorded by hand in `research/<site>/evidence.md`), what's missing, and the choice to carry on (gaps go into the memo's limitations) or record more first. With no evidence at all, it creates the file and gives you the exact Google links and AI prompt to record. Once you answer, it runs to the memo.

What it runs, if you want to run the tools yourself:

```bash
pip install -r requirements.txt
```

```bash
export SERPAPI_KEY=...   PSI_API_KEY=...   GEMINI_API_KEY=...   # free; any can be left out
```

```bash
python audit.py https://example.com --query "alcohol detox phoenix" --service detox --city phoenix \
  --url https://example.com/landing-page/ --url https://example.com/service-page/
```

```bash
python tools/serp.py --out reports/example.com-<date> --domain example.com \
  --location "Phoenix,Arizona,United States" --search "alcohol detox phoenix" --search "drug rehab phoenix"
```

```bash
python tools/ai_answers.py --out reports/example.com-<date> --name "Example Center" --domain example.com \
  --prompt "What are the best alcohol detox centers in Phoenix?"
```

```bash
node tools/capture.mjs reports/example.com-<date> https://example.com/landing-page/
```

`capture.mjs` needs Playwright and its Chromium (`npm i playwright && npx playwright install chromium`). Then ask Claude Code to run the `audit-site` skill on the run folder; it walks through the findings and the memo.

## Repo map

| Path | What |
|---|---|
| `CLAUDE.md` | Rules for every run |
| `.claude/skills/audit-site/` | The conductor: runs the stages |
| `.claude/skills/cro/` | Conversion review, from [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) (MIT, unchanged; see `SOURCE.md`) |
| `.claude/skills/write-memo/` | Ranking by calls and admissions, and the memo |
| `checklists/checks.md` | Every check: stage, how measured, threshold, source; known traps |
| `docs/sources.md` | Sources with tier and date checked |
| `audit.py` | Site measurement |
| `tools/serp.py` | Google results (SerpApi free tier, or the links to record by hand) |
| `tools/ai_answers.py` | Gemini's answers (free tier) |
| `tools/capture.mjs` | Phone and desktop capture |
| `profiles/` | Industry facts to look for (`treatment-center.json`) |
| `research/` | Evidence recorded by hand; `_template/` to start |
| `reports/` | One folder per run. The pages' saved HTML (`html/`, cited in findings) stays local and isn't committed, since it copies third-party pages; rerun the audit to regenerate it |
