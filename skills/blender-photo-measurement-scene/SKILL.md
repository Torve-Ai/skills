---
name: blender-photo-measurement-scene
description: Rebuild a real place or object in Blender at true scale from phone photos, labelling measured facts versus guesses. Use when a user films a room, product or location and wants a correctly sized 3D scene for design, visualisation or animation.
---

# Blender Photo Measurement Scene

Measure first, model second. A pretty scene at the wrong scale is useless for design decisions.

## Scope and Inputs

- Photos/video of the space from several angles, ideally with a known-size reference (door, coin, tape measure).
- What the scene is for: layout, product fit, animation, visualisation.
- Any known dimensions the user can confirm.

## Workflow

1. **Reference audit.** List every dimension as measured, derived (from a known reference in frame), or guessed. Never present a guess as a measurement.
2. **Camera matching.** Set focal length from photo metadata where available, align horizon and vanishing points before placing geometry.
3. **Blockout at scale.** Build walls/objects as simple blocks at real-world units first; check door swings, walkways and product fit at this stage.
4. **Detail pass.** Add materials and props only after the blockout passes the fit checks; keep a low-poly version for fast iteration.
5. **Verify against photos.** Render from the original camera angles and overlay on the photos; mismatched edges reveal scale or camera errors.
6. **Label uncertainty.** In the delivery note, list guessed dimensions and what single measurement would most reduce error.

## Quality Checks / Verification

- Scene units are real-world and key dimensions match supplied measurements.
- Overlay renders line up with source photos at matched angles.
- Guessed values are explicitly labelled with confidence.
- File is organised: collections, named objects, no stray default cube.

## Common Pitfalls

- Modelling detail before scale is proven.
- Using a wide-angle phone photo as if it were distortion-free.
- Hiding guesses, so the user trusts a wrong dimension.

## Expected Output

A scaled Blender scene, overlay verification renders, and a measured/derived/guessed dimension table.

*Informed by trending photo-to-Blender measurement skills (Dec 2026); written originally.*
