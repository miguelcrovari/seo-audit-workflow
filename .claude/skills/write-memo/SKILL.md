---
name: write-memo
description: Rank audit findings by how much they likely cost the business in calls (and admissions), and write the one-page memo with the top five. Use after audit-site's findings stage.
---

# Rank and write the memo

## Rank by likely cost in calls, not traffic

Score each problem on two scales and multiply:

| Score | Impact on calls (and admissions) | Confidence |
|---|---|---|
| 3 | Hits the searches the site itself targets most, or every visitor at the call step on its main landing pages, or the whole site | Measured on more than one source or capture |
| 2 | Hits one stage for some searches or some pages | Measured once; or the problem is measured and its effect inferred |
| 1 | Small or indirect | Inferred |

**Rank = impact × confidence.** Ties: the earlier stage wins (found → chosen → called), because a searcher who never finds the site can't be won later.

Effort (hours, days, weeks) is shown, not ranked on: the brief is cost, not ease. High-rank, low-effort items are quick wins.

## Rules for the top 5

- Five **different** root causes. Merge findings that share one.
- **At least one about AI answers** (ChatGPT, Google AI Overviews / AI Mode, Perplexity). If none ranks into the top 5 on score, take the highest-scoring AI problem as #5 and say so.
- Never state a number of lost calls without data to derive it from. Say "likely" and explain the path: which searchers, at which step.

## Memo format (`reports/<run>/memo.md`, one page)

1. **Summary.** One paragraph: the business, the searches it targets, the date, how the data was collected.
2. **The five.** A table: rank, problem, stage, why it costs calls and admissions, evidence (check ID + file), label, fix, effort.
3. **Quick wins.** From the five.
4. **With Search Console and call tracking access.** What to check first and the analysis it would add: which queries and pages bring the calls, whether the problems above show in clicks and calls, calls by landing page and from the Business Profile, and the firewall logs for AI crawlers.
5. **Limitations.** What this outside-in run couldn't see or measure, and which findings rest on a single capture or a single AI run.
