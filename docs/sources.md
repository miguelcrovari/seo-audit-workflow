# Sources

Every check in `checklists/checks.md` points here. **Tier 1** = the platform documenting its own behaviour. **Tier 2** = published data with a stated method. **Tier 3** = practitioner consensus or a community skill's rule. "Checked" = date and how the source was read.

| ID | Source | Tier | What it supports | Checked |
|---|---|---|---|---|
| S1 | [Google: Spam policies for web search](https://developers.google.com/search/docs/essentials/spam-policies) | 1 | Hidden text, keyword stuffing (incl. lists of cities and keywords), doorway pages, scaled content abuse | 2026-12-16, search summary of the official page |
| S2 | [Google Business Profile Help: How to improve your local ranking](https://support.google.com/business/answer/7091) | 1 | Local results rank on relevance, distance and prominence; reviews count toward prominence | 2026-12-16, search summary of the official page |
| S3 | [Google: Optimizing your website for generative AI features on Google Search](https://developers.google.com/search/docs/appearance/ai-features) | 1 | AI Overviews/AI Mode need a page that is indexed and snippet-eligible; no special optimisation; crawlable content; accuracy | 2026-12-16, search summary of the official page |
| S4 | [OpenAI: Overview of OpenAI crawlers](https://developers.openai.com/api/docs/bots) | 1 | OAI-SearchBot governs appearing in ChatGPT search; GPTBot is training; ChatGPT-User is user-initiated | 2026-12-16, search summary of the official page |
| S5 | [Anthropic: ClaudeBot, Claude-SearchBot, Claude-User](https://support.claude.com/en/articles/8896518) | 1 | Each bot has its own robots.txt entry; blocking Claude-SearchBot or Claude-User can reduce visibility in Claude's answers | 2026-12-16, search summary of the official page |
| S6 | [Perplexity: crawlers](https://docs.perplexity.ai/guides/perplexitybot) | 1 | PerplexityBot honours robots.txt; Perplexity-User generally does not | 2026-12-16, search summary of the official page |
| S7 | [Google: Local business (LocalBusiness) structured data](https://developers.google.com/search/docs/appearance/structured-data/local-business) | 1 | Business facts in structured data on the business's pages | 2026-12-16, search summary of the official page |
| S8 | [Google: Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) | 1 | Health topics (YMYL) get extra weight on trust signals; authorship encouraged | 2026-12-16, search summary of the official page |
| S9 | [Baymard Institute: checkout form fields](https://baymard.com/blog/checkout-flow-average-form-fields) | 2 | More form fields lowers usability more than more steps. **E-commerce checkout data, applied to lead forms by analogy** | 2026-12-16, search summary |
| S10 | [`cro` skill](../.claude/skills/cro/SKILL.md) (coreyhaines31/marketingskills, MIT) | 3 | Phone-first first screen (promise, proof, phone number visible without scrolling); trust near the call to action; friction. Its field-count percentages cite no source | 2026-12-16, read in full |
| S11 | Google Search, Maps and AI assistants as recorded in `research/<site>/evidence.md` | — | What searchers actually see, for this site, on that date | Per run |
| S12 | [SerpApi pricing](https://serpapi.com/pricing) and [Google Local API docs](https://serpapi.com/google-local-api) | Vendor | Free plan: 250 searches/month, 50/hour; Google results from a set location | 2026-12-16, search summary of the official pages |
| S13 | [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing) | Vendor | Free tier for search grounding. **Figures conflict across Google's pages and depend on the model**: check the current page | 2026-12-16, search summary; conflicting snapshots |
| S14 | [PageSpeed Insights API: Get started](https://developers.google.com/speed/docs/insights/v5/get-started) | 1 | Free API key; Core Web Vitals from real users (field) and lab | 2026-12-16, search summary of the official page; quota figures not confirmed |

**Not used:** statistics from AI research reports (Gemini Deep Research) that were not traced to a primary source here. They stay out of checks and memos until checked.
