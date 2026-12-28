---
name: ffmpeg-long-clip-to-shorts-cutter
description: Turn a long recording into vertical shorts with FFmpeg: find highlight moments from the transcript, cut, reframe to 9:16, burn captions and normalise loudness. Use when a podcast, stream or talk must become many short clips fast.
---

# FFmpeg Long Clip to Shorts Cutter

## When to use

One long video needs a batch of publishable shorts without manual editing.

## Inputs to gather first

Source video, target platforms/lengths, caption style, and topics to favour or avoid.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Transcribe with timestamps; score candidate moments (complete thought, hook in first 3 seconds, emotional or surprising beat).
2. Cut with stream copy for review, then re-encode finalists with accurate seeks so no word is clipped.
3. Reframe to 9:16: face-track crop for talking heads, blurred-pad for slides/screen content.
4. Burn word-timed captions, normalise to -14 LUFS, add 0.3s handles and a clean first frame.
5. Export each short with title, hook caption and hashtags in a manifest file.

## Verification checklist

- [ ] No clip starts or ends mid-word.
- [ ] Captions synced and inside safe zones.
- [ ] Loudness consistent across the batch.

## Pitfalls and guardrails

- Do not cut others' copyrighted content for reposting without rights.
- Check sponsor/embargo segments are not leaked into shorts.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by the trending FFmpeg clip-cutting skill in December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
