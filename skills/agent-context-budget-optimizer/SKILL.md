---
name: agent-context-budget-optimizer
description: Reduce agent context waste: audit what fills the window, summarise or externalise state, trim tool output and set retrieval rules. Use when long agent sessions get slow, expensive or forgetful, or when designing a harness that must run for hours.
---

# Agent Context Budget Optimizer

Context is a budget, not a bucket. Spend it on decisions and current state, not on raw dumps.

## Scope and Inputs

- Agent/harness in use, model context size, typical task length.
- Where state lives now: prompts, files, memory, tool outputs.
- Failure symptoms: forgetting, repetition, cost, latency.

## Workflow

1. **Measure the fill.** Log approximate tokens by source: system prompt, history, tool results, retrieved docs, generated code. Find the top two hogs.
2. **Externalise state.** Move durable facts (decisions, file map, open tasks) into a small state file the agent re-reads, instead of carrying them in history.
3. **Summarise at checkpoints.** At phase boundaries, replace raw history with a structured summary: goal, done, decisions, next step, pointers to artefacts.
4. **Trim tool output.** Cap logs, grep instead of cat, return diffs not whole files, and make tools answer the question asked rather than dumping.
5. **Retrieval rules.** Fetch on demand with tight queries; never preload whole repos or doc sets 'just in case'.
6. **Verify no quality loss.** Re-run a representative task with the lean setup and compare outcome, turns and cost against the baseline.

## Quality Checks / Verification

- Token use per task drops measurably with equal or better outcomes.
- State file alone lets a fresh session resume the work.
- No tool returns unbounded output into context.
- Summaries preserve decisions and open questions, not just topics.

## Common Pitfalls

- Summarising so aggressively that constraints and decisions vanish.
- Keeping everything 'for safety' until the window chokes.
- Optimising tokens while ignoring latency and error rates.

## Expected Output

A context audit, state-file template, tool-output caps, and before/after cost and quality numbers.

*Informed by trending context-mode and agent-harness skills (Dec 2026); written originally.*
