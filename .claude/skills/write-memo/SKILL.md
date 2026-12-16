---
name: write-memo
description: Rank verified audit findings by how much they likely cost the business in calls (and admissions), and write the one-page memo with the top five. Use after audit-site's verify step.
---

# Rank and write the memo

## Rank by likely cost in calls, not traffic

Score each verified problem on two scales and multiply:

| Score | Impact on calls (and admissions) | Confidence |
|---|---|---|
| 3 | Hits the searches the site itself targets most, or every visitor at the call step on its main landing pages, or the whole site | Measured and confirmed by a person |
| 2 | Hits one stage for some searches or some pages | Measured, not yet confirmed; or the problem is measured and its effect inferred |
| 1 | Small or indirect | Inferred |

**Rank = impact × confidence.** Ties: the earlier stage wins (found → chosen → called), because a searcher who never finds the site can't be won later.

Effort (1 = hours, 2 = days, 3 = weeks) is shown, not ranked on: the brief is cost, not ease. Low-effort, high-rank items are flagged as quick wins.

## Rules for the top 5

- Five **different** root causes. Merge findings that share one.
- **At least one about AI answers** (ChatGPT, Google AI Overviews / AI Mode, Perplexity). If none ranks into the top 5 on score, take the highest-scoring AI problem as #5 and say so.
- Never state a number of lost calls without data to derive it from. Without Search Console or call tracking, say "likely" and explain the path: which searchers, at which step.

## Memo format (`reports/<run>/memo.md`, one page)

1. One paragraph: the business, the searches it targets, the date, what was and wasn't measured.
2. A table of the five: rank, problem, stage, why it costs calls and admissions, evidence (check ID + file), label, the fix, effort.
3. Quick wins (from the five).
4. Data gaps: what wasn't checked, and what access (Search Console, call tracking, firewall logs) would confirm first.
5. Dismissed in verification: one line each, why.
