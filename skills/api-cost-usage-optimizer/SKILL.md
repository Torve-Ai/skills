---
name: api-cost-usage-optimizer
description: Reduce AI and API spend without breaking output quality — measure cost per feature, route between cheap and frontier models, use prompt caching and batching, set token budgets and alerts. Use when API bills grow faster than usage, before scaling a feature, or when choosing models for a product.
---

# API Cost and Usage Optimizer

The cheapest model is useless if output quality collapses; the best model is wasteful for trivial tasks. This skill finds where money actually goes, then cuts cost feature by feature with quality guardrails at every step.

## Scope and Inputs

- Inputs: current provider bills or usage exports, the features that call APIs, approximate volumes, and what quality each feature truly needs.
- Define a quality bar per feature before optimising: what counts as a wrong answer, and how it would be detected.
- Works for LLM APIs and metered APIs generally (translation, speech, image, data enrichment).

## Workflow

1. **Measure per feature, not per bill.** Tag or log every call with feature name, model, input/output tokens (or units), and cost. Rank features by total spend and by cost per successful outcome — the two rankings rarely match.
2. **Check the obvious waste first.** Oversized prompts with repeated static context, unnecessarily long outputs, retries multiplying calls, debug traffic in production, and frontier models doing classification or extraction a small model handles fine.
3. **Route models by difficulty.** Send easy, high-volume work (tagging, summarising short text, formatting) to a cheap model; reserve frontier models for hard reasoning or customer-facing quality. Where possible, try cheap first and escalate only on low confidence or validation failure.
4. **Use prompt caching.** Keep stable system prompts and reference material at the front of the prompt so providers can cache them; verify the cache-hit rate in usage reports rather than assuming savings.
5. **Batch what can wait.** Non-urgent jobs (nightly enrichment, bulk classification, report generation) go through batch endpoints where offered, usually at a steep discount, with results reconciled by ID.
6. **Trim tokens deliberately.** Shorten instructions without losing constraints, cap output length to what the UI shows, summarise long histories instead of resending them, and retrieve only the document chunks a question needs.
7. **Set budgets and alerts.** Per-feature daily/monthly token or spend caps, alerts at 50/80/100 percent, and a hard stop or graceful degradation (queue, smaller model, cached answer) instead of an unbounded bill.
8. **Verify quality after every change.** Run a fixed evaluation set of representative inputs before and after each optimisation; ship only if scores hold. Keep the eval set growing with real failure cases.

## Quality Checks

- Cost per feature and per successful outcome is visible on one dashboard or sheet.
- Every model downgrade passed the evaluation set at the agreed quality bar.
- Cache-hit rate and batch share are measured, not assumed.
- Alerts fire in a test, and the hard-stop behaviour is known before it is needed.
- Savings are reported alongside quality scores, never alone.

## Common Pitfalls

- Optimising the unit price while volume quietly doubles.
- Downgrading the model on the one feature users actually judge you by.
- Caching prompts that change every call, paying complexity for nothing.
- No per-feature logging, so nobody can say which launch caused the bill spike.
- Cutting output tokens so aggressively that answers truncate mid-sentence.

## Worked Example: Support Chatbot

- Logging shows 70% of spend is the frontier model answering routine order-status questions.
- Routing: a cheap model classifies intent; order-status and FAQ answers use the cheap model with retrieved facts.
- Escalation: complaints, refunds, and low-confidence classifications go to the frontier model with full history.
- Caching: the long policy document moves into a cached prompt prefix; cache-hit rate monitored weekly.
- Result target: cost per resolved conversation down by half, with the eval set (200 past conversations) scoring the same.

## Decision Rules

- If a feature's output is checked by a human anyway, a cheaper model plus review often beats a frontier model alone.
- If latency allows waiting minutes, batch it; if a user is watching a spinner, do not.
- If quality drops on the eval set, revert that step even if the saving is large — trust is the product.

## Expected Output

A cost breakdown by feature, a ranked list of optimisations with expected savings and quality risk, the routing/caching/batching changes made, budget and alert settings, and before/after evaluation results.

*Original skill written for this catalogue, informed by trending community practice.*
