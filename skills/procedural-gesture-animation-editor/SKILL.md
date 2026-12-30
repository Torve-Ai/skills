---
name: procedural-gesture-animation-editor
description: Create procedural human animation with editable gestures: pose reconstruction, gesture libraries, timing curves and an offline viewer. Use for characters, avatars and explainers that need believable hand/body gestures without mocap.
---

# Procedural Gesture Animation Editor

## When to use

A character should gesture believably and editably from code.

## Inputs to gather first

Character rig, script or dialogue beats, gesture vocabulary, viewer/export format.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Map dialogue beats to gesture intents: point, count, shrug, open palm, beat emphasis.
2. Define gestures as parameterised curves (amplitude, speed, hold) so they can be retimed.
3. Reconstruct poses within joint limits; check elbows, wrists and head for unnatural bends.
4. Preview in the viewer at final size; gestures must read without facial detail.
5. Export animation data with a gesture map so editors can tweak timing later.

## Verification checklist

- [ ] No joint-limit violations or foot sliding.
- [ ] Gestures land on the spoken beat.
- [ ] Animation is editable, not baked blindly.

## Pitfalls and guardrails

- Over-gesturing looks robotic; add rests and asymmetry.
- Avoid copying a real person's signature movements without consent.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending procedural human animation skills, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
