---
name: spec-to-ship-lifecycle-planner
description: Run a feature from spec to ship with explicit gates: problem, spec, plan, build, review, test, release, measure. Use when a team or solo builder wants agent-assisted development that does not skip verification or drift from the original problem.
---

# Spec to Ship Lifecycle Planner

Agents speed up typing, not thinking. Gates keep the thinking explicit.

## Scope and Inputs

- Feature/problem statement, users affected, constraints and deadline.
- Codebase, test setup, release process, metrics available.
- Decision maker for scope cuts.

## Workflow

1. **Problem gate.** One paragraph: who hurts, how often, what success looks like in a measurable way. No solution language yet.
2. **Spec gate.** Behaviour spec with examples and edge cases; non-goals listed; open questions resolved or explicitly deferred.
3. **Plan gate.** Smallest shippable slice first, tasks sized to half-days, risks and unknowns spiked before committing.
4. **Build gate.** Tests written with the code, minimal diffs, no unrelated refactors smuggled in.
5. **Review gate.** Independent review pass for correctness, security and spec compliance; findings fixed or consciously accepted.
6. **Ship and measure gate.** Release checklist, rollback path, dashboards/alerts ready, and a review date to compare results against the problem gate.

## Quality Checks / Verification

- Each gate has a written artefact, not just a chat agreement.
- Scope cuts are recorded with reasons.
- Rollback is possible and rehearsed where risk warrants.
- Post-ship review compares outcome to the original metric.

## Common Pitfalls

- Writing code before the problem is measurable.
- Specs that describe implementation instead of behaviour.
- Shipping without a way to know if it worked.

## Expected Output

Gate artefacts from problem to post-ship review, with decisions logged.

*Informed by trending lifecycle engineering skills (Dec 2026); written originally.*
