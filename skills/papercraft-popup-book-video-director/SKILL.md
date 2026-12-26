---
name: papercraft-popup-book-video-director
description: Direct a handcrafted pop-up-book papercraft video or interactive scene (printed cardstock pieces on hinged folds, layered shadows, tilt-shift macro look) for any subject, in 16:9, 9:16, square or 4K. Use when the user wants a papercraft, pop-up book, paper diorama or cut-paper style animation, explainer or short film built in code (Three.js, Canvas, SVG or CSS).
---

# Papercraft Pop-Up Book Video Director

Build the scene as if it were a physical pop-up book photographed on a desk:
flat printed pieces, visible cut edges, pieces rising on paper hinges, soft
layered shadows, and a shallow depth of field. The charm comes from material
honesty, so every element must read as paper, never as glossy 3D plastic.

## Inputs to lock first
- Subject and one-sentence story (a reef city, a Mars base, a village street).
- Format and duration: 16:9, 9:16 vertical, square, or 4K; target seconds.
- Palette: 4-6 printed-ink colours plus one paper-white and one kraft tone.
- Narration or captions, if any, with timing.

## Workflow
1. **Paper plan.** Sketch the spread as layers from back to front: sky/backdrop
   card, mid-ground silhouettes, hero pieces on V-folds or box folds, foreground
   frame pieces. Note which pieces move and on what hinge.
2. **Piece design.** Draw each piece as a flat shape with a thin lighter cut
   edge (1-2 px stroke or offset duplicate). Add printed texture: subtle paper
   grain, halftone dots or ink misregistration. No gradients that paper cannot
   print; use flat tints and hatching.
3. **Fold mechanics.** Animate pieces rotating up from the page plane around
   their hinge line, with a slight overshoot and settle, like cardstock
   springing. Stagger folds back-to-front so the spread "opens" in waves.
4. **Lighting and shadow.** One warm key light from upper left. Every raised
   piece casts a soft offset shadow onto the layer behind it; shadow darkness
   scales with piece height. Keep shadows blurred and grey-warm, not black.
5. **Camera.** Slow push-in or gentle arc at macro distance. Add tilt-shift:
   blur bands at top and bottom of frame, sharp band on the hero piece.
6. **Paper sound design.** Soft paper rustle on each fold, a page-turn whoosh
   between spreads, muted thock when a piece lands. No synthetic whooshes.
7. **Render and check.** Export at the locked format; verify at phone size that
   silhouettes read instantly and text (if any) sits on a flat paper label.

## Verification
- Freeze any frame: does it look like a photograph of a paper model?
- Check no piece floats without a hinge or shadow contact.
- Check fold timing never overlaps narration beats awkwardly.

## Pitfalls
- Glossy specular highlights destroy the illusion; keep materials matte.
- Too many layers turn to mush; 4-6 depth layers is the sweet spot.
- Perfectly straight digital edges look CG; add tiny hand-cut wobble.
