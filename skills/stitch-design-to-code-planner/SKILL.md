---
name: stitch-design-to-code-planner
description: Turn AI-generated UI designs (Stitch-style) into production code plans: extract tokens, components and states, then rebuild accessibly in your stack. Use when a design mockup must become a real app.
---

# Stitch Design to Code Planner

## When to use

A generated design looks good but is not production code.

## Inputs to gather first

Design export/screenshots, target stack, design system, required states/flows.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Extract design tokens and component inventory from the mockup; note inconsistencies.
2. Map each screen to routes, data needs and empty/loading/error states the mockup lacks.
3. Rebuild components semantically with real labels, focus and responsive behaviour.
4. Compare built UI vs mockup side by side at mobile and desktop sizes.
5. Document token/component decisions so future screens stay consistent.

## Verification checklist

- [ ] Built UI matches mockup intent at both sizes.
- [ ] Missing states designed, not improvised later.
- [ ] Components reusable beyond one screen.

## Pitfalls and guardrails

- Generated designs often fake data and ignore accessibility; fix both.
- Check asset/font licences from generated exports.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending google stitch-skills, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
