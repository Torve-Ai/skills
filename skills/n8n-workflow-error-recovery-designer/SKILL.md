---
name: n8n-workflow-error-recovery-designer
description: Design n8n (or similar) automations that survive failure: error workflows, retries with backoff, idempotency, dead-letter handling and alerting. Use when automations silently drop work.
---

# n8n Workflow Error Recovery Designer

## When to use

Automations run the business but failures are invisible until customers complain.

## Inputs to gather first

Workflow inventory, criticality per workflow, alerting channel and data stores.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Classify workflows: money/customer-facing first, internal convenience last.
2. Add an error workflow per critical flow: capture payload, error and timestamp to a dead-letter table.
3. Make steps idempotent (dedupe keys) so retries never double-charge or double-send.
4. Retry transient failures with backoff; route permanent failures to a human queue with context.
5. Weekly digest of failures and recoveries; alert immediately only for critical flows.

## Verification checklist

- [ ] A forced failure lands in the dead-letter table with full payload.
- [ ] Re-running a recovered item does not duplicate side effects.
- [ ] Critical failure alerts a human within minutes.

## Pitfalls and guardrails

- Never retry payment or messaging steps without idempotency.
- Keep credentials in the platform vault, not in workflow JSON exports.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Automation reliability practice; n8n skills trending in December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
