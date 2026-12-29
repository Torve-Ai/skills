---
name: brainstorming-to-implementation-plan-gate
description: Run a disciplined brainstorm-to-plan gate: explore options, write the spec, get approval, then implement in reviewed steps. Use when agents sprint off and build the wrong thing.
---

# Brainstorming to Implementation Plan Gate

## When to use

Work is significant enough that building wrong costs more than planning.

## Inputs to gather first

Goal, constraints, existing code/context, decision maker.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Brainstorm approaches with trade-offs; recommend one and say why.
2. Write a short spec: scope, non-goals, interfaces, risks, test plan.
3. Get explicit approval on the spec before code; record decisions.
4. Implement in small steps, each verified (tests/build) before the next.
5. Close with a summary mapping spec items to what shipped and what changed.

## Verification checklist

- [ ] No code before spec approval.
- [ ] Each step verified before proceeding.
- [ ] Deviations from spec are explicit.

## Pitfalls and guardrails

- Planning is not procrastination; timebox it to the risk.
- Do not brainstorm trivia that cannot change the outcome.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending Superpowers brainstorming/planning skills, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
