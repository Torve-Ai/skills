---
name: html-video-caption-overlay-designer
description: Design animated caption overlays for code-rendered video (HyperFrames/Remotion style): word-by-word highlights, karaoke timing and safe-zone placement in HTML/CSS. Use when short-form videos need captions that hold attention instead of plain subtitles.
---

# HTML Video Caption Overlay Designer

## When to use

A rendered video needs styled, timed captions for muted autoplay on TikTok, Reels or Shorts.

## Inputs to gather first

Transcript with word timings (or audio to transcribe), brand colours/fonts, aspect ratio and platform.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Align the transcript to word-level timings; fix names and numbers by hand before styling.
2. Chunk words into 2-5 word groups that fit one line at the target size; never break a phrase mid-thought.
3. Style three states: upcoming (dim), active word (highlight/scale), spoken (full). Keep contrast high and stroke/shadow for busy backgrounds.
4. Place captions in the platform safe zone, clear of UI buttons and the speaker's mouth; test at phone size.
5. Render a 10-second sample first, check sync drift, then render the full video with a plain-subtitle fallback track.

## Verification checklist

- [ ] Sync error under ~120ms at start, middle and end.
- [ ] Captions readable at arm's length on a phone, muted.
- [ ] No caption covers faces, products or platform UI.

## Pitfalls and guardrails

- Do not trust auto-transcription for prices, names or claims — verify.
- Avoid flashing/strobe caption effects that risk photosensitivity complaints.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending HyperFrames caption-overlay skills in December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
