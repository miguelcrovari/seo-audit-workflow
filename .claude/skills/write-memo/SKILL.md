---
name: write-memo
description: Rank audit findings by how much they likely cost the business in calls (and admissions), and write the one-page memo with the top five. Use after the audit workflow's findings stage.
---

# Rank and write the memo

## Rank by likely cost in calls, not traffic

Score each problem on two scales and multiply:

| Score | Impact on calls (and admissions) | Confidence |
|---|---|---|
| 3 | Hits the searches the site itself targets most, or every visitor at the call step on its main landing pages, or the whole site | Measured on more than one source or capture |
| 2 | Hits one stage for some searches or some pages | Measured once; or the problem is measured and its effect inferred |
| 1 | Small or indirect | Inferred |

**Rank = impact × confidence.** Ties: the earlier stage wins (found → chosen → called): a searcher who never finds the site can't be won later. Effort is shown, not ranked on.

## Rules for the top 5

- Five **different** root causes. Merge findings that share one.
- **At least one about AI answers** (ChatGPT, Google AI Overviews / AI Mode, Perplexity). If none scores into the five, the best AI problem takes #5.
- No number of lost calls without data to derive it. Say "likely" and name the path: which searchers, at which step.

## Writing

**One page.** If it runs over, cut words, not problems.

- Short sentences. One idea per cell. No stacked hedges.
- Lead each problem with what is wrong, in plain words; evidence goes in its own column.
- Labels after the claim they qualify: *(M)* measured, *(D)* derived, *(I)* inferred. Label every claim in the problem and "why" cells; nothing else.
- Name files and check IDs; don't restate what they say.
- No internal process notes (scoring rules, how the run went). Those belong in the run summary, not the memo.

## Format (`reports/<run>/memo.md`)

1. **Title and one-line summary** (max 2 sentences): the business, what it targets, the headline gap.
2. **The five** (table): # · Problem · Stage · Why it costs calls · Evidence (check ID + file) · Fix · Effort · Quick win (✓ or blank).
3. **With Search Console and call tracking access** (max 4 bullets): what to check first, and what it would add (calls lost per problem instead of "likely"; before/after reads).
4. **Limitations** (max 3 bullets, one line each): what the run couldn't see, and which findings rest on a single capture or AI run.
