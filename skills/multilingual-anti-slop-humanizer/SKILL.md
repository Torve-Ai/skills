---
name: multilingual-anti-slop-humanizer
description: Remove AI-writing tells across English, Bangla, Indonesian, Mandarin and other languages while keeping the author's voice and facts. Use for posts, scripts and docs that sound generic, over-structured or translated.
---

# Multilingual Anti-Slop Humanizer

## When to use

Text should sound like a specific human wrote it, in its own language.

## Inputs to gather first

Original text, target language/script, author voice samples, audience, and facts that must not change.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Mark slop patterns: empty intensifiers, triplet lists, throat-clearing intros, identical sentence rhythm.
2. Rewrite in the target language's natural idiom, not word-for-word translation.
3. Vary sentence length, keep concrete details, cut claims the source does not support.
4. Read aloud (or simulate) for rhythm; check names, numbers and dates against the original.
5. Return clean text plus a short list of factual changes, which should be none.

## Verification checklist

- [ ] No invented facts, quotes or statistics.
- [ ] Voice matches the sample, not a generic friendly tone.
- [ ] Language-specific punctuation and script conventions are correct.

## Pitfalls and guardrails

- Do not humanize to deceive in academic or legal declarations.
- Preserve required disclosures and citations.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending anti-slop/humanizer skills, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
