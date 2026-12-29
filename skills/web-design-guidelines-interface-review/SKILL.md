---
name: web-design-guidelines-interface-review
description: Review interface code against web design guidelines: semantics, focus states, touch targets, forms, motion and typography details most generators miss. Use as a polish pass before launch.
---

# Web Design Guidelines Interface Review

## When to use

A UI works but feels unfinished in the details.

## Inputs to gather first

App/page URLs or code, design system if any, target devices.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Check semantics and heading order; interactive elements are real buttons/links.
2. Audit focus visibility, target sizes, hover/active states and disabled clarity.
3. Forms: labels, autocomplete, input types, error placement and recovery.
4. Typography: measure, line-height, tabular numbers, text wrapping and truncation.
5. Report issues grouped by severity with file/line and the guideline each violates.

## Verification checklist

- [ ] Critical flows pass keyboard and touch checks.
- [ ] Findings cite guideline and location.
- [ ] Fixes verified in a real browser, not just code.

## Pitfalls and guardrails

- Guidelines serve users, not the other way round; note justified exceptions.
- Do not redesign during a guidelines pass without agreement.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending web-design-guidelines review skills, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
