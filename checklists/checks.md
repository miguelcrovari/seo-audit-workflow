# Checks

Grouped by where a call is lost: **Found** (does the searcher see the business?), **Chosen** (does the page answer what they need before calling?), **Called** (can they call or ask easily?), plus **Risk** (things that can sink the whole site). Each check: how it's measured, what counts as a problem, and its source (`docs/sources.md`).

| ID | Stage | Check | Measured by | Problem when | Source |
|---|---|---|---|---|---|
| F1 | Found | The site's own page shows up for the searches the **site itself targets** (read its titles and H1s first) | manual: `evidence.md` §2; `audit.py` §3 | Its target search doesn't show the site in the top 20, or a directory page about it outranks it | S11, S3 |
| F2 | Found | One page per search: no competing pages for the same service + city | `audit.py` §3 | 2+ pages with service and city in title, H1 or URL | S1 (doorway), S3 |
| F3 | Found | The Business Profile name and category match the page it links to | manual: `evidence.md` §4 + `audit.py` page H1 | Profile says one service, landing page's H1 says another | S2 (relevance) |
| F4 | Found · AI | The business is named in AI answers for the main search | manual: `evidence.md` §3, 3 runs each | Named in fewer than half the runs, or not at all, on 2+ assistants | S11 |
| F5 | Found · AI | AI search crawlers are allowed in robots.txt | `audit.py` §1 | OAI-SearchBot, Claude-SearchBot, PerplexityBot or Googlebot blocked | S3, S4, S5, S6 |
| F6 | Found · AI | The sources AI answers cite (directories, authority lists) include the business | manual: `evidence.md` §3 sources, then check each | Absent from the directories the answers cite | S11 |
| C1 | Chosen | Payment facts (public and private insurance) are in the **content** of the pages searchers land on, not only in the menu | `audit.py` §4 | A landing page names no insurance in its own content | S10, S8 |
| C2 | Chosen | Trust facts in text: accreditation, state license numbers, real reviews | `audit.py` §4 | License numbers or accreditation only on one page, or only as image badges | S8 (YMYL), S10 |
| C3 | Chosen | The landing page's H1 matches the search's service and city | `audit.py` §5 | H1 names a different service or no city | S10 (message match) |
| K1 | Called | A call button on the first phone screen, not covered by anything | `tools/capture.mjs` (tel links, fixed elements, overlaps) + phone screenshot | No visible call button on the first phone screen, or a chat bubble/banner covers it | S10 |
| K2 | Called | Forms ask only what's needed to call someone back | `capture.mjs` forms (rendered), `audit.py` forms (raw HTML), screenshots | Sensitive fields (date of birth, member ID) required before a first contact | S9 (by analogy), S10 |
| K3 | Called | Mobile speed (real users first, lab second) | PageSpeed Insights (free key) | Real-user Core Web Vitals marked "poor" by PageSpeed Insights | Google Core Web Vitals (thresholds not yet checked into sources) |
| R1 | Risk | No text hidden from visitors that holds keywords | `audit.py` hidden_text_blocks | Hidden blocks that are keyword lists (not accordions or tabs) | S1 |
| R2 | Risk | No keyword stuffing: lists of keywords, cities or competitor names | `audit.py` hidden blocks, focus density | Keyword lists in content or hidden | S1 |
| R3 | Risk | Templated pages add something unique (city pages, "how long does X stay in your system") | `audit.py` §2 families + near-duplicates | Large families of pages built from one template | S1 (doorway, scaled content) |
| R4 | Risk | No repeated paragraphs within a page | `audit.py` duplicate_blocks | The same paragraph twice on one page | S8 |

## Known false positives: check every run

| Trap | Where it fooled us | Guard |
|---|---|---|
| Menus and footers repeat facts on every page | `audit.py` v1 counted AHCCCS from the insurance mega-menu | Facts read from the page's own content; menus reported separately |
| Hidden keyword blocks read as content | `audit.py` v1 counted a hidden `otto-nlp-module` keyword list | Hidden elements removed and reported (R1) |
| Forms loaded by JavaScript | `audit.py` found no forms where screenshots show the insurance form | Rendered capture (`capture.mjs`) + screenshots |
| Call bars that aren't phone links | `capture.mjs` v1 saw no call button on the first screen; the screenshot showed a bar covered by the chat bubble | Fixed-element and overlap check + a person reads the screenshot |
| Bot-check pages return HTTP 200 | Sitemap read failed silently in run 1; browser captures blocked after the first page | Challenge detection; record it; never work around it |
| Accordions and tabs look like hidden text | (not yet hit) | A person opens the page before calling it R1 |
| One AI answer is not a pattern | ChatGPT refused; one run each elsewhere | 3 runs per assistant, report "X of 3" |
| Faked crawler requests get blocked | Not used: refused by design | robots.txt only; firewall logs need access |
