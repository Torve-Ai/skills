---
name: incremental-rust-rewrite-planner
description: Plan a piece-by-piece Rust rewrite of an existing service or tool: seam finding, FFI/boundary strategy, parity tests and rollout. Use when a team wants Rust's safety/performance without a big-bang rewrite that stalls. Works for other target languages with the same method.
---

# Incremental Rust Rewrite Planner

Rewrites fail at the boundary, not in the new code. Plan the seams and the parity proof before writing Rust.

## Scope and Inputs

- Existing system, language, pain points driving the rewrite (safety, performance, hiring).
- Hot paths and risky modules; test coverage today.
- Deployment shape: binary, library, service, WASM.

## Workflow

1. **Justify and scope.** Name the measurable win (latency, memory, crash class eliminated) and the smallest slice that proves it; no rewrite without a metric.
2. **Find seams.** Identify modules behind clean interfaces: parsers, codecs, compute kernels, CLI cores. Strangler pattern over big-bang.
3. **Parity harness.** Golden tests and property tests capturing current behaviour, including bugs that clients depend on; fuzz inputs at the boundary.
4. **Boundary design.** FFI or process boundary with explicit data ownership, error mapping and panic containment; avoid chatty cross-boundary calls.
5. **Incremental rollout.** Shadow mode comparing outputs, then percentage rollout behind a flag, with instant rollback to the old path.
6. **Expand or stop.** Review the metric after the first slice; expand module by module only while the win holds.

## Quality Checks / Verification

- First slice has a measurable success metric and a rollback path.
- Parity tests pass against old behaviour, including edge cases.
- Boundary ownership and error handling are explicit.
- Shadow comparison shows output equivalence before cutover.

## Common Pitfalls

- Rewriting the whole system before anything ships.
- Discovering undocumented behaviour only after cutover.
- Unsafe code sprinkled to silence the borrow checker without review.

## Expected Output

A rewrite plan: slice order, seam/boundary design, parity test strategy and rollout gates.

*Informed by trending incremental-rewrite skills (Dec 2026); written originally.*
