---
name: agent-harness-performance-tuner
description: Tune an AI agent harness (the scaffolding around the model: context assembly, tools, memory, retries, verification) for reliability and cost: instrument runs, find failure modes, and adjust one lever at a time. Use when an agent setup feels flaky, expensive or forgetful.
---

# Agent Harness Performance Tuner

Most agent failures are harness failures: bloated context, vague tools, no
verification step, memory that recalls noise. Tune the scaffolding before
blaming or swapping the model.

## Workflow
1. **Instrument.** Log per run: task, model, tokens in/out, tool calls,
   retries, wall time, outcome (success/failure type), and where a human had
   to intervene. No tuning without this baseline.
2. **Failure taxonomy.** Classify the last 30-50 runs: context overflow,
   wrong tool choice, tool misuse, hallucinated state, premature stop,
   loop/no-progress, format breakage, permission stall. Fix the biggest class
   first.
3. **Levers, one at a time.**
   - Context: trim instructions, load references on demand, summarise history
     with anchors (IDs, decisions) preserved.
   - Tools: fewer, sharper tools with examples; structured errors the model
     can act on; read-before-write enforced by design.
   - Memory: store decisions and facts with provenance; recall by relevance,
     not everything; expire stale entries.
   - Verification: self-check step, tests/readback after writes, stop
     conditions that require evidence of completion.
   - Retries: bounded, with changed strategy, never identical re-runs.
4. **Eval harness.** A fixed set of representative tasks with success checks.
   Every tuning change runs the set; keep changes that improve success rate
   or cost-per-success, revert the rest.
5. **Cost view.** Report cost per successful task, not per run; a cheaper
   model with triple retries is not cheaper.

## Verification
- Baseline vs tuned metrics on the same eval set, same model.
- Failure taxonomy re-counted after changes; no class silently worsened.
- Rollback path for harness config kept versioned.

## Pitfalls
- Changing model, prompt and tools simultaneously, then guessing what helped.
- Optimising for demo tasks instead of the real workload distribution.
- Memory that stores everything and recalls confidently wrong details.
