---
name: frame-by-frame-animation-rebuilder
description: Rebuild or extend an existing animation frame by frame: analyse a reference clip's timing, poses and easing, then recreate it as editable keyframes in code or an animation tool. Use when the user shares an animation, GIF, Lottie or short clip and wants it recreated, extended, restyled or made editable.
---

# Frame-by-Frame Animation Rebuilder

Treat the reference as a timing document first and a picture second. Most
failed recreations copy shapes but miss the rhythm: holds, anticipations,
overshoots and the exact frame where motion stops.

## Workflow
1. **Ingest.** Extract frames at the native frame rate (FFmpeg `fps` filter or
   equivalent). Note duration, fps, resolution and loop point.
2. **Beat map.** Mark key poses: start, anticipation, extremes, overshoot,
   settle, hold. Record frame numbers, not seconds, so timing survives any
   fps conversion.
3. **Motion curves.** For each moving element, sample position/scale/rotation
   at key frames and infer easing: linear, ease-out snap, spring, or stepped
   (held frames for a hand-drawn feel). Note smear frames and squash/stretch.
4. **Rebuild as data.** Express the animation as keyframe tracks (CSS, GSAP,
   Lottie JSON, or a small JS timeline) with the sampled values. Keep elements
   as separate layers so the result stays editable.
5. **Overlay check.** Render your version at 50% opacity over the reference,
   frame-step both, and fix drift at extremes first, then in-betweens.
6. **Extend or restyle.** Only after a faithful pass, apply requested changes:
   new colours, longer hold, extra loop, different aspect ratio. Keep the beat
   map intact unless the user asks to change timing.

## Verification
- Side-by-side playback at full speed and at 25% speed.
- Frame count and loop seam match the reference.
- No element moves during a reference hold.

## Pitfalls and rights
- Do not redistribute a third party's animation as your own; recreate for
  study, interoperability or with the owner's permission, and say so.
- Motion blur in the reference hides true positions; sample the sharpest
  frames and interpolate.
- Matching every pixel is wasted effort; match silhouettes and timing.
