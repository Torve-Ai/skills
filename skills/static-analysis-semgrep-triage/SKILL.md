---
name: static-analysis-semgrep-triage
description: Triage static-analysis findings (Semgrep, CodeQL or similar) on your own codebase: confirm real issues, suppress false positives with reasons, and fix by risk. Use when a scan produces hundreds of findings and a team needs a defensible path to zero criticals.
---

# Static Analysis Semgrep Triage

A scanner finding is a hypothesis. Triage turns hypotheses into verified fixes or documented dismissals.

## Scope and Inputs

- Repository you own or are authorised to review, scanner output (SARIF/JSON).
- Language/framework, deployment context, data sensitivity.
- Existing suppressions and the team's severity policy.

## Workflow

1. **Group before judging.** Cluster findings by rule and pattern; one systemic pattern often explains most of the count.
2. **Verify reachability.** For each cluster, trace whether untrusted input actually reaches the sink, and what auth/validation sits in between. Mark confirmed, plausible, or false positive.
3. **Fix by risk.** Injection, auth bypass and secret exposure first; apply the framework's safe API (parameterised queries, output encoding) rather than hand-rolled sanitising.
4. **Suppress with receipts.** False positives get inline suppressions with a reason and reviewer; never blanket-disable a rule to make the dashboard green.
5. **Add regression tests.** Each confirmed fix gets a test that fails on the old code path where practical.
6. **Tune the ruleset.** Promote noisy rules to audit-only, add custom rules for patterns found in review, and gate CI on new criticals only.

## Quality Checks / Verification

- Every critical/high finding is confirmed, fixed, or suppressed with a written reason.
- Fixes use framework-safe APIs, not ad-hoc escaping.
- CI fails on new critical findings, not on the historical backlog.
- Suppression list is reviewable in one place.

## Common Pitfalls

- Treating scanner severity as real-world risk without reachability.
- Suppressing to hit a number before an audit.
- Fixing the flagged line while the same pattern lives elsewhere.

## Expected Output

A triage report by cluster, fixes with tests, documented suppressions, and a tuned CI gate.

*Defensive use only, on code you own or are authorised to review. Informed by trending AppSec skill packs (Dec 2026); written originally.*
