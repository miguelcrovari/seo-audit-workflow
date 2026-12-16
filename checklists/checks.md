# Checks

Grouped by where a call is lost: **Found** (does the searcher see the business?), **Chosen** (does the page answer what they need before calling?), **Called** (can they call or ask easily?), plus **Risk** (things that can sink the whole site). Each check: how it's measured, what counts as a problem, and its source (`docs/sources.md`).

| ID | Stage | Check | Measured by | Problem when | Source |
|---|---|---|---|---|---|
| F1 | Found | The site's own page shows up for the searches the **site itself targets** (read its titles and H1s first) | `serp.md` (or `evidence.md` by hand); `audit.py` §3 | Its target search doesn't show the site in the top 20, or a directory page about it outranks it | S11, S12, S3 |
| F2 | Found | One page per search: no competing pages for the same service + city | `audit.py` §3 | 2+ pages with service and city in title, H1 or URL | S1 (doorway), S3 |
| F3 | Found | The Business Profile name and category match the page it links to | `serp.md` map pack website link + `audit.py` page H1 | Profile says one service, landing page's H1 says another | S2 (relevance) |
| F4 | Found · AI | The business is named in AI answers for the main search | `ai_answers.md` (Gemini) + `evidence.md` (ChatGPT, Perplexity, Claude, AI Mode), 3 runs each | Named in fewer than half the runs, or not at all, on 2+ assistants | S11, S13 |
| F5 | Found · AI | AI search crawlers are allowed in robots.txt | `audit.py` §1 | OAI-SearchBot, Claude-SearchBot, PerplexityBot or Googlebot blocked | S3, S4, S5, S6 |
| F6 | Found · AI | The sources AI answers and AI Overviews cite (directories, authority lists) include the business | `serp.md` AI Overview sources, `ai_answers.md`, `evidence.md`; then check each source | Absent from the directories the answers cite | S11, S12 |
| C1 | Chosen | Payment facts (public and private insurance) are in the **content** of the pages searchers land on, not only in the menu | `audit.py` §4 | A landing page names no insurance in its own content | S10, S8 |
| C2 | Chosen | Trust facts in text: accreditation, state license numbers, real reviews | `audit.py` §4 | License numbers or accreditation only on one page, or only as image badges | S8 (YMYL), S10 |
| C3 | Chosen | The landing page's H1 matches the search's service and city | `audit.py` §5 | H1 names a different service or no city | S10 (message match) |
| K1 | Called | A call button on the first phone screen, not covered by anything | `capture.mjs` (tel links, fixed elements, overlaps) + phone screenshot | No visible call button on the first phone screen, or a chat bubble/banner covers it | S10 |
| K2 | Called | Forms ask only what's needed to call someone back (inspect only; never submit) | `capture.mjs` forms (rendered), `audit.py` forms (raw HTML), screenshots | Sensitive fields (date of birth, member ID) required before a first contact | S9 (by analogy), S10 |
| K3 | Called | Mobile speed (real users first, lab second) | PageSpeed Insights (free key) | Real-user Core Web Vitals marked "poor" by PageSpeed Insights | S14 |
| R1 | Risk | No text hidden from visitors that holds keywords | `audit.py` hidden_text_blocks | Hidden blocks that are keyword lists (not accordions or tabs) | S1 |
| R2 | Risk | No keyword stuffing: lists of keywords, cities or competitor names | `audit.py` hidden blocks, focus density | Keyword lists in content or hidden | S1 |
| R3 | Risk | Templated pages add something unique (city pages, "how long does X stay in your system") | `audit.py` §2 families + near-duplicates | Large families of pages built from one template | S1 (doorway, scaled content) |
| R4 | Risk | No repeated paragraphs within a page | `audit.py` duplicate_blocks | The same paragraph twice on one page | S8 |

## Known traps and guards

| Trap | Guard |
|---|---|
| Menus and footers repeat facts (insurance, accreditation) on every page | Facts are read from the page's own content; menu and footer mentions are reported separately |
| Hidden blocks hold keyword lists that a text reader takes as content | Hidden elements are removed from content and reported on their own (R1) |
| Forms loaded by JavaScript don't exist in the raw HTML | Forms are also read from the rendered page (`capture.mjs`) and screenshots |
| A call bar that isn't a phone link, or one covered by a chat bubble | Fixed-element and overlap check, plus the phone screenshot read by a person |
| Bot-check pages return HTTP 200 | Challenge detection in both tools; recorded, never worked around |
| Accordions and tabs look like hidden text | A person opens the page before calling it R1 |
| One AI answer is not a pattern | 3 runs per assistant, reported as "named in X of 3" |
| Faked crawler requests get blocked as fakes | Not used: robots.txt only; firewall behaviour needs the site's logs |
| API results can differ from a real phone in the city | `serp.md` is labelled as SerpApi data; spot-check one search by hand |
