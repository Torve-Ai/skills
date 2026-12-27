---
name: hd2d-walkable-town-map-builder
description: Turn a one-line idea into a walkable HD-2D town map by comparing layout options and building a 3D white-box model in Three.js or Godot. Use for indie game prototypes, RPG towns and interactive story maps.
---

# HD-2D Walkable Town Map Builder

## When to use

A game prototype needs a navigable town layout before art production starts.

## Inputs to gather first

Town theme, required buildings/landmarks, player entry point, and target engine.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Generate three layout options (grid, radial, river/road-led) as simple diagrams with landmark placement and walking distances.
2. Score each option on readability, landmark visibility, dead ends and quest routing; pick one with the user.
3. Build the white-box: ground plane, extruded building blocks, collision, spawn point and a walkable character controller.
4. Add HD-2D cues: sprite-ready facades, tilt-shift style camera, layered foreground/background planes and warm point lights.
5. Playtest the loop: entry to each landmark and back, timing each route and marking confusing corners.

## Verification checklist

- [ ] No unreachable landmark; every door reachable on foot.
- [ ] Frame rate stable on target hardware with the white-box loaded.
- [ ] Layout diagram and white-box match building for building.

## Pitfalls and guardrails

- Do not polish art before the layout survives a walkthrough.
- Keep scale consistent: door, character and street widths from one unit.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending HD-2D world-builder agent skills in December 2026 rankings. Written originally for the Torve AI catalog; no third-party skill text copied.
