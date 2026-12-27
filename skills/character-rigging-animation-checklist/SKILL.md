---
name: character-rigging-animation-checklist
description: Rig, shape-correct and animate a character in Blender with a self-check workflow covering bones, weights, correctives and test poses. Use when a model deforms badly or a rig must be handed to an animator.
---

# Character Rigging and Animation Checklist

## When to use

A character model needs a production rig or an existing rig fails in extreme poses.

## Inputs to gather first

The character mesh, target poses/actions, and export target (game engine, film, VTuber).

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Audit the mesh first: topology at joints, symmetry, scale, origin and applied transforms.
2. Place bones along real joint pivots; name them consistently and set roll before skinning.
3. Weight paint in passes: block weights, smooth, then fix problem areas (shoulders, hips, elbows) with corrective shape keys if needed.
4. Run the test-pose battery: T-pose, arms overhead, deep crouch, twist, finger spread; screenshot each failure.
5. Add controls an animator expects: IK/FK switch where useful, pole targets, and clearly labelled custom properties.
6. Export a test file to the target engine and verify bone count, scale and animation playback.

## Verification checklist

- [ ] No candy-wrapper twisting or volume collapse in test poses.
- [ ] Mirrored poses deform symmetrically.
- [ ] File opens clean with no missing textures or broken drivers.

## Pitfalls and guardrails

- Do not auto-weight and ship without the pose battery.
- Keep a pre-rig backup of the clean mesh.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending character-rig craft skills in December 2026 rankings. Written originally for the Torve AI catalog; no third-party skill text copied.
