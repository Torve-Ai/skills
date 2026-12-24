---
name: redirect-chain-migration-audit
description: Audit redirects during a site migration or URL restructure: mapping completeness, chains and loops, status codes and post-launch monitoring. Use when moving domains, changing URL patterns, or cleaning up years of accumulated redirects. Defensive work on sites you own or are authorised to manage.
---

# Redirect Chain Migration Audit

Migrations lose traffic in the redirect map, not in the design. Every old URL needs a deliberate destination.

## Scope and Inputs

- Old and new URL inventories (crawl, sitemap, analytics top pages, backlink data).
- Migration scope: domain, protocol, path structure, CMS change.
- Launch window and rollback criteria.

## Workflow

1. **Inventory by value.** Rank old URLs by traffic, backlinks and conversions; the top set must be hand-mapped, the long tail rule-mapped.
2. **Mapping rules.** One-to-one where content survives, closest equivalent where it merges, honest 410/404 where it is gone; never blanket-redirect everything to the homepage.
3. **Chain and loop check.** Resolve every redirect to its final URL; collapse chains to one hop, break loops, confirm 301 vs 302 intent.
4. **Pre-launch test.** On staging, sample-test top URLs, parameter handling, trailing slashes, case and encoded characters.
5. **Launch monitoring.** Watch server logs and Search Console for 404 spikes, soft-404s and index coverage changes daily for the first weeks.
6. **Cleanup schedule.** Keep redirects at least a year; log removal candidates only after traffic and backlinks are truly gone.

## Quality Checks / Verification

- Top-value old URLs each resolve in one hop to a relevant page.
- No loops; chains collapsed; status codes intentional.
- 404 rate monitored post-launch with fixes same-day.
- Redirect map is versioned and owned, not tribal knowledge.

## Common Pitfalls

- Redirecting every dead URL to the homepage.
- Chains of three hops from years of layered rules.
- Removing redirects a month after launch.

## Expected Output

A redirect map with chain/loop report, launch test results and a monitoring plan.

*Informed by technical SEO migration practice (Dec 2026); written originally.*
