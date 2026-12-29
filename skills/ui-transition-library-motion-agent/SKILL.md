---
name: ui-transition-library-motion-agent
description: Pick and implement crafted UI transitions from a library mindset: page transitions, modal/menu motion, list reordering and shared-element moves with consistent easing. Use when an app's motion feels random.
---

# UI Transition Library Motion Agent

## When to use

Interface motion exists but every screen animates differently.

## Inputs to gather first

App stack, brand motion character, screens/flows in scope, performance constraints.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Define motion tokens: durations, easings, distances for enter/exit/emphasis.
2. Catalogue transitions by job (navigate, reveal, confirm, delete) and assign one pattern per job.
3. Implement with FLIP/shared-element techniques where layout changes; keep 60fps on low-end devices.
4. Add reduced-motion variants that fade instead of move.
5. Record before/after clips for the top 5 flows and get sign-off.

## Verification checklist

- [ ] Same job always uses same transition.
- [ ] No animation delays task completion noticeably.
- [ ] Reduced-motion path tested.

## Pitfalls and guardrails

- Motion must explain change, not decorate it.
- Avoid animating large blurred areas on low-end phones.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending transitions.dev UI-motion skills, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
