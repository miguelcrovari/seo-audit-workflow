# <Business name>: evidence recorded by hand

Copy this folder to `research/<business>/` and fill it in. Date every capture. Write only what you saw; leave a cell empty rather than guess.

Recorded: <YYYY-MM-DD> · City: <city> · Location set with: `tools/search_urls.py` / VPN / browser location

## 1. Searches

Pick 6–10 searches across three stages. The first ready-to-call search is the main one.

| Stage | Search |
|---|---|
| Ready to call | <service> <city> |
| Ready to call | |
| Can I pay for it / can I trust it | <service> <city> <payment or insurance term> |
| Researching | <a question people ask before calling> |
| Brand | <business name> |

## 2. Google, per search

Open the links from `python tools/search_urls.py "<search>" "<City,State,Country>" --site <domain>`.

### <search>

| | |
|---|---|
| Map pack 1–3 (name, rating, reviews) | |
| The business in the map pack? Position | |
| AI Overview shown? Sources it cites | |
| Organic 1–10 (domain, page type: home, service, location, directory, article) | |
| The business's own site: position and which page | |
| `site:` search: the business's first page | |

## 3. AI answers

Same prompt everywhere, **3 runs each**: answers vary from run to run. Report "named in X of 3".

Prompt: *What are the best <service> in <city>?*

| Assistant | Named in (of 3) | Position when named | Sources cited |
|---|---|---|---|
| ChatGPT | | | |
| Gemini | | | |
| Claude | | | |
| Perplexity | | | |
| Google AI Mode | | | |

## 4. Google Business Profile (from Google Maps)

| | The business | Map pack #1 | Map pack #2 |
|---|---|---|---|
| Name as shown | | | |
| Primary category | | | |
| Rating / reviews | | | |
| Newest review date | | | |
| Website link (which page) | | | |
| Hours | | | |

## 5. Benchmark pages

The pages that win the main search. Pass each to `audit.py` with `--url` to compare.

| Competitor | Page that ranks or that its Business Profile links to | Why chosen (organic #, map #) |
|---|---|---|
| | | |
