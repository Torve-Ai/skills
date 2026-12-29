---
name: keyboard-screenreader-flow-fixer
description: Fix keyboard and screen-reader flows in your own web app: focus order, visible focus, labels, live regions and modal trapping, tested end to end. Use when accessibility audits list issues but flows still fail.
---

# Keyboard and Screen Reader Flow Fixer

## When to use

Keyboard/screen-reader users cannot complete key tasks.

## Inputs to gather first

App URL/build, critical flows, assistive tech available for testing.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Walk each critical flow keyboard-only; note focus loss, traps and invisible focus.
2. Check names/roles/states of interactive elements; fix labels before adding ARIA.
3. Add live regions for async results; ensure modals trap and return focus correctly.
4. Test with a screen reader on the top flow; record what is announced vs expected.
5. Add automated checks (axe or similar) to CI for regressions, knowing they catch only part.

## Verification checklist

- [ ] Critical flows completable keyboard-only.
- [ ] Focus always visible and logical.
- [ ] Screen reader announces results and errors.

## Pitfalls and guardrails

- No ARIA is better than wrong ARIA.
- Do not remove focus outlines for aesthetics.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending accessibility agent skills, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
