# Purpose Healing Center: five problems costing detox calls in Phoenix

**Draft, 2026-12-16: for a person to check before it goes anywhere.** Purpose targets "alcohol detox phoenix" and wins the map pack, but its own site is not in the top 20 organic results, and on phones its call bar is covered.

| # | Problem | Stage | Why it costs calls | Evidence | Fix | Effort | Quick win |
|---|---|---|---|---|---|---|---|
| 1 | The chat bubble covers the call bar on phones *(M)*. The Business Profile's landing page has no other call button on the first screen *(M)*. | Called | Map-pack visitors land on this page *(M)* and can't see the number to tap *(M)*. Some likely leave without calling *(I)*. | K1 · `screenshots/locations-arizona-phoenix-phone-first.png`, `home-phone-first.png`, `capture.json` | Move or hide the chat bubble on phones. Add a call button above the fold. | Low | ✓ |
| 2 | Four pages compete for Phoenix detox *(M)*. The Profile links to a "rehab" page with no "detox" in its title or H1 *(M)*. | Found | The site is not in the top 20 for its main search *(M)*. Split signals likely cause this *(I)*. | F1, F2, F3, C3 · `serp.md`, `report.md` §3, §5 | Pick one Phoenix detox page. Merge the others into it with redirects, and point the Profile at it. | Medium | |
| 3 | 8 pages hide keyword lists from visitors *(M)*. These include the homepage and the Profile landing page, and one names a competitor *(M)*. An SEO tool injects them *(I)*. | Found (risk) | Google's spam policy names hidden text *(M)*. A penalty would hit every search *(I)*. Neither winner does this *(M)*. | R1, R2 · `report.md` §5–6, `benchmark.md` | Turn off the tool's hidden modules and remove the blocks. | Low | ✓ |
| 4 | The detox pages name no insurance in their content *(M)*. License numbers appear on 1 of 24 pages *(M)*. | Chosen | Callers ask "will my insurance pay?" first *(I)*. The detox pages leave that unanswered *(M)*. | C1, C2 · `report.md` §4 | Add AHCCCS, the main private plans and the license numbers to each detox page's content. | Low | ✓ |
| 5 | AI assistants rarely name Purpose *(M)*: only Gemini, 1 of 3 that name centers *(M)*. | Found · AI | People asking AI for a detox center get other names *(M)* and likely call those *(I)*. | F4, F6 · `ai_answers.md` | Claim or complete listings in the sources the answers cite: Psychology Today Phoenix, FindTreatment.gov, the IHS list. | Medium | |

## With Search Console and call tracking access

- Search Console: check which pages get impressions for "alcohol detox phoenix", and whether they split (#2). This would turn "likely" into measured.
- Call tracking by landing page: phone calls from the Profile page before and after the chat-bubble fix (#1).
- Manual actions report: confirm whether the hidden text (#3) has drawn a penalty.
- Business Profile Insights: calls and website clicks, to size the map-pack traffic that #1 and #4 affect.

## Limitations

- Google results come from one hand capture, not searched from Phoenix. Four of the five target searches and the `site:` check weren't recorded.
- AI answers are single runs, and Perplexity wasn't asked. #5 rests on one run per assistant.
- #1 rests on one capture per page. `/phoenix-detox/` and `/medical-detox/` served a bot check and weren't captured. Mobile speed wasn't measured.
