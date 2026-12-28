---
name: video-watch-transcript-analyzer
description: Watch a video the way an agent can: extract frames at scene changes, transcribe audio, align both on a timeline and answer questions with timestamps. Use when a user shares a reel, tutorial or recording and asks what happens in it.
---

# Video Watch Transcript Analyzer

## When to use

The user asks about a video's content, technique or claims and the agent cannot play it directly.

## Inputs to gather first

Video file or link, the questions to answer, and whether frames may be saved.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Probe duration/resolution; extract frames at scene changes plus a fixed interval, deduplicated.
2. Transcribe audio with timestamps; note music, silence and on-screen text via OCR on key frames.
3. Build a timeline merging frames, speech and on-screen text; describe each segment in order.
4. Answer questions citing timestamps; separate what is shown, what is said and what is inferred.
5. Flag anything the frames/transcript cannot establish instead of guessing.

## Verification checklist

- [ ] Every claim carries a timestamp.
- [ ] Visual-only events (no speech) are still captured.
- [ ] Uncertainty is stated where frames are ambiguous.

## Pitfalls and guardrails

- Do not identify private individuals in frames.
- Respect copyright: summarise, do not reproduce long transcript passages.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by the trending /watch video skill in December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
