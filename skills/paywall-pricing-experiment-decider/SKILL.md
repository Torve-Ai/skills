---
name: paywall-pricing-experiment-decider
description: Decide whether to ship, hold or roll back a paywall or pricing change using conversion, revenue per user and guardrail metrics, with the money impact stated plainly. Use for subscription apps and SaaS pricing tests.
---

# Paywall Pricing Experiment Decider

## When to use

A pricing or paywall experiment has run and the team must decide, not just report.

## Inputs to gather first

Experiment variants, sample sizes, conversion, revenue per user, refund and churn guardrails, and run dates.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. State the decision question and the pre-agreed ship threshold before looking at results.
2. Compute conversion and revenue per user per variant with confidence intervals; check sample ratio mismatch and novelty effects.
3. Price the outcome: expected monthly revenue change at current traffic, minus refund/churn guardrail movement.
4. Segment by platform, country and new versus returning users to find harm hidden in the average.
5. Recommend ship, hold for more data, or roll back, with the exact metric that would change the decision.

## Verification checklist

- [ ] No decision on underpowered data; state the detectable effect size.
- [ ] Guardrails (refunds, complaints, churn) checked, not just conversion.
- [ ] Money impact shown per month and per 1,000 users.

## Pitfalls and guardrails

- Do not cherry-pick the best-looking segment as the headline.
- Dark patterns that lift conversion but raise refunds are a rollback signal.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending paywall-expert agent skills in December 2026 rankings. Written originally for the Torve AI catalog; no third-party skill text copied.
