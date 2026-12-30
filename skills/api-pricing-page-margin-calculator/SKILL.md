---
name: api-pricing-page-margin-calculator
description: Calculate API resale pricing with real margins: provider cost, cache/batch discounts, payment fees, support load, abuse buffer and tier design. Use when pricing token or API access for customers.
---

# API Pricing Page Margin Calculator

## When to use

Prices should cover true cost at real usage patterns, not best case.

## Inputs to gather first

Provider price list, expected usage mix, payment fees, support costs, target margin.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Model cost per million tokens by model with input/output mix from real logs.
2. Add payment fees, failed-payment loss, support time and abuse/fraud buffer.
3. Design tiers that reward commitment without undercutting heavy users.
4. Stress-test: what if usage is 3x or one model price rises 30%?
5. Publish pricing with clear limits, overage rules and a change notice policy.

## Verification checklist

- [ ] Margin positive under stress scenarios.
- [ ] Fees and buffers included, not just token cost.
- [ ] Tier limits enforceable in code.

## Pitfalls and guardrails

- Provider prices change; review margins monthly.
- Do not sell unlimited plans against metered costs.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

AI API business practice. Written originally for the Torve AI catalog; no third-party skill text copied.
