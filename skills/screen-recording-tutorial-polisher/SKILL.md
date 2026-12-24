---
name: screen-recording-tutorial-polisher
description: Turn a raw screen recording into a clear tutorial: cut dead time, zoom to the action, cursor emphasis, captions and chapter markers. Use when a user records software, a dashboard or a coding session and wants a publishable how-to video.
---

# Screen Recording Tutorial Polisher

Viewers forgive low production value; they do not forgive watching a cursor wander while nothing happens.

## Scope and Inputs

- Raw recording, what the viewer should be able to do afterwards.
- Target platform/length and whether narration exists or is to be added.
- Sensitive data to blur: keys, emails, customer names, notifications.

## Workflow

1. **Outcome outline.** List the steps the viewer must learn; anything not serving a step is a cut candidate.
2. **Dead-time removal.** Cut loading waits, typing pauses and detours; speed-ramp unavoidable waits with a visible indicator.
3. **Zoom and focus.** Zoom/pan to the UI element being used before the click; keep text legible at final size, especially on mobile.
4. **Cursor and click emphasis.** Highlight clicks, smooth cursor paths in edit where possible, and never let narration reference something off-screen.
5. **Captions and chapters.** Accurate captions with correct product terms; chapters per step; pinned comment or description with timestamps and links.
6. **Privacy scrub.** Frame-check for API keys, tokens, emails, notifications and file paths before export; blur or re-record those segments.

## Quality Checks / Verification

- No dead time over ~2 seconds without purpose.
- Every referenced UI element is visible and legible when mentioned.
- Captions spell product terms and shortcuts correctly.
- No secrets or personal data appear in any frame.

## Common Pitfalls

- Publishing the raw take at 1x with all the waiting.
- Zooming after the click, so viewers miss the action.
- Leaking an API key in a settings screen for two frames.

## Expected Output

A polished tutorial video with cut list, captions, chapters and a privacy-scrub confirmation.

*Informed by trending screen-tutorial and product-demo workflows (Dec 2026); written originally.*
