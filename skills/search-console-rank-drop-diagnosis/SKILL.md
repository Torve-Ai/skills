---
name: search-console-rank-drop-diagnosis
description: Diagnose a Google Search Console traffic or ranking drop: segment by page, query, country and device, separate demand changes from visibility losses, and produce a prioritised fix list. Use when organic clicks fall and the cause (algorithm update, technical break, seasonality, cannibalisation) is unclear.
---

# Search Console Rank Drop Diagnosis

A traffic drop is a symptom with at least six possible causes. Diagnose by
segmentation before touching anything; most "fixes" applied blind make it worse.

## Workflow
1. **Define the drop.** Compare equal periods (e.g. 28 days vs prior 28, and
   year-on-year). Note the exact start date; a cliff on one day suggests
   technical or update causes, a slope suggests demand or gradual decay.
2. **Segment.** Break clicks/impressions/CTR/position by: page (top losers),
   query (branded vs non-branded), country, device, search appearance. Find
   whether the loss is sitewide, one section, or a handful of pages/queries.
3. **Classify the cause.**
   - Impressions down, position stable: demand/seasonality or SERP feature loss.
   - Position down across many queries from one date: algorithm update or
     sitewide quality/technical change.
   - One section down: template, internal linking, or indexation change.
   - CTR down, position stable: title/snippet competition, AI overview or
     rich-result changes.
   - Pages vanished from index: robots, noindex, canonical or server errors.
4. **Corroborate.** Check index coverage, sitemap status, recent deploys,
   manual actions, and known update dates against the drop date.
5. **Fix list.** Prioritise by recoverable clicks: restore indexation first,
   then template/link regressions, then content refresh for decayed pages,
   then snippet/CTR work. State expected signal and review date per fix.

## Verification
- The segmented losses sum to the total drop (no unexplained remainder).
- Each claimed cause has a date or evidence, not just plausibility.
- Re-measure after one full crawl cycle before declaring recovery.

## Pitfalls
- Comparing a period containing holidays/weekends unevenly.
- Rewriting content when the cause was a robots.txt deploy.
- Chasing daily position noise; judge on 7/28-day aggregates.
