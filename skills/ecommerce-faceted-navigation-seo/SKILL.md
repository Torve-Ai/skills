---
name: ecommerce-faceted-navigation-seo
description: Control faceted navigation crawl and indexation for ecommerce category pages: filter URL rules, canonicals, noindex patterns and internal linking. Use when filters explode crawl budget, duplicate category pages, or bury products behind parameter URLs.
---

# Ecommerce Faceted Navigation SEO

Filters are for shoppers, not for Google. Let users combine everything; let crawlers index only what earns it.

## Scope and Inputs

- Platform and URL parameter patterns for filters, sorting and pagination.
- Category tree, top landing pages, Search Console coverage data.
- Which filter combinations have real search demand (e.g. brand + category).

## Workflow

1. **URL inventory.** Sample filter/sort/pagination URLs from logs or crawl; classify by pattern and count. Find the explosion sources.
2. **Demand-based allowlist.** Only filter combinations with proven demand become indexable landing pages with unique copy; everything else is canonicalised or noindexed.
3. **Canonical and robots rules.** Multi-filter and sort URLs canonical to the clean category; block crawl traps (session ids, infinite combinations) without blocking needed assets.
4. **Internal linking.** Link allowlisted facet pages from category copy and related links; keep non-allowlisted filters as user-only controls, ideally not crawlable links.
5. **Pagination.** Self-canonical paginated pages, crawlable next/prev links, products reachable within a few clicks.
6. **Monitor coverage.** Track indexed page count and crawl stats monthly; new filter types must pass the allowlist test before launch.

## Quality Checks / Verification

- Indexed URLs match the allowlist plus core pages, no parameter bloat.
- Allowlisted facet pages have unique titles and intro copy.
- Shoppers can still combine any filters without SEO side effects.
- Crawl budget shifts toward product and category pages.

## Common Pitfalls

- Noindexing everything including demand-proven facet pages.
- Robots-blocking URLs that carry canonicals Google needs to see.
- Letting sort orders create duplicate indexable pages.

## Expected Output

A facet URL rulebook: allowlist, canonical/noindex patterns, linking plan and monitoring checks.

*Informed by ecommerce technical SEO practice (Dec 2026); written originally.*
