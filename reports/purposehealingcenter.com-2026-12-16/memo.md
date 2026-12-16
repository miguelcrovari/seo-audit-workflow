# Purpose Healing Center: five problems costing detox calls in Phoenix

**Draft for review: not yet checked by a person.** Purpose ranks #1 in Google's map pack for "alcohol detox phoenix", but its own website isn't in the top 20. On phones, its call bar is hidden under a chat bubble.

| # | Problem | Stage | Why it costs calls | Evidence | Fix | Effort | Quick win |
|---|---|---|---|---|---|---|---|
| 1 | No single Phoenix detox page Google can pick. Three pages compete for detox + Phoenix *(M)*. The Business Profile, named "Detox", links to a page headed "Rehab" *(M)*. The site isn't in the top 20; a directory page about Purpose is #12 *(M)* | Found | Searchers who skip the map pack reach competitors or a directory first *(I)*. Map pack visitors land on a page that doesn't say detox *(I)* | F1, F2, F3, C3 · `serp.md`, `report.md` §3, §5, `benchmark.md` | Make `/phoenix-detox/` the one Phoenix detox page: H1 "Alcohol & Drug Detox in Phoenix". Merge the North and Downtown pages into it with 301s. Point the Business Profile at it, or put detox in the location page's H1 | Medium | |
| 2 | The chat bubble covers the fixed call bar on phones *(M)*. On the Business Profile page and both detox pages, that bar is the only call button on the first screen *(M)* | Called | Every phone visitor from the map pack sees "Chat with us" where the call button should be *(M)*. Some will tap chat or leave instead of calling *(I)* | K1 · `screenshots/*-phone-first.png`, `capture.json` | Move the chat bubble above the bar (fix the existing `margin-bottom` rule) or hide it on phones. Add a "Call now" button to each page's first screen | Small | ✓ |
| 3 | Hidden keyword lists on 9 of 25 pages *(M)*, placed by an SEO automation script on every page *(M)*. Both winners have none *(M)* | Risk | Google's spam policy covers hidden text and keyword lists. A penalty would hit every search the site targets *(I)* | R1, R2 · `report.md` §5–6, `html/*.html` | Turn off the script's hidden "nlp", "missing keywords" and "inlinks" modules. Confirm in the HTML that no `display:none` keyword blocks remain | Small | ✓ |
| 4 | The detox pages don't say who can pay. `/phoenix-detox/` names no insurance in its content *(M)*. License numbers appear on 1 page of 25 *(M)*. No first phone screen mentions insurance *(M)* | Chosen | Families checking "do they take AHCCCS / my plan?" find it only in the menu, and may call a center that answers it *(I)*. The winners don't show it either *(M)*, so it's an edge left unused | C1, C2 · `report.md` §4, `capture.json` | Add one line above the fold on every detox page: "AHCCCS and most private plans accepted · AZ license BH8159". Add the 4.6★ / 114 reviews line beside the call button | Small | ✓ |
| 5 | AI answers rarely name Purpose. Gemini names it (via Maps); Claude and Google AI Mode don't; ChatGPT names no one *(M, 1 run each)*. The sources they cite (Psychology Today, FindTreatment.gov, an IHS list) show Purpose under Scottsdale/"Rehab" or weren't checked *(M)* | Found · AI | People asking an assistant for "the best detox in Phoenix" get a list without Purpose *(I)* | F4, F6 · `ai_answers.md` | Check and correct the listings the answers cite: a Phoenix detox entry on Psychology Today and FindTreatment.gov with the license and AHCCCS facts. Fix #1 so web-searching assistants find a Phoenix detox page | Medium | |

## With Search Console and call tracking access

- Search Console, Performance → "alcohol detox phoenix" and "phoenix detox": which pages get impressions. This confirms #1 and shows which page to keep.
- Search Console, Manual actions and Security: whether the hidden text in #3 has already been flagged.
- Call tracking by landing page and device: phone calls from the Business Profile page before and after the chat bubble fix (#2). This gives calls lost per problem instead of "likely".
- Business Profile Insights: calls and website clicks, to size the map pack's share against organic.

## Limitations

- Google positions come from one hand capture of one search (not an in-market phone); the other 6 target searches and the `site:` check weren't recorded.
- AI answers are one run per assistant, Perplexity wasn't run, and FindTreatment.gov and the IHS list weren't checked.
- Mobile speed wasn't measured (no PageSpeed key). The chat overlap rests on one capture run at one phone size (390×844).
