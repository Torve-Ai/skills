---
name: unity-unreal-game-agent-kit-planner
description: Plan and scaffold a game project with agent skills for Unity or Unreal: project structure, core loop prototype, input, save system, build pipeline and playtest loop. Use when starting an indie game with an AI coding agent.
---

# Unity Unreal Game Agent Kit Planner

## When to use

A game idea must become a playable prototype in the right engine.

## Inputs to gather first

Game concept, target platform, team size, art style and engine preference if any.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Choose engine by platform, licensing and team skills; record the decision and its trade-offs.
2. Scaffold: folder conventions, naming, version control with large-file handling, and a build that runs on day one.
3. Prototype the core loop grey-boxed first; no menus, no polish until the loop is fun for 60 seconds.
4. Add input abstraction, save/load and a debug overlay early — they are painful to retrofit.
5. Playtest with 3-5 people, log where they got stuck, fix the top issue, repeat.

## Verification checklist

- [ ] A fresh clone builds and runs.
- [ ] Core loop playable start to finish, however ugly.
- [ ] Playtest log exists with dated findings.

## Pitfalls and guardrails

- Do not buy asset packs before the loop is proven.
- Watch engine licence/royalty terms for commercial release.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by the trending opengame game-dev agent kit in December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
