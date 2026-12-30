---
name: mobile-cloud-device-agent-tester
description: Test apps and agent flows on real cloud iOS/Android devices: device matrix, flaky-test handling, screenshots and video evidence. Use when emulators miss real-device bugs.
---

# Mobile Cloud Device Agent Tester

## When to use

Flows should work on the phones users actually own.

## Inputs to gather first

App build, target devices/OS versions, test flows, cloud device provider access.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Pick a device matrix from real user analytics, not flagship vanity.
2. Automate core flows with waits on UI state, not fixed sleeps.
3. Capture screenshots/video on failure with device and OS labelled.
4. Quarantine flaky tests with a fix owner and deadline.
5. Report pass rates per device; block release on critical-flow failures.

## Verification checklist

- [ ] Critical flows pass on the top user devices.
- [ ] Failures carry visual evidence.
- [ ] Flaky tests tracked, not ignored.

## Pitfalls and guardrails

- Cloud device farms cost money; parallelise wisely.
- Never test with real user credentials or payment cards.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending mobile agent/device skills, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
