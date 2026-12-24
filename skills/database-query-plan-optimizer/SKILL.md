---
name: database-query-plan-optimizer
description: Optimise slow database queries from execution plans: index design, join and scan analysis, statistics, and safe rollout of changes. Use when a query or report is slow in production and guessing indexes has not helped. For systems you operate.
---

# Database Query Plan Optimizer

The plan is the database telling you what it actually does. Optimise that, not the query you imagine.

## Scope and Inputs

- Slow query, schema, row counts and the database engine/version.
- EXPLAIN (ANALYZE) output from a representative environment.
- Write load on involved tables; index budget and maintenance windows.

## Workflow

1. **Reproduce with real scale.** Plans on tiny dev data lie; use production-like volume or anonymised snapshots, and record baseline timing.
2. **Read the plan.** Find seq scans on big tables, nested loops with huge row estimates, sorts spilling to disk, and estimate-vs-actual gaps pointing at stale statistics.
3. **Index design.** Composite indexes matching filter+join+order, covering indexes for hot paths, partial indexes for skewed predicates; check write amplification.
4. **Query rewrite.** Sargable predicates (no functions on indexed columns), avoid SELECT *, push filters early, reconsider OR and IN-list shapes.
5. **Statistics and settings.** Refresh stats, check autovacuum/analyze health, and only then consider planner settings with evidence.
6. **Safe rollout.** Create indexes concurrently where supported, monitor plan flip and latency, keep the drop script ready.

## Quality Checks / Verification

- Baseline and after timings measured at realistic scale.
- Plan shows index usage with sane row estimates.
- Write overhead of new indexes is acknowledged and monitored.
- Rollback (drop index) is prepared before rollout.

## Common Pitfalls

- Adding an index per column and hoping.
- Optimising on 100-row dev tables.
- Functions on indexed columns silently disabling indexes.

## Expected Output

An optimisation report: plan analysis, index/rewrite changes, before/after timings and rollout steps.

*Informed by database performance practice (Dec 2026); written originally.*
