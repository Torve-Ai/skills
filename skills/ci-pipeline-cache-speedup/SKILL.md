---
name: ci-pipeline-cache-speedup
description: Speed up CI pipelines with caching and parallelism: dependency caches, build artefacts, test sharding and flaky-test isolation. Use when CI time blocks merges or runner costs keep climbing.
---

# CI Pipeline Cache Speedup

CI speed is developer attention. Cache the repeatable, parallelise the independent, and measure before and after.

## Scope and Inputs

- Pipeline definition, average duration by job/step, runner type and cost.
- Dependency managers and build tools in use.
- Flaky test history and merge-queue setup, if any.

## Workflow

1. **Profile first.** Rank steps by time across recent runs; optimise the top two, not the most annoying-looking one.
2. **Dependency caching.** Cache keyed on lockfiles with restore-keys fallbacks; verify cache hit rate and that stale caches cannot poison builds.
3. **Build artefact reuse.** Compile once, share artefacts across test/package jobs instead of rebuilding per job.
4. **Parallelise and shard.** Split test suites by historical duration, run independent jobs concurrently, cap parallelism where runners contend.
5. **Skip smartly.** Path filters and affected-only test selection with a nightly full run as the safety net.
6. **Flake management.** Quarantine flaky tests with owners and expiry; retries hide flakes and multiply cost if unmeasured.
7. **Guardrails.** Track p50/p95 duration and cost per run on a dashboard; alert on regressions.

## Quality Checks / Verification

- Top time sinks measured before and after changes.
- Cache hit rate visible; cache keys include lockfile hashes.
- Test sharding balances by duration, not file count.
- Flaky tests quarantined with owners, not silently retried.

## Common Pitfalls

- Caching node_modules without lockfile in the key.
- Parallelising until runners thrash and everything slows.
- Path filters that skip tests for shared-code changes.

## Expected Output

A CI speedup report with profile, cache/shard changes and duration/cost before-after.

*Informed by DevOps performance practice (Dec 2026); written originally.*
