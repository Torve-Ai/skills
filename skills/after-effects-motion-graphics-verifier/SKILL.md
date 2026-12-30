---
name: after-effects-motion-graphics-verifier
description: Plan, build and verify After Effects motion graphics with an agent: composition structure, expressions, render checks and frame-accurate QA distilled from tutorial practice. Use when AE work must be repeatable and checked, not eyeballed once.
---

# After Effects Motion Graphics Verifier

## When to use

Motion graphics should be built systematically and verified frame by frame.

## Inputs to gather first

Brief, brand assets/fonts, comp size/fps, delivery codec, and any template or expression constraints.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Set comp settings, guides and naming before animating; collect assets and check font licences.
2. Build with precomps per scene, null controllers for repeated moves, and expressions only where they save real time.
3. Check easing, motion blur, text legibility at delivery size, and safe margins.
4. Render a draft, inspect first/middle/last frames plus loop point, fix aliasing and clipped layers.
5. Deliver project, rendered file and a render-settings note for reproducibility.

## Verification checklist

- [ ] No missing footage or unlicensed fonts.
- [ ] Text readable at final size, nothing clipped by safe margins.
- [ ] Render settings match the platform spec.

## Pitfalls and guardrails

- Expressions that reference renamed layers break silently; test after renames.
- Do not ship a draft render as final.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending After Effects tutorial skill sets, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
