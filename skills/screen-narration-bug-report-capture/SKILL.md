---
name: screen-narration-bug-report-capture
description: Turn a narrated screen recording into an agent-ready bug report or task brief: transcript aligned to timestamps, key frames/screenshots, reproduction steps and expected vs actual behaviour. Use when the user records their screen while talking through a bug, feature request or workflow and wants it converted into something a coding agent or teammate can act on.
---

# Screen Narration Bug Report Capture

People explain bugs best by showing and talking. This skill converts that raw
recording into a structured, evidence-linked report an agent can execute
without watching the whole video.

## Workflow
1. **Ingest.** Accept the recording file or link. Extract audio, transcribe
   with word timestamps, and sample frames at scene changes and at every
   click/keypress moment the narration mentions.
2. **Align.** Build a timeline: each transcript segment paired with the frame
   visible at that moment. Mark deictic references ("this button", "here",
   "it does this") and resolve them to the UI element in the paired frame.
3. **Extract the report.**
   - Title: one line, symptom-first.
   - Environment: app, version, OS/browser if visible or stated.
   - Steps to reproduce: numbered, each step citing its timestamp.
   - Expected vs actual behaviour, quoted from the narration where possible.
   - Key frames: 2-5 screenshots with captions (before, action, wrong result).
   - Severity guess and any workaround the user mentioned.
4. **Uncertainty pass.** List anything the narration left ambiguous (exact
   input values, account state, frequency) as explicit questions instead of
   guessing.
5. **Deliver.** Markdown report with embedded frame references, plus the raw
   transcript appendix. Redact anything sensitive visible on screen (tokens,
   emails, private data) and note the redaction.

## Verification
- Every reproduction step traces to a timestamp in the recording.
- Screenshots actually show the element the caption claims.
- No invented error messages; quote only what is visible or spoken.

## Pitfalls
- Auto-transcription mangles product names; correct against on-screen text.
- Long recordings hide the bug in minute 9; lead with the summary, link times.
- Never include credentials or private notifications captured incidentally.
