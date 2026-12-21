---
name: technical-seo-schema-audit
description: Audit a website's technical SEO and structured data — crawlability, indexation, canonicals, sitemaps, schema validity, and internal linking — with prioritised fixes. Use when rankings drop, pages will not index, or before a site migration or relaunch.
---

# Technical SEO and Schema Audit

Find the technical reasons search engines cannot crawl, index, or understand
a site, and order the fixes by impact so the owner fixes causes, not symptoms.

## Scope and Inputs

- Site URL, platform/CMS, and whether a migration or redesign happened recently.
- Search Console access or exports if available; otherwise public checks only.
- The 5–10 pages that matter most commercially.
- Confirm you are auditing the user's own or an authorised site.

## Workflow

1. **Crawl access.** Read robots.txt and test key URLs against it. Check for
   accidental disallows, staging rules left live, and blocked CSS/JS assets.
2. **Indexation.** Compare sitemap URLs against indexed pages. Look for
   noindex tags, canonical chains, soft 404s, and parameter duplicates.
3. **Canonicals and redirects.** Verify self-referencing canonicals on key
   pages, one-hop redirects, HTTPS consistency, and www/non-www unification.
4. **Sitemap hygiene.** Sitemap contains only canonical, indexable, 200-status
   URLs, updates automatically, and is referenced from robots.txt.
5. **Structured data.** Inventory schema types per template. Validate
   required properties, check markup matches visible content, and flag
   spammy or ineligible markup (fake reviews, hidden FAQ content).
6. **Internal linking.** Find orphan pages, over-deep important pages
   (more than 3 clicks), and anchor text that says nothing ("click here").
7. **Mobile and rendering.** Confirm content renders without interaction,
   viewport is set, and tap targets and font sizes pass basic mobile checks.
8. **Prioritise.** Group findings: indexation blockers first, then canonical/
   duplicate waste, then schema and linking improvements. Estimate effort.

## Quality Checks / Verification

- Every finding cites a URL and the exact tag, header, or rule observed.
- Schema claims come from page source, validated against schema.org rules.
- Distinguish confirmed errors from warnings and from opinions.
- Re-check instructions are given for each fix (what to view after deploy).

## Common Pitfalls

- Recommending schema for content not visible on the page.
- Treating every Search Console warning as equally urgent.
- Auditing only the homepage when templates generate the real problems.
- Suggesting redirects that create chains or loops.

## Expected Output

A prioritised report: blockers, major issues, and improvements, each with
evidence URLs, the exact fix, expected effect, and how to verify it.

*Original skill written for this catalogue, informed by trending SEO audit practice.*
