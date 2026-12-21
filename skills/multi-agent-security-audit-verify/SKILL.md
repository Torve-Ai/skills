---
name: multi-agent-security-audit-verify
description: Run a defensive, multi-pass security audit of your own codebase or website where independent passes verify each finding before it is reported. Use when a team wants a thorough pre-launch security review with low false positives. Defensive use only, on systems you own or are authorised to test.
---

# Multi-Agent Security Audit with Verification

Split a security review into independent passes — discovery, then adversarial
verification — so reported findings are real, reachable, and worth fixing.
Defensive only: audit systems the user owns or has written permission to test.

## Scope and Inputs

- Target: repository, deployed URL, or both; confirm ownership/authorisation.
- Stack and sensitive surfaces: auth, payments, uploads, admin, webhooks.
- Known constraints: areas out of scope, data that must never be touched.
- Agree severity scale and where the report will live before starting.

## Workflow

1. **Map the surface.** Inventory routes, auth boundaries, roles, data stores,
   third-party integrations, and where secrets are loaded. Note trust edges.
2. **Pass 1 — discovery by category.** Separate focused sweeps: authentication
   and session handling, authorisation checks per endpoint, injection sinks,
   file upload handling, SSRF-prone fetchers, and insecure configuration.
3. **Pass 2 — independent verification.** For each candidate finding, a fresh
   pass tries to refute it: is the code reachable, is input actually
   attacker-controlled, do existing guards already stop it? Keep only
   findings that survive with a concrete reproduction path.
4. **Severity by impact.** Score confirmed findings by data at risk and ease
   of exploitation in this deployment, not by generic CVSS alone.
5. **Fix guidance.** For each finding give the smallest safe fix, the file or
   config to change, and a regression test that would have caught it.
6. **Machine-readable output.** Emit findings as structured records (id,
   location, category, severity, evidence, fix) so they can be tracked.
7. **Re-test.** After fixes, re-run the verification pass on the changed code
   and close findings only with fresh evidence.

## Quality Checks / Verification

- Every reported finding has a reproduction path and survived refutation.
- No finding relies on scanning third-party systems without permission.
- Secrets encountered during the audit are never copied into the report.
- False positives removed are counted and briefly explained.

## Common Pitfalls

- Reporting scanner output verbatim without reachability checks.
- Auditing production data or other tenants while testing.
- Severity inflation that makes the team ignore the whole report.
- Fixing the symptom in one endpoint while siblings stay exposed.

## Expected Output

A verified findings report: surface map, confirmed findings with severity,
evidence, and fixes, refuted candidates, and a re-test checklist.

*Original skill written for this catalogue, informed by trending defensive security-audit practice.*
