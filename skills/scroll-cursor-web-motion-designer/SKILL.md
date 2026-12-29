---
name: scroll-cursor-web-motion-designer
description: Design scroll- and cursor-driven web animation: magnetic buttons, cursor trails, parallax cards and reveal choreography with restraint. Use to add delight to marketing sites without hurting usability.
---

# Scroll and Cursor Web Motion Designer

## When to use

A site feels static but heavy animation would hurt conversion.

## Inputs to gather first

Page type, brand motion character, performance budget, accessibility needs.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Choose 2-3 motion moments maximum; everything else stays calm.
2. Implement with transform/opacity, requestAnimationFrame throttling and passive listeners.
3. Add cursor effects only on fine-pointer devices; touch devices get scroll reveals instead.
4. Respect prefers-reduced-motion and provide a no-motion state that loses nothing.
5. Measure INP/LCP before and after; remove effects that cost more than they delight.

## Verification checklist

- [ ] No motion blocks reading or clicking.
- [ ] Reduced-motion users get a complete page.
- [ ] Performance metrics stay within budget.

## Pitfalls and guardrails

- Cursor gimmicks on checkout/forms are banned.
- Never animate layout properties in scroll handlers.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending oil-motion scroll/cursor animation skills, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
