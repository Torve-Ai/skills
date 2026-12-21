---
name: hyperframes-motion-scene-builder
description: Plan and build code-driven motion-video scenes (HTML/CSS/JS rendered to video, e.g. HyperFrames or Remotion style) with timed beats, captions, and export checks. Use when a user wants an animated promo, explainer, or social clip generated from code instead of a timeline editor.
---

# HyperFrames Motion Scene Builder

Turn a brief into a deterministic, code-rendered motion scene: every element
has an entrance, a hold, and an exit tied to a beat sheet, so the render is
reproducible and easy to revise.

## Scope and Inputs

- Goal and platform: aspect ratio (9:16, 1:1, 16:9), duration, where it posts.
- Script or voiceover text, brand colours/fonts/logo, and any product shots.
- Reference clip or style words (kinetic type, collage, minimal product hero).
- Confirm asset rights: only use images, fonts, and music the user may publish.

## Workflow

1. **Beat sheet first.** Split the script into beats of 1.5–4 seconds. For each
   beat write: on-screen text (max ~7 words), visual element, motion verb
   (slide, scale, wipe, type-on), and the audio cue it syncs to.
2. **Scene graph.** One component per beat. Keep a single timeline variable
   driving all animation from frame number, never wall-clock timers, so
   scrubbing and rendering match exactly.
3. **Type system.** Pick one display font and one supporting font. Set a size
   scale that stays legible at phone size; test the longest word at the
   largest size before animating anything.
4. **Motion rules.** Ease-out entrances, no element moves without a reason,
   stagger groups by 60–120 ms, and hold the final frame at least 0.8 s so
   the payoff registers. Avoid simultaneous competing motions.
5. **Captions.** Burn in word-timed captions when there is voiceover; keep
   them inside the platform safe zone, clear of UI buttons and the caption area.
6. **Audio.** Duck music under voice by roughly 12–18 dB, add whooshes only
   on major transitions, and normalise loudness to about -14 LUFS for social.
7. **Render and inspect.** Export a draft, extract frames at each beat
   boundary, and check for cut-off text, overlaps, and empty frames before
   the final render at full resolution.

## Quality Checks / Verification

- Every beat's text is fully visible in its extracted frame, nothing clipped.
- First frame works as a thumbnail: subject and promise readable in 1 second.
- No frame is blank or mid-transition at a beat boundary.
- File specs match the platform: resolution, fps, codec, duration, file size.

## Common Pitfalls

- Animating everything at once; motion must direct attention, not decorate.
- Text that fits the canvas but not the phone safe zone.
- Non-deterministic animation (Date.now, random without seed) breaking renders.
- Music louder than the voice, or a hard audio cut at the end.

## Expected Output

A beat sheet, the scene code organised one component per beat, draft frame
stills for approval, and the final rendered video with its specs stated.

*Original skill written for this catalogue, informed by trending code-driven video practice.*
