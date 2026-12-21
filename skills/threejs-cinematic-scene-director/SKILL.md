---
name: threejs-cinematic-scene-director
description: Direct cinematic Three.js / WebGL scenes — camera moves, lighting, materials, and post-processing — that stay performant on real devices. Use when building a 3D hero section, product showcase, or interactive visual story for the web.
---

# Three.js Cinematic Scene Director

Treat the browser scene like a film set: one hero subject, motivated light,
a camera that moves with intent, and a frame budget you defend.

## Scope and Inputs

- The subject (product, character, abstract form) and the story beat it serves.
- Target devices and the lowest GPU class that must still run smoothly.
- Assets available: models, textures, environment maps, and their licences.
- Page context: hero background, scroll-driven scene, or standalone piece.

## Workflow

1. **Storyboard the camera.** Define 3–5 camera positions and the move between
   them (dolly, orbit, crane). Ease moves; never let the camera drift without
   a reason. Respect prefers-reduced-motion with a static fallback frame.
2. **Light like a set.** One key light, one fill or environment contribution,
   one rim/accent. Use an environment map for reflections; keep shadow-casting
   lights to the minimum and tune shadow map size to the scene scale.
3. **Materials with restraint.** Physically based materials, texture sizes
   matched to screen size, compressed formats (KTX2/WebP) where possible.
4. **Post-processing budget.** Bloom, depth of field, and vignette only if the
   frame budget survives; each pass costs fill rate on mobile GPUs.
5. **Performance pass.** Cap pixel ratio (often 1.5–2), reuse geometries and
   materials, instance repeated objects, and dispose resources on unmount.
6. **Loading experience.** Show a poster frame or progress state; never a
   black rectangle. Lazy-load the scene below the fold.
7. **Verify on weak hardware.** Test with GPU throttling and a mid-range
   phone profile; record fps and frame time for the heaviest camera move.

## Quality Checks / Verification

- Sustained frame rate measured, not assumed, on the target device class.
- Text over the scene stays readable at every camera position.
- Reduced-motion and no-WebGL fallbacks render something intentional.
- No memory growth across mount/unmount cycles.

## Common Pitfalls

- Cinematic bloom that halves the frame rate on phones.
- 4K textures on an object that occupies 200 pixels.
- Camera moves that make users motion-sick or hide the product.
- Forgetting resize handling and context-loss recovery.

## Expected Output

A scene plan with camera beats, the implemented scene, performance numbers
per device class, and fallback behaviour documented.

*Original skill written for this catalogue, informed by trending WebGL design practice.*
