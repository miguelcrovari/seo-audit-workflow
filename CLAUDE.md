# seo-audit-workflow: rules for every run

The job: find the **five problems most likely costing a local business calls (and, for treatment centers, admissions)**, ranked by that cost, not by traffic. Start with the `audit-site` skill.

## Evidence

- Label every claim: **measured** (a tool or a capture shows it), **derived** (arithmetic on measured), **inferred** (a judgment). Never present correlation as cause.
- Never say something is absent unless the whole source was seen. Partial capture → "not in the part seen".
- Every finding cites a check ID from `checklists/checks.md`; every check cites a source in `docs/sources.md`.
- Claims from AI research (Gemini, Claude, any model) are candidates until checked against the primary source.

## Collection

- Free and public sources only. No paid APIs, no account access (Search Console, analytics, call tracking).
- Never scrape Google. Rankings, map pack, AI Overviews and AI answers are recorded by hand (`research/_template/evidence.md`, `tools/search_urls.py`).
- Never fake a crawler's identity (no GPTBot/ClaudeBot user agents). robots.txt is measurable; firewall behaviour is not.
- Never work around bot protection. If a site challenges the tools, record it and use manual screenshots.
- Crawl small and slow: `--max-pages` ≤ 50, `--delay` ≥ 1 s.

## Benchmarks

- "What a good page has" comes from the pages winning the search, audited the same way. Compare features (yes/no, counts), never copy competitors' text.

## Judgment

- A person verifies each top-5 candidate before the memo (`verification.md`). Dismissed findings stay listed with the reason.
- Known false positives are in `checklists/checks.md` → check them on every run.
