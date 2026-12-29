---
name: agent-eval-harness-designer
description: Design evaluations for an agent or skill: task set, graders, baselines with/without the skill, regression tracking and cost/latency budgets. Use before claiming an agent improvement works.
---

# Agent Eval Harness Designer

## When to use

Agent changes are shipped on vibes and regressions slip through.

## Inputs to gather first

Agent/skill under test, representative tasks, success criteria, budget per run.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Build 20-50 tasks from real usage, including edge and refusal cases; freeze inputs.
2. Define graders: exact checks where possible, rubric-based judging where not, with examples.
3. Run baseline (no change) vs candidate; report pass rate, cost, latency and failure clusters.
4. Add the suite to CI or a scheduled run; alert on regressions beyond a threshold.
5. Review failures manually each cycle and add new tasks from production misses.

## Verification checklist

- [ ] Baseline and candidate compared on identical tasks.
- [ ] Graders validated against human judgement on a sample.
- [ ] Cost and latency reported beside quality.

## Pitfalls and guardrails

- Do not tune to the eval set until it stops measuring reality.
- Judge models have biases; spot-check their verdicts.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending ECC agent-eval skills, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
