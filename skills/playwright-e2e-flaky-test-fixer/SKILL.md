---
name: playwright-e2e-flaky-test-fixer
description: Diagnose and fix flaky Playwright end-to-end tests by removing timing races, brittle selectors, and shared-state coupling. Use when CI passes locally but fails intermittently, or when a suite is being quarantined instead of fixed.
---

# Playwright E2E Flaky Test Fixer

Flakiness is a bug in the test or the app, never weather. Find the race,
prove it, and remove it instead of adding retries and sleeps.

## Scope and Inputs

- The failing test files and recent CI failure traces/screenshots.
- How the app is seeded: fixtures, test users, shared database or not.
- Playwright config: workers, retries, timeouts, base URL, web server setup.
- Whether failures cluster on one browser, viewport, or time of day.

## Workflow

1. **Reproduce on demand.** Run the suspect test in a loop with parallel
   workers and CPU throttling until it fails locally; capture the trace.
2. **Classify the failure.** Timing race (element not ready), selector
   ambiguity, animation interference, network variance, or state leaking
   from another test. The trace timeline usually names it.
3. **Replace sleeps with conditions.** Remove `waitForTimeout`; use
   auto-waiting assertions (`expect(locator).toBeVisible()`) and wait for
   the specific response or state the test actually depends on.
4. **Fix selectors.** Prefer role/label/test-id locators over CSS paths and
   text that marketing copy changes. Scope locators to a container.
5. **Isolate state.** Unique users/data per test, no ordering assumptions,
   cleanup that runs even on failure. Parallel-safe by construction.
6. **Stabilise the environment.** Freeze animations in test mode, mock only
   truly external services, and pin time/randomness where the UI shows them.
7. **Prove the fix.** Run the fixed test 20+ times in parallel; keep retries
   at zero for it during proof, then restore suite policy.

## Quality Checks / Verification

- Root cause stated in one sentence, with trace evidence.
- No fixed sleeps remain in the repaired test.
- 20 consecutive parallel runs pass.
- The test still fails when the feature is deliberately broken.

## Common Pitfalls

- Raising timeouts and retries to hide the race instead of fixing it.
- Waiting for network idle on pages with polling or websockets.
- Sharing one test account across parallel workers.
- Asserting on implementation details that change every redesign.

## Expected Output

Root-cause note per flaky test, the repaired test code, proof-run results,
and any app-side bugs the flakiness was masking.

*Original skill written for this catalogue, informed by trending browser-testing practice.*
