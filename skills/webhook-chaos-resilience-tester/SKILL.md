---
name: webhook-chaos-resilience-tester
description: Test your own webhook handlers for resilience: duplicate deliveries, out-of-order events, retries, signature failures and downtime recovery. Defensive testing for systems you own or are authorised to test.
---

# Webhook Chaos Resilience Tester

## When to use

Webhook handling should survive the mess real providers send.

## Inputs to gather first

Your webhook endpoints, provider docs, test environment, and event types handled.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Verify signature checking rejects tampered and unsigned payloads in staging.
2. Replay the same event twice; confirm idempotency prevents double effects.
3. Send events out of order and with delays; check state ends correct.
4. Simulate handler downtime and confirm provider retries recover without loss.
5. Log every test with payloads redacted; fix and re-test failures.

## Verification checklist

- [ ] Duplicates cause no duplicate side effects.
- [ ] Bad signatures are rejected and logged.
- [ ] Recovery after downtime verified.

## Pitfalls and guardrails

- Only test endpoints you own or have written permission for.
- Never replay production payment events against live systems.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Defensive integration-security practice. Written originally for the Torve AI catalog; no third-party skill text copied.
