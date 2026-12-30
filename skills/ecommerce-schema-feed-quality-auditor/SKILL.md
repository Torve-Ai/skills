---
name: ecommerce-schema-feed-quality-auditor
description: Audit product schema and merchant feeds for rich results and shopping ads: price/availability accuracy, identifiers, image quality and disapproval causes. Use when products do not show prices, stars or shopping listings correctly.
---

# Ecommerce Schema Feed Quality Auditor

## When to use

Product data should be accurate everywhere it appears.

## Inputs to gather first

Store platform, feed URL/export, schema output, merchant centre access or error list.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Compare page, schema and feed values for price, availability, shipping and returns.
2. Check required identifiers (GTIN/MPN/brand) and variant grouping.
3. Validate images: size, background, no promotional overlays where banned.
4. Fix disapproval root causes in the source data, not by hand-editing the feed.
5. Re-validate with rich-result testing and monitor feed diagnostics after fixes.

## Verification checklist

- [ ] Page, schema and feed agree on price and stock.
- [ ] No critical feed errors remain.
- [ ] Rich results validate without warnings that matter.

## Pitfalls and guardrails

- Stale prices in feeds cause disapprovals and distrust.
- Do not add review schema for reviews you do not have.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Ecommerce technical SEO practice. Written originally for the Torve AI catalog; no third-party skill text copied.
