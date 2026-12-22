---
name: scroll-film-landing-page
description: Design a scroll-driven landing page that behaves like a short film: layered parallax, self-drawing paths and scene changes tied to scroll progress. Use when a user wants a cinematic product or story page where scrolling advances the narrative instead of a static hero plus sections.
---

# Scroll Film Landing Page

Choreograph the page as scenes on a timeline. Scroll position is the playhead; every scene has an entrance, a hold where the message is read, and an exit.

## Scope and Inputs

- Story/product, the one action the page must drive, brand assets.
- Sections of copy, images or 3D/canvas assets, target devices.
- Performance budget and whether reduced-motion users need a static fallback.

## Workflow

1. **Scene list before code.** Write 4-7 scenes, each with one message, one visual, and its scroll length (e.g. 120vh). Cut any scene that repeats a message.
2. **Pin and progress.** Pin the stage, map scroll progress 0-1 per scene, and drive transforms from that single value so scrubbing forward/backward is deterministic.
3. **Layer depth.** Separate background, midground and foreground; move them at different rates, add a self-drawing SVG path or mask reveal only where it guides the eye to the message.
4. **Type choreography.** Headline enters, holds fully legible for at least 40% of the scene, then exits. Never make the reader chase moving text.
5. **Fallbacks.** prefers-reduced-motion and small screens get stacked static scenes with the same copy and call to action; content must not depend on animation to exist.
6. **Performance pass.** Transform/opacity only, will-change sparingly, lazy-load below-fold media, and test on a mid-range phone for jank.

## Quality Checks / Verification

- Scrolling backwards reverses cleanly with no stuck states.
- Copy is readable in a screenshot at each scene's hold point.
- Reduced-motion version contains every message and the call to action.
- No layout shift; page stays smooth on a mid-range phone.

## Common Pitfalls

- Pinning so long the page feels broken or hijacked.
- Parallax on text layers, hurting legibility.
- Hiding essential content behind animation that fails without JavaScript.

## Expected Output

A scene storyboard with scroll lengths, the implemented page, a reduced-motion fallback, and a performance check note.

*Informed by trending scroll-film website skills (Dec 2026); written originally.*
