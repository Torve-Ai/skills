---
name: llm-eval-regression-suite
description: Build a small, repeatable evaluation suite for an LLM feature: golden cases, scoring rubrics, judge calibration and regression gates. Use when a team changes prompts or models and needs to know whether quality actually improved or silently broke.
---

# LLM Eval Regression Suite

If you cannot measure it, every prompt change is a coin flip dressed as progress.

## Scope and Inputs

- Feature and its failure modes; example inputs, ideally real ones.
- What good output looks like; who can label a seed set.
- Release process: where a gate could block a bad change.

## Workflow

1. **Failure taxonomy.** List the ways output can be wrong: format, facts, tone, refusal, leakage, cost/latency. Each becomes a test category.
2. **Golden set.** Collect 30-100 cases covering common, edge and adversarial inputs; store expected behaviour, not just expected text.
3. **Scoring.** Mix deterministic checks (schema, contains, length) with rubric-based judging; calibrate any LLM judge against human labels on a sample.
4. **Baseline run.** Score the current prompt/model; record per-category results so regressions are visible, not averaged away.
5. **Gate the change.** New prompt/model must not drop any critical category beyond an agreed threshold; review diffs on failed cases manually.
6. **Grow from production.** Add real failures (sanitised) to the suite monthly; retire cases that no longer reflect the product.

## Quality Checks / Verification

- Suite runs in minutes and gives per-category scores.
- Judge agrees with human labels on the calibration sample within agreed bounds.
- A deliberately broken prompt is caught by the gate.
- Cases cover edge and adversarial inputs, not only happy paths.

## Common Pitfalls

- Averaging scores so a critical failure hides inside a good mean.
- Golden answers so rigid that better phrasing fails.
- Evaluating once at launch and never again.

## Expected Output

A versioned eval set, scoring code/rubrics, baseline report and a release-gate rule.

*Informed by trending agent-evaluation practice (Dec 2026); written originally.*
