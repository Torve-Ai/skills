---
name: finance-scenario-model-reviewer
description: Review a financial scenario model for structure, assumptions, sensitivity and decision usefulness: base/bull/bear cases, drivers, and break-even logic. Use when a founder or operator has a spreadsheet forecast and wants to know what it really says and where it is fragile. Not financial advice.
---

# Finance Scenario Model Reviewer

A model is an argument with numbers. Review the argument: which assumptions carry the conclusion, and how wrong can they be before it breaks?

## Scope and Inputs

- The model file or structure, decision it informs, time horizon.
- Key drivers and where assumption values came from.
- Actuals history to sanity-check growth and margin assumptions.

## Workflow

1. **Structure check.** Inputs separated from calculations, one driver per row, no hard-coded numbers inside formulas, units and periods labelled.
2. **Assumption audit.** List the 5-8 assumptions that matter most; compare each with history, market data or contracts; flag optimism without evidence.
3. **Scenario design.** Base, bull and bear cases vary drivers coherently (not everything good at once); probabilities or at least plausibility noted.
4. **Sensitivity.** One-way sensitivity on top drivers and a break-even: what value of the key driver makes the decision flip?
5. **Cash reality.** Profit versus cash timing, working capital, capex and financing needs; the month cash goes negative is named.
6. **Decision summary.** What the model supports, what would change the answer, and which assumption to validate first in the real world.

## Quality Checks / Verification

- Top assumptions are listed with sources and plausibility.
- Scenarios are coherent stories, not uniform +/-10%.
- Break-even driver values are explicit.
- Cash low point and timing are identified.

## Common Pitfalls

- Precision theatre: five decimal places on guessed inputs.
- Growth and margin both improving forever with no investment.
- Hiding the assumption that carries the whole conclusion.

## Expected Output

A model review memo: structure findings, assumption audit, scenarios, sensitivities and the decision it supports.

*Informed by trending finance-ops skills (Dec 2026); written originally. Educational review, not regulated financial advice.*
