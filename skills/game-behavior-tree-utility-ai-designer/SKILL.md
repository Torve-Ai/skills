---
name: game-behavior-tree-utility-ai-designer
description: Design enemy/NPC AI with behavior trees and utility scoring: perception, decisions, difficulty knobs and debug visualisation. Use when game AI feels dumb or unfair.
---

# Game Behavior Tree and Utility AI Designer

## When to use

NPC behaviour needs to be believable, tunable and debuggable.

## Inputs to gather first

Game genre, NPC roles, player abilities, engine, difficulty goals.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. List behaviours per role with triggers, priorities and interrupt rules.
2. Build the tree: selectors, sequences, conditions; keep leaves small and testable.
3. Add utility scoring where choices compete (attack/heal/flee) with visible weights.
4. Instrument a debug view showing current node and scores during playtests.
5. Tune difficulty with reaction time and accuracy knobs, not just health/damage.

## Verification checklist

- [ ] Designers can read the tree without code help.
- [ ] Debug view explains any NPC decision.
- [ ] Difficulty changes feel fair in playtests.

## Pitfalls and guardrails

- AI that reads hidden player input feels like cheating.
- Cap per-frame AI cost for crowds.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending awesome-gamedev-agent-skills, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
