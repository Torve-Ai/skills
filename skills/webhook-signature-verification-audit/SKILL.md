---
name: webhook-signature-verification-audit
description: Audit webhook receivers you operate: signature verification, replay protection, idempotency, secret rotation and failure handling. Use when integrating payment, messaging or SaaS webhooks, or when forged/replayed events are a concern. Defensive only.
---

# Webhook Signature Verification Audit

A webhook endpoint is a public URL that changes your data. The signature check is the only bouncer it has.

## Scope and Inputs

- Webhook providers integrated, event types, and what each event changes in your system.
- Current receiver code path and secret storage.
- Retry behaviour of providers and your idempotency keys.

## Workflow

1. **Signature verification.** Verify HMAC/signature over the raw body with the provider secret, constant-time comparison, before any JSON parsing or side effects.
2. **Replay protection.** Enforce timestamp tolerance where provided; store processed event ids and reject duplicates.
3. **Idempotency.** Handlers safe to run twice: upserts, state-machine checks, no double charges, emails or provisioning on redelivery.
4. **Secret management.** Secrets in a secret store, per-environment values, rotation procedure tested, old secret accepted only during a short overlap.
5. **Failure behaviour.** Return 2xx only after durable acceptance; queue heavy work; 4xx/5xx choices match provider retry semantics; dead-letter path for poison events.
6. **Observability.** Log event id, type, verification result and processing outcome; alert on verification-failure spikes.

## Quality Checks / Verification

- Forged payloads with bad signatures change nothing and are logged.
- Replaying a captured event is a no-op.
- Provider retries never double-apply side effects.
- Secret rotation is documented and rehearsed.

## Common Pitfalls

- Parsing and acting on JSON before verifying the signature.
- Verifying against re-serialised JSON instead of the raw body.
- Treating webhook delivery as exactly-once.

## Expected Output

An audit of each receiver against the checklist, fixes, and replay/idempotency test cases.

*Defensive integration-security practice for systems you operate (Dec 2026); written originally.*
