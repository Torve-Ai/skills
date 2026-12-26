---
name: teardown-3d-simulator-explainer
description: Build an interactive 3D teardown/simulator explainer: a model the reader can rotate, explode into parts, and operate (sliders, toggles) to see how a mechanism works. Use for engines, cameras, locks, pumps, anatomy, or any 'how does it work inside' topic.
---

# Teardown 3D Simulator Explainer

Understanding comes from taking things apart and running them slowly. Build a
model that explodes, labels and operates, with the mechanism driven by real
parameters rather than canned animation.

## Workflow
1. **Mechanism brief.** What the device does, its 5-12 meaningful parts, and
   the one insight the teardown should leave behind.
2. **Part model.** Model each part as a simple, recognisable solid (Three.js or
   similar). Distinct material/colour per functional group; keep poly counts
   low and silhouettes clean. Name parts in the scene graph.
3. **Exploded view.** Animate parts along assembly axes to an exploded state
   with leader-line labels. A slider scrubs assembled <-> exploded so readers
   control the pace.
4. **Operating simulation.** Drive the mechanism with its real parameter (RPM,
   pressure, angle) via slider/play. Parts move from the parameter math
   (gear ratios, cam profiles, linkage geometry), so slowing down reveals the
   true sequence.
5. **Guided tour.** 4-7 stops: camera move + highlight one part + 2-sentence
   explanation. Free exploration stays available after the tour.
6. **Performance and fallback.** Cap pixel ratio, lazy-load geometry, and
   provide labelled still frames for devices without WebGL.

## Verification
- Explode/reassemble returns every part to its exact seat.
- Simulation at 10% speed shows correct contact/sequence order.
- Labels never overlap at the default camera angle on mobile.

## Pitfalls
- Photoreal textures hide mechanism; prefer flat colours and edge lines.
- Physically wrong motion (gears meshing backwards) destroys trust; check
  rotation directions and ratios.
- Too many parts overwhelm; merge fasteners and housings into groups.
