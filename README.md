# seo-audit-workflow

A repeatable workflow that finds **the five website problems most likely costing a local business calls**, ranked by that cost (and, for treatment centers, admissions), not by traffic. It runs on free, public sources and on any site.

**Example run:** [Purpose Healing Center, Phoenix → the five problems](reports/purposehealingcenter.com-2026-12-16/memo.md)

## How it works

Scripts measure, a person checks, skills judge. Start with the `audit-site` skill in Claude Code; it walks through these stages and writes everything into one run folder.

| # | Stage | What happens | Tool | Output |
|---|---|---|---|---|
| 1 | Inputs | Domain, main service, city, industry profile | `profiles/*.json` | — |
| 2 | What the site targets | Read its own titles, H1s and Business Profile name; judge it on the searches **it** goes after | `audit.py` | — |
| 3 | Evidence by hand | Google results, map pack, AI Overview; ChatGPT, Gemini, Claude, Perplexity, AI Mode (3 runs each); the Business Profile; the winning competitor pages | `tools/search_urls.py` + `research/_template/evidence.md` | `research/<site>/evidence.md` |
| 4 | Measure the site | Crawler access, competing pages, the facts a caller needs page by page, hidden and repeated text, forms, tap-to-call, structured data, speed | `audit.py` | `report.md`, `data.json` |
| 5 | Capture what visitors see | Phone and desktop screenshots; call buttons, fixed bars and what covers them; forms as rendered | `tools/capture.mjs` | `screenshots/`, `capture.json` |
| 6 | Benchmark (skyscraper) | The same audit on the pages that win the search; yes/no and counts, never copied text | `audit.py` on competitors | `benchmark.md` |
| 7 | Conversion review | The page as a call path: first phone screen, trust, payment clarity, form friction | `cro` skill | in `findings.md` |
| 8 | Findings | Every problem against `checklists/checks.md`, labelled measured / derived / inferred, grouped by root cause | `audit-site` skill | `findings.md` |
| 9 | Verify | A person checks each top candidate by hand; dismissed ones stay listed with the reason | `audit-site` skill | `verification.md` |
| 10 | Rank and write | Impact on calls × confidence; five different root causes; at least one about AI answers | `write-memo` skill | `memo.md` |

## Where the data comes from

**Free sources only: no paid APIs, no account access.** Everything the scripts read is public: the site's pages, robots.txt, sitemap, and Google PageSpeed Insights (a free key). Some steps are manual:

| Step | Why it's manual | How |
|---|---|---|
| Google rankings, map pack, AI Overviews | Google's terms forbid automated querying; doing it legally needs a paid SERP API | `python tools/search_urls.py "<search>" "<City,State,Country>" --site <domain>` prints the exact links; record them in the template |
| AI assistants' answers | Scripting them needs API accounts and keys; the free apps can't be scripted | Same prompt 3× in each; record "named in X of 3" and the sources cited |
| Google Business Profile | Google's Places API needs a billing account | Read it on Google Maps |
| Search Console, analytics, call tracking | Need the business's accounts | Not used; the memo lists what access would confirm |

With a SERP API key the Google step could be automated later; nothing depends on it.

Also not checkable from outside: whether real AI crawlers get past a site's firewall (robots.txt is checked; firewall behaviour needs the site's logs). Some sites' bot protection blocks automated browsers: `capture.mjs` records it, and manual screenshots replace it. The tools never fake a crawler or work around bot protection.

## How it catches its own mistakes

This is where the judgment is:

1. **Every claim is labelled** measured, derived or inferred; every finding cites a check, every check cites a source (`docs/sources.md`, tiered: platform documentation → published data → practitioner consensus).
2. **A person verifies the top candidates** before the memo, with a written check for each and the false positive to rule out (`verification.md`).
3. **Known false positives are listed and guarded** (`checklists/checks.md`). Four were caught in the first run: menu text counted as page content, a hidden keyword list read as content, a script-loaded form missed, a call bar covered by a chat bubble missed. Each became a fix in the tools.
4. **AI research is not trusted on its own.** Claims from AI research reports stay out of checks until traced to a primary source.

## Repo map

| Path | What |
|---|---|
| `CLAUDE.md` | Rules for every run |
| `.claude/skills/audit-site/` | The conductor: runs the stages |
| `.claude/skills/cro/` | Conversion review, from [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) (MIT, unchanged; see `SOURCE.md`) |
| `.claude/skills/write-memo/` | Ranking by calls and admissions, and the memo |
| `checklists/checks.md` | Every check: stage, how measured, threshold, source; known false positives |
| `docs/sources.md` | Sources with tier and date checked |
| `docs/workflow-draft.md` | The design notes |
| `audit.py` | Site measurement |
| `tools/capture.mjs` | Phone and desktop capture |
| `tools/search_urls.py` | The Google links to record by hand |
| `profiles/` | Industry facts to look for (`treatment-center.json`) |
| `research/` | Evidence recorded by hand; `_template/` to start |
| `reports/` | One folder per run |

## Run it

```bash
pip install -r requirements.txt
```

```bash
python audit.py https://example.com --query "alcohol detox phoenix" --service detox --city phoenix \
  --url https://example.com/landing-page/ --url https://example.com/service-page/
```

```bash
node tools/capture.mjs reports/example.com-2026-12-16 https://example.com/landing-page/
```

`capture.mjs` needs Playwright and its Chromium (`npm i playwright && npx playwright install chromium`). PageSpeed needs a free Google API key in `PSI_API_KEY`. `--max-pages` (default 25) and `--delay` (default 1.5 s) keep crawls small and polite. Saved HTML (`reports/*/html/`) stays local so findings can be checked against the source.

## Next

Benchmark comparison as a script (stage 6 is a procedure today and wasn't run in the example); search set built from the profile; tests from the saved pages for the four false positives above.
