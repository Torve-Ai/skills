---
name: schema-markup-rich-result-builder
description: Add structured data that earns rich results: choose schema types per page, generate valid JSON-LD from real page content, validate and monitor. Use for product, FAQ, recipe, event, review and local-business pages.
---

# Schema Markup Rich Result Builder

## When to use

Pages qualify for rich results but lack valid structured data.

## Inputs to gather first

Page URLs/templates, CMS access, and the real data (prices, ratings, dates) shown on each page.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Map each template to schema types it genuinely qualifies for; skip types the content does not support.
2. Generate JSON-LD from the same data source that renders the page, so markup never drifts from visible content.
3. Validate with Google's Rich Results Test and schema validator on staging examples.
4. Deploy, then monitor Search Console enhancement reports for errors and eligibility.
5. Review quarterly: prices, availability and ratings in markup still match the page.

## Verification checklist

- [ ] Markup values match visible page content exactly.
- [ ] Rich Results Test passes on sampled templates.
- [ ] Enhancement report shows no new errors after deploy.

## Pitfalls and guardrails

- Never mark up fake reviews, prices or FAQs not on the page — that risks manual action.
- Do not add schema for content hidden from users.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

SEO implementation practice; schema skills in trending SEO packs, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
