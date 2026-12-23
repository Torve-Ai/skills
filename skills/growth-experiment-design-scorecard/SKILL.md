---
name: growth-experiment-design-scorecard
description: Design growth experiments with a hypothesis, primary metric, guardrails, sample-size sanity and a pre-written decision rule. Use when a team runs A/B tests or marketing experiments and wants results that actually change decisions.
---

# Growth Experiment Design Scorecard

An experiment without a decision rule written in advance is just an expensive opinion generator.

## Scope and Inputs

- Growth lever and funnel stage; current baseline metrics and traffic.
- What can be changed and shipped quickly; engineering/design capacity.
- Metrics available and their reliability.

## Workflow

1. **Hypothesis format.** Because [insight], changing [X] for [audience] will move [primary metric] by [direction/size]; write the insight source.
2. **Metric selection.** One primary metric, two or three guardrails (revenue, refunds, latency, unsubscribes), and no metric shopping after results.
3. **Power sanity.** Estimate sample size and duration from baseline and minimum detectable effect; if traffic cannot power it, redesign as a bigger swing or a qualitative test.
4. **Variant design.** Variants differ in one meaningful way; control is the real current experience; novelty and seasonality noted.
5. **Decision rule.** Pre-write ship/kill/iterate thresholds and what happens on a null result; assign the decision owner and date.
6. **Readout.** Report effect size with uncertainty, guardrail movement, segment checks limited to pre-declared ones, and the decision taken.

## Quality Checks / Verification

- Hypothesis, primary metric and decision rule exist before launch.
- Duration/sample estimate shows the test can detect the claimed effect.
- Guardrails are reported alongside the primary metric.
- Readout ends with a decision, not just charts.

## Common Pitfalls

- Peeking daily and stopping on the first significant-looking day.
- Testing five changes at once and crediting the favourite.
- Declaring victory on a secondary metric after the primary is flat.

## Expected Output

An experiment scorecard: hypothesis, metrics, power estimate, variants, decision rule and readout template.

*Informed by trending growth-experiment skill packs (Dec 2026); written originally.*
