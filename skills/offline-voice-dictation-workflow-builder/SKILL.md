---
name: offline-voice-dictation-workflow-builder
description: Build an offline voice dictation workflow: local speech models, push-to-talk, punctuation/cleanup pass and privacy guarantees. Use for writing, notes and coding comments without sending audio to the cloud.
---

# Offline Voice Dictation Workflow Builder

## When to use

Dictation should work fast, locally and privately.

## Inputs to gather first

Device/OS, languages needed, microphone, apps to dictate into, accuracy needs.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Choose a local speech model sized for the device; test in your real language/accent.
2. Set push-to-talk or toggle hotkey; add visual recording indicator.
3. Add a cleanup pass: punctuation, capitalisation, filler removal, custom vocabulary.
4. Route output to clipboard or direct typing per app; test in target apps.
5. Verify no audio leaves the device; document the privacy setup.

## Verification checklist

- [ ] Accuracy tested in real language and noise.
- [ ] Cleanup produces publishable text.
- [ ] Offline operation verified.

## Pitfalls and guardrails

- Voice cloning of other people needs consent; dictation is your own voice.
- Custom vocabulary matters for names and technical terms.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending local voice tools, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
