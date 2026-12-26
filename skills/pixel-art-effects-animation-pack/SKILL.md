---
name: pixel-art-effects-animation-pack
description: Design and generate pixel-art effects (explosions, sparkles, slashes, magic bursts, weather, UI juice) as sprite sheets or code-driven animations with a limited palette and crisp nearest-neighbour scaling. Use for game effects, stream overlays, retro UI feedback or pixel-art video accents.
---

# Pixel-Art Effects Animation Pack

Pixel effects live or die on palette discipline and timing. A 6-frame burst
with a tight ramp reads better than a 24-frame blur.

## Workflow
1. **Effect brief.** List effects needed, canvas size per effect (16x16 to
   128x128), frame count, and where each plays (game, overlay, video).
2. **Palette ramps.** Build 3-5 step ramps per material: fire (white-yellow-
   orange-red-dark), ice, poison, energy, smoke. Reuse ramps across effects so
   the pack feels like one family. Cap total colours per effect at ~16.
3. **Key shapes.** Block the silhouette of the first, peak and last frames.
   Effects should grow fast, peak, then dissipate with particles breaking off.
4. **In-betweens.** Animate with deliberate frame holds: 2-frame holds at peak
   for impact, single frames during dissipation. Add 1px highlights on the
   light-facing edge and darker trailing pixels.
5. **Particles.** Secondary sparks/debris follow simple physics: initial burst,
   gravity, fade by stepping down the ramp, never alpha-blending to grey.
6. **Export.** Sprite sheet with a JSON atlas (frame rects, durations, pivot),
   plus a preview GIF at 4x nearest-neighbour. Name frames `effect_00` etc.
7. **Integration notes.** Blend mode (normal vs additive), anchor point, and
   recommended playback fps (usually 12-18) for each effect.

## Verification
- View at 1x and 4x: shapes must read at 1x, pixels must stay crisp at 4x.
- Check no stray semi-transparent pixels (they smear when scaled).
- Loop effects (fire, sparkle) must loop seamlessly.

## Pitfalls
- Anti-aliased edges from drawing tools ruin the style; disable smoothing.
- Too many colours make effects look airbrushed, not pixelled.
- Uniform frame timing feels floaty; vary holds for punch.
