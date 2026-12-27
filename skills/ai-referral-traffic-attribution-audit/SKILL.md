---
name: ai-referral-traffic-attribution-audit
description: Measure and attribute traffic arriving from AI assistants in analytics, separating ChatGPT, Gemini, Perplexity and other referrers, and connect it to conversions. Use when leadership asks what AI search is worth.
---

# AI Referral Traffic Attribution Audit

## When to use

Analytics shows growing AI referrals, or AI visibility work needs a revenue line.

## Inputs to gather first

GA4 or equivalent access, conversion definitions, and the date range to compare.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Identify AI referrers by hostname and UTM patterns; build a clean channel grouping and document it.
2. Compare AI-referred sessions with organic search on engagement, conversion rate and revenue per session.
3. Find the landing pages AI engines send people to and check those pages answer the likely question fast.
4. Fix attribution gaps: stripped referrers, cross-domain breaks, and untagged campaigns that masquerade as AI traffic.
5. Report monthly with the same definitions so trends are real, not reclassification.

## Verification checklist

- [ ] Channel definitions written down and unchanged between reports.
- [ ] Bot and self-referral traffic excluded.
- [ ] Numbers reconciled against raw referrer reports.

## Pitfalls and guardrails

- Small samples swing wildly; show session counts beside rates.
- Do not claim AI caused revenue that last-click cannot support.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending SEO skills covering AI referral checks with Search Console and GA4. Written originally for the Torve AI catalog; no third-party skill text copied.
