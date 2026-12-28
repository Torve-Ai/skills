---
name: programmatic-seo-page-factory-audit
description: Audit programmatic SEO pages (location, comparison, template pages) for thin content, duplication, index bloat and cannibalisation, then decide keep, improve or prune. Use when thousands of template pages underperform.
---

# Programmatic SEO Page Factory Audit

## When to use

Template-generated pages are indexed but not ranking, or dragging site quality.

## Inputs to gather first

Site URL, page templates in scope, Search Console access, and the data source behind pages.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Inventory templates: count, indexation rate, impressions/clicks per template, not per page.
2. Sample pages per template for uniqueness: does the data make each page genuinely useful?
3. Check cannibalisation where templates target the same query; map one owner query per page.
4. Decide per template: enrich with unique data/sections, consolidate, noindex or remove — with redirect plan.
5. Re-measure after one crawl cycle; report indexation and clicks per template.

## Verification checklist

- [ ] Decisions made per template with data, not page-by-page vibes.
- [ ] Pruned URLs redirect or return clean 410s.
- [ ] Kept templates gain a unique-value element.

## Pitfalls and guardrails

- Do not generate doorway pages with swapped city names only.
- Bulk changes need a rollback plan before deployment.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Trending open-seo skill packs, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
