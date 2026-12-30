---
name: text-to-3d-animation-code-director
description: Turn one sentence into a cinematic 3D animation as MP4 using only code (Three.js plus shaders): ocean, clouds, rain, lightning, motion blur and seamless loops, with no AI video model or Blender. Use for cheap, repeatable 3D motion clips.
---

# Text-to-3D Animation Code Director

## When to use

A short 3D clip should render from code alone, fast and loopable.

## Inputs to gather first

Scene sentence, duration, resolution (up to 4K), loop or one-shot, mood/colour palette, and export needs.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Translate the sentence into a shot list: camera move, hero subject, environment, one effect.
2. Build with instancing and shader materials; keep draw calls low for GPU render speed.
3. Add cinematic cues: depth fog, bloom, vignette, easing on camera, subtle grain.
4. Render a low-res preview, check timing and loop seam, then render final frames to MP4.
5. Verify file plays, duration and fps match the brief, and no frame is black or clipped.

## Verification checklist

- [ ] Preview approved before the expensive final render.
- [ ] Loop seam invisible if looping was requested.
- [ ] File size and codec suit the target platform.

## Pitfalls and guardrails

- Shader-heavy scenes can melt weak GPUs; provide a quality fallback.
- Do not promise photorealism from procedural code.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending 3d-animator-lite skills, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
