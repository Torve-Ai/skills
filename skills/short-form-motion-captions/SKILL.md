---
name: short-form-motion-captions
description: Design and build word-timed, animated captions for vertical short-form video (Reels, Shorts, TikTok) in code-driven tools such as Remotion or HTML-to-video renderers. Use when the user asks for animated subtitles, karaoke-style word highlighting, burned-in captions, caption timing from a transcript, or making spoken video watchable with the sound off.
---

# Short-Form Motion Captions

Turn a transcript into captions a viewer can follow at a glance, with the
currently spoken word emphasised in motion. Captions are a reading interface
first and decoration second: if a viewer cannot finish a line before it
disappears, the design has failed no matter how good it looks.

## Inputs to settle first

1. **Source of timing** — word-level timestamps (preferred), sentence-level
   timestamps, or plain text that still needs alignment. Never invent
   timestamps silently; if timing is estimated, say so.
2. **Canvas** — aspect ratio and resolution (default 1080×1920, 9:16), frame
   rate, and the platform safe zones for that canvas.
3. **Voice and language** — script (for example Bengali, Latin, or mixed),
   reading direction, and a font that actually contains those glyphs.
4. **Brand constraints** — colours, logo placement, and any words that must
   never be split across lines (names, prices, model names).

## Workflow

### 1. Clean the transcript before timing it
- Fix names, numbers, and technical terms against the script or brief; speech
  recognition mangles exactly the words viewers care about.
- Keep the speaker's real words. Do not "improve" dialogue inside captions
  unless the user asked for an edited version, and then label it as edited.
- Mark emphasis words sparingly: the one or two words per line that carry the
  point.

### 2. Chunk into readable caption groups
- Aim for 2–5 words per group for fast speech, one short phrase for slow
  speech; never a full sentence on screen at once.
- Break at natural phrase boundaries, not mid-phrase and never inside a
  number, name, or hyphenated term.
- Give each group a minimum on-screen time (about 0.8s) even if the words are
  spoken faster; merge neighbouring groups instead of flashing text.
- Check reading speed: roughly 15–20 characters per second is comfortable
  for short-form; faster than that needs bigger type or fewer words.

### 3. Animate with restraint
- Highlight the active word (colour, weight, or a background pill) and let
  spoken words settle to a calmer state. One motion idea per video.
- Use short, eased entrances (scale or rise over 4–8 frames). Avoid bouncing
  every word, rotating text, or effects that move the baseline — they fight
  reading.
- Keep the caption block anchored in one place. Jumping between top, centre,
  and bottom forces the eye to hunt.
- Respect `prefers-reduced-motion`-style restraint when the user asks for a
  calm or accessible version: fade only, no scaling.

### 4. Make it legible on a phone
- Large type: start around 54–72px on a 1080px-wide canvas and check on a
  real phone-sized preview, not a desktop monitor.
- Strong contrast: a dark outline, shadow, or semi-opaque backing panel
  behind text over busy footage; never rely on colour alone.
- Keep captions inside safe zones — clear of the platform's title, buttons,
  and progress bar areas (roughly the bottom 20% and right edge on most
  short-form players).
- Test the longest word and the longest line; Latin model names and numbers
  must stay fully visible, never clipped or overlapped by stickers or logos.

### 5. Render and verify
- Render a short sample first (the fastest-spoken 5 seconds) and check it
  frame by frame before rendering the whole video.
- Watch once with sound off: the story should still make sense.
- Watch once at half speed: word highlighting should track the voice, not
  lead or lag it.
- Confirm fonts embedded correctly — missing glyphs often render as boxes
  only in the final export, not the preview.

## Common failures

- **Caption karaoke overkill** — every word a different colour or size.
  Pick one accent colour.
- **Wall of text** — full sentences pasted on screen. Chunk them.
- **Timing drift** — captions aligned to an earlier edit. Re-align after any
  cut that removes or moves audio.
- **Safe-zone collisions** — captions hidden behind the platform UI.
- **Silent font substitution** — the export quietly falls back to a font
  without the needed script.

## Deliverable

State the timing source, chunking rule, font, accent treatment, and safe-zone
assumptions alongside the rendered file or code, so the next video in the
series can match it exactly.

*Original skill written for this catalogue, informed by the current
popularity of code-driven caption workflows (Remotion and HTML-to-video
renderers). Background reading: https://www.mcpinstall.com/blog/best-claude-skills-for-video-editing*
