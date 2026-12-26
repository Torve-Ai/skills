---
name: security-finding-false-positive-verifier
description: Defensively verify security audit findings before fixing: reproduce each finding in a safe environment, trace data flow to confirm exploitability in your own codebase, and classify true positive, false positive or hardening-only. Use after SAST, dependency or AI security audits that produce long finding lists.
---

# Security Finding False-Positive Verifier

Audit tools over-report. Fixing false positives wastes sprints; ignoring true
positives because the list looked noisy is worse. Verify each finding with
evidence before it enters the backlog. Defensive use only, on code you own or
are authorised to test.

## Workflow
1. **Normalise findings.** Dedupe by root cause, attach file/line, CWE or
   category, and the tool's claimed data flow.
2. **Trace the flow.** For each finding, follow source to sink in the actual
   code: is user input really reaching the sink, what sanitisation, encoding,
   auth checks or framework protections sit between, and is the code path
   reachable in production configuration?
3. **Safe reproduction.** Where feasible, prove it in a local/staging copy
   with a harmless test case (unit test or request against your own staging),
   never against systems you do not own. A failing-then-passing test is the
   gold standard.
4. **Classify.**
   - True positive: reachable and exploitable; severity from impact and
     exposure, not the tool's default.
   - False positive: flow broken by validation/encoding/unreachability; record
     the exact reason so the next audit does not re-litigate it.
   - Hardening: not exploitable today, worth fixing cheaply (defence in depth).
5. **Fix and regress.** Patch true positives at the root cause, add the
   reproduction as a regression test, re-run the scanner to confirm closure.
6. **Suppress with receipts.** Tool suppressions include the verification
   note and date; blanket suppressions are forbidden.

## Verification
- Every closed finding has a classification and evidence link.
- Regression tests fail on the old code and pass on the fix.
- Scanner re-run shows true positives gone, suppressions justified.

## Pitfalls
- "The framework handles it" without checking the actual configuration.
- Verifying in production with real user data; use staging and synthetic data.
- Severity inflation from tools drowns the two findings that matter.
