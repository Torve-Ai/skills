---
name: hreflang-multilingual-seo-audit
description: Audit hreflang and multilingual site structure: return tags, language/region codes, canonical alignment, sitemaps and localised content quality. Use when a site serves multiple languages or countries and the wrong version ranks, or versions cannibalise each other.
---

# Hreflang Multilingual SEO Audit

Hreflang is a set of promises between pages. One missing return tag breaks the whole cluster.

## Scope and Inputs

- List of locales, URL patterns per language/region, default/x-default choice.
- Sitemap locations and whether hreflang lives in HTML, headers or sitemaps.
- Which pages are truly localised versus machine-translated placeholders.

## Workflow

1. **Cluster inventory.** Map each content cluster: every locale URL, its canonical, and its hreflang set. Clusters must be complete and reciprocal.
2. **Code validation.** Check ISO language and region codes are valid and consistent (en-GB vs en-gb, no invented codes), x-default points somewhere sensible.
3. **Canonical alignment.** Canonical of each locale page points to itself; hreflang never lists a URL that canonicalises elsewhere or returns non-200.
4. **Sitemap consistency.** Sitemap hreflang matches page-level tags; no locale missing from sitemaps; lastmod honest.
5. **Content localisation.** Titles, meta, currency, dates and examples actually localised; thin auto-translated locales flagged for improvement or removal.
6. **Wrong-version test.** Search from target regions (or use Search Console country data) to confirm the right version surfaces.

## Quality Checks / Verification

- Every cluster is reciprocal with self-referencing canonicals.
- No hreflang points to redirected, blocked or noindexed URLs.
- x-default exists and matches the intended fallback.
- Localised pages read as written for that market.

## Common Pitfalls

- Hreflang on the homepage only, forgotten on deep pages.
- Region codes used where language was meant, splitting clusters.
- Machine-translated locales indexed with no quality review.

## Expected Output

A cluster-by-cluster audit table, fix list ordered by traffic impact, and validation steps.

*Informed by international SEO practice (Dec 2026); written originally.*
