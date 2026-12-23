---
name: pixel-character-sprite-crafter
description: Create, restyle or extract true-pixel 2D game character sprite sheets with consistent palette, grid and animation frames. Use when a user wants pixel-art characters, idle/walk/attack cycles, or cleanup of AI-generated pixel-style art into usable sprites.
---

# Pixel Character Sprite Crafter

Real pixel art is a grid discipline: fixed resolution, limited palette, deliberate clusters. Upscaled blur is not a sprite.

## Scope and Inputs

- Character description or reference, target sprite size (e.g. 32x32, 64x64).
- Animations needed and frame counts; engine or export format.
- Palette limits and style references the user has rights to use.

## Workflow

1. **Lock the grid.** Choose canvas size, character proportions (head-to-body ratio) and palette before drawing; every frame shares them.
2. **Silhouette first.** Block the character in flat colour and check the silhouette reads at 1x zoom; fix pose before adding detail.
3. **Cluster shading.** Shade with deliberate pixel clusters, one light direction, and no stray single pixels unless they are intentional sparkle.
4. **Animation frames.** Idle (breathing, 2-4 frames), walk (contact/pass poses), action (anticipation, strike, recover). Keep feet planted on the same baseline.
5. **Sheet assembly.** Export a clean sprite sheet with even cells, transparent background, nearest-neighbour scaling only, and a frame map for the engine.
6. **In-engine check.** Preview at actual game scale and speed; fix wobbling outlines, palette drift and frames that read as different characters.

## Quality Checks / Verification

- Sprites are crisp at integer scaling with no blur or semi-transparent edges.
- Palette stays within the agreed limit across all frames.
- Animation loops without baseline drift or limb swaps.
- Sheet cells and frame map match the engine import settings.

## Common Pitfalls

- Downscaling a painting and calling the mush pixel art.
- Anti-aliased edges that break transparency in engine.
- Copying a known game's character design instead of an original one.

## Expected Output

Sprite sheets with frame maps, palette file, and animation previews at game scale.

*Informed by trending pixel-character craft skills (Dec 2026); written originally.*
