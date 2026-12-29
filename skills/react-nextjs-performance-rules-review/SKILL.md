---
name: react-nextjs-performance-rules-review
description: Review React/Next.js code for performance rules: waterfalls, bundle size, server/client boundaries, caching and image/font loading. Use when pages feel slow despite a fast backend.
---

# React Next.js Performance Rules Review

## When to use

A React/Next.js app has slow loads or janky interactions.

## Inputs to gather first

Repo, routes in scope, performance budgets, analytics/RUM data if any.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Measure first: bundle analysis, route timings, largest client components.
2. Hunt waterfalls: sequential awaits, client fetching that could be server-rendered.
3. Fix boundaries: move interactivity leaves down, keep data on the server, stream where useful.
4. Optimise images/fonts/scripts with framework primitives; set cache headers deliberately.
5. Re-measure and record before/after per route; add budget checks to CI.

## Verification checklist

- [ ] Before/after numbers per route.
- [ ] No new client JS without justification.
- [ ] Budgets enforced in CI.

## Pitfalls and guardrails

- Do not memoise everything; measure the hot path.
- Premature micro-optimisation obscures real wins.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending vercel-react-best-practices skills, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
