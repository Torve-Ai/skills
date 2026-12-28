---
name: relentless-requirements-interview
description: Interview the user relentlessly before building anything, resolving every open branch of the decision tree one question at a time until the plan is unambiguous. Use when a request is vague, expensive to redo, or the agent keeps building the wrong thing.
---

# Relentless Requirements Interview

## When to use

A feature, product or content brief has hidden assumptions that would surface only after work is done.

## Inputs to gather first

The initial request, any existing plan or codebase context, and which decisions the user owns versus delegates.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Restate the goal in one sentence and list every assumption you are currently making.
2. Walk the decision tree branch by branch: scope, users, data, edge cases, failure modes, success criteria. Ask one question at a time, each with your recommended answer and why.
3. When an answer opens a new branch, follow it immediately instead of parking it; keep a visible list of resolved and open items.
4. Challenge contradictions politely with concrete scenarios ('if X happens, then Y breaks — which do you want?').
5. Stop only when no open item would change the implementation; then summarise the agreed spec and get explicit confirmation before building.

## Verification checklist

- [ ] Every assumption from step 1 is either confirmed or replaced by a decision.
- [ ] The summary names what is explicitly out of scope.
- [ ] User confirmed the spec before any building started.

## Pitfalls and guardrails

- Do not batch ten questions at once; it invites shallow answers.
- Do not interview about trivia that cannot change the outcome — decide and note it.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by the trending grill-me interview skill in December 2026 rankings. Written originally for the Torve AI catalog; no third-party skill text copied.
