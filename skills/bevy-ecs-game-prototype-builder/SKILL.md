---
name: bevy-ecs-game-prototype-builder
description: Prototype a 2D/3D game in Bevy (Rust ECS): plugins, components, systems, asset loading and a playable loop fast. Use when a Rust game prototype must prove fun before polish.
---

# Bevy ECS Game Prototype Builder

## When to use

A game idea should be tested in Bevy's ECS style.

## Inputs to gather first

Concept, view/platform, Rust experience, art/audio assets available.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Scaffold the Bevy app with plugin structure: input, gameplay, rendering, UI separated.
2. Model entities/components first; write systems as small queries with clear ordering.
3. Grey-box the core loop with shapes; add real assets only after it plays well.
4. Add debug overlay (FPS, entity count, state) and hot-reloadable tuning values.
5. Package a runnable build and a controls/readme note for playtesters.

## Verification checklist

- [ ] Fresh clone builds and runs.
- [ ] Core loop playable start to finish.
- [ ] Systems stay decoupled via components/events.

## Pitfalls and guardrails

- ECS purity is not the goal; a fun loop is.
- Watch compile times; split crates if iteration crawls.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending Bevy ECS gamedev skills, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
