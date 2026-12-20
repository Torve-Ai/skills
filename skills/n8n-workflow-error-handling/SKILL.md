---
name: n8n-workflow-error-handling
description: Make n8n workflows production-safe with error workflows, retries with backoff, idempotency, dead-letter handling, alerting, and credential hygiene. Use when building or hardening any n8n automation that touches payments, customer data, or external APIs, or when a workflow fails silently.
---

# n8n Workflow Error Handling

A workflow that works on the happy path is not production-ready. This skill hardens an n8n workflow so failures are caught, retried safely, quarantined when unfixable, and reported to a human — without duplicating side effects or leaking secrets.

## Scope and Inputs

- Inputs: the workflow export (JSON) or a node-by-node description, which nodes call external APIs, which nodes write data, and where alerts should go.
- Decide up front: which steps are safe to retry, which must never run twice, and what "done" means for each item.
- Out of scope: hosting, scaling, or queue-mode infrastructure setup.

## Workflow

1. **Map failure modes per node.** For each node note: network timeout, rate limit (429), auth failure (401/403), bad input data, and downstream outage. Mark nodes with side effects (send email, charge card, create record) separately from read-only nodes.
2. **Add a dedicated error workflow.** Create one shared error workflow and set it as the Error Workflow in each production workflow's settings. It should capture the workflow name, execution ID, failing node, error message, and timestamp, then notify the owner (email, Slack, or Telegram) and log to a table or sheet.
3. **Enable retries with backoff on HTTP/API nodes.** Use the node's Retry On Fail with a sensible count (3–5) and wait time that grows between attempts. Respect `Retry-After` headers on 429 responses where the API provides them; never retry a 400 validation error blindly.
4. **Make writes idempotent.** Before creating a record, check whether it already exists (search by a stable external ID). Pass idempotency keys where the API supports them. Store a processed-ID list so a re-run skips finished items instead of duplicating them.
5. **Validate input early.** Add an IF or Code node right after the trigger to reject malformed payloads with a clear reason, so bad data fails fast instead of halfway through side effects.
6. **Set up a dead-letter path.** Items that still fail after retries go to a dead-letter store (database table, sheet, or queue) with the full payload and error, for manual review and replay — never silently drop them.
7. **Alert with signal, not noise.** Alert immediately on first failure of a critical workflow; batch or throttle repeated alerts for the same error. Include a link to the execution so the fixer starts with context.
8. **Protect credentials.** Use n8n's credential store, never paste API keys or tokens into node parameters, Code nodes, sticky notes, or chat. Scope each credential to the minimum permissions, name credentials by purpose, and rotate any key that was ever shared in plain text.

## Quality Checks

- Kill a dependency (bad URL or revoked test key) and confirm the error workflow fires with useful context.
- Re-run a completed execution and confirm no duplicate records, emails, or charges appear.
- Feed malformed input and confirm it is rejected before any write node runs.
- Check execution history is retained long enough to debug, and that error executions are saved.
- Search the exported workflow JSON for anything resembling a secret before sharing it.

## Common Pitfalls

- Retrying non-idempotent POSTs and creating duplicates.
- One giant workflow with no checkpoints, so a late failure re-runs early side effects.
- Alerting on every retry attempt until the team ignores alerts entirely.
- "Continue on fail" left on everywhere, hiding real breakage.
- Secrets hardcoded in HTTP headers because it was faster during testing.

## Worked Example: Order Sync

- Trigger: webhook receives a new order; nodes fetch stock, create an invoice, then send a confirmation email.
- Idempotency: search invoices by `order_id` before creating; if found, skip to the email check.
- Retry: stock API node retries 4 times with growing waits; invoice creation retries only on 429/5xx, never on validation errors.
- Dead letter: orders failing after retries land in an `order_dead_letter` table with payload, error, and first-seen time.
- Alert: error workflow posts order ID, failing node, and execution link to the ops channel; repeats within an hour are grouped.
- Replay: after fixing the cause, re-run dead-letter items one at a time and confirm no duplicate invoice appears.

## Decision Rules

- If a step moves money or messages a customer, it needs an idempotency check — no exceptions.
- If a failure needs a human within the hour, alert immediately; otherwise a daily digest is enough.
- If the same error appears three days running, treat it as a bug to fix, not noise to mute.

## Expected Output

A hardened workflow plus a short note listing: the error workflow used, retry settings per API node, the idempotency mechanism, where dead-letter items land, and who gets alerted. Include the results of the failure tests above.

*Original skill written for this catalogue, informed by trending community practice.*
