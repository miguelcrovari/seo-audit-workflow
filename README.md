# seo-audit-workflow

A repeatable workflow for one question: **which website problems are costing a local business calls, and which to fix first.**

It splits the work the way it should be split:

1. **The script measures.** `audit.py` reads a site's public pages and writes the evidence: crawler access, which pages compete for the search, the facts a caller needs page by page, hidden text, repeated text, forms, tap-to-call, structured data, mobile speed.
2. **A person checks what a script can't.** Rankings, the map pack, AI answers and the Google Business Profile are recorded by hand in `research/<site>/evidence.md`.
3. **A person ranks.** The evidence is ranked by lost calls, with the uncertainty stated. *(The ranking skill is next.)*

Nothing the script writes is a diagnosis. Every report ends with what it could **not** check.

The full design, stage by stage, is in [`docs/workflow-draft.md`](docs/workflow-draft.md).

## Skills

| Skill | Source | Does |
|---|---|---|
| [`cro`](.claude/skills/cro/) | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills), MIT, vendored unchanged | Conversion review of a page or form: value proposition, CTA, phone-first first screen, trust, objections, friction |

## Run it

```bash
pip install -r requirements.txt
```

```bash
python audit.py https://example.com \
  --query "alcohol detox phoenix" --service detox --city phoenix \
  --url https://example.com/medical-detox/ \
  --url https://example.com/phoenix-detox/
```

- `--url` (repeatable): the pages you care about most. They are fetched first.
- `--max-pages` (default 25) and `--delay` (default 1.5 s): keep the crawl small and polite.
- `--profile`: the industry's facts to look for. `profiles/treatment-center.json` is the first one; copy it for another industry.
- Optional: set `PSI_API_KEY` for Google PageSpeed Insights (the keyless quota is often exhausted).

Output goes to `reports/<domain>-<date>/`: `report.md` to read, `data.json` for the next step, and `html/` (the pages as fetched, kept locally so any finding can be checked against the source; not committed).

## What it checks

| Area | Checks |
|---|---|
| Access | robots.txt rules for Googlebot, Bingbot and the AI crawlers (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended…); bot-challenge pages |
| Site shape | sitemap size; URL families built from one template (city pages, "how long does X stay in your system") |
| Search → page | which pages target the service and the city in title, H1 or URL (cannibalisation risk); keyword density; "near me" |
| The caller's facts | insurance (public and private), accreditation, state license numbers, levels of care, admissions, in the page's **own content**, separated from menu/footer and image-only badges |
| Content quality | repeated blocks inside a page, near-duplicate pages, **text hidden from visitors**, SEO-automation code injected into pages |
| Conversion | tap-to-call links, phone numbers, forms and their required sensitive fields (date of birth, member ID) |
| Structured data | JSON-LD types and whether they carry address, phone, rating |
| Speed | PageSpeed Insights mobile (lab and real-user) |

## What it can't check (by hand)

Rankings, map pack and AI answers (scraping Google breaks its terms) · what ChatGPT, Gemini, Claude and Perplexity say and cite · the Google Business Profile · directories AI answers cite · whether real AI crawlers get past a firewall · content rendered by JavaScript · anything needing access: Search Console, call tracking, GBP calls, form completions.

## Lessons from the first run

The first version reported "AHCCCS" on pages that don't mention it: it was reading the site's insurance mega-menu and a hidden keyword block as page content. Both are now separated, and the report says where each fact was found. Check one page by hand against the report on any new site.
