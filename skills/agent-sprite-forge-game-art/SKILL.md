---
name: agent-sprite-forge-game-art
description: Turn a text request into coherent 2D game art: character sprites, animation frames, tilesets and maps with consistent palette and scale, ready for a browser game. Use for indie prototypes that need art fast.
---

# Agent Sprite Forge Game Art

## When to use

A 2D game prototype needs playable art in one consistent style.

## Inputs to gather first

Game genre, view (top-down/side), sprite size, palette, character list and engine.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Define an art bible first: palette, outline, proportions, light direction, sprite grid.
2. Generate base characters, then animation frames (idle/walk/attack) on the same grid with transparent backgrounds.
3. Build tilesets with autotile-friendly edges; test seamless tiling before making a full map.
4. Assemble a test scene in-engine at real scale; fix readability before producing volume.
5. Export spritesheets with a manifest (name, frame size, fps, anchor point).

## Verification checklist

- [ ] Sprites align on grid with consistent anchors.
- [ ] Tiles repeat without visible seams.
- [ ] Characters readable at gameplay size, not just zoomed.

## Pitfalls and guardrails

- Do not copy existing game characters or ripped assets.
- AI frames often drift; reject inconsistent frames instead of shipping them.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending agent-sprite-forge game-art skills, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
