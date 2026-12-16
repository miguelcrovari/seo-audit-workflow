# seo-audit-workflow: rules for every run

The job: find the **five problems most likely costing a local business calls (and, for treatment centers, admissions)**, ranked by that cost, not by traffic. Any request to audit a site (e.g. "Audit example.com for detox in Phoenix, AZ") runs the workflow in the `audit-site` skill.

## Evidence

- Label every claim: **measured** (a tool or a capture shows it), **derived** (arithmetic on measured), **inferred** (a judgment). Never present correlation as cause.
- Never say something is absent unless the whole source was seen. Partial capture → "not in the part seen".
- Every finding cites a check ID from `checklists/checks.md`; every check cites a source in `docs/sources.md`.
- Claims from AI research (Gemini, Claude, any model) are candidates until checked against the primary source.

## Collection

- Public information and free tools or free tiers only. No paid tools, no account access (Search Console, analytics, call tracking).
- Never submit forms, call the business or contact anyone there. Inspect forms; don't fill them in.
- Never scrape Google. Google results come from SerpApi's free tier (`tools/serp.py`) or are recorded by hand.
- Never fake a crawler's identity (no GPTBot/ClaudeBot user agents). robots.txt is measurable; firewall behaviour is not.
- Never work around bot protection. If a site challenges the tools, record it and use manual screenshots.
- Crawl small and slow: `--max-pages` ≤ 50, `--delay` ≥ 1 s.

## Benchmarks

- "What a good page has" comes from the pages winning the search, audited the same way. Compare features (yes/no, counts), never copy competitors' text.

## Output

- The memo is a draft for a person to check before it goes anywhere. The tools never mark their own findings as checked.
- Known traps are in `checklists/checks.md` → apply the guards on every run.
