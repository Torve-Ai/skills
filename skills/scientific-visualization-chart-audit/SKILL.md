---
name: scientific-visualization-chart-audit
description: Audit scientific charts and figures for honesty and clarity: scales, uncertainty, colour, and reproducibility. Use when preparing figures for a paper, report, or dashboard where a misleading chart would mislead decisions.
---

# Scientific Visualization Chart Audit

A chart is an argument. Audit whether the visual argument matches the data argument.

## Scope and Inputs

- Data behind the figure, draft chart, intended audience and claim.
- Journal/house style, colour-vision and print constraints.
- Analysis code or notebook, if reproducibility is in scope.

## Workflow

1. **Claim first.** Write the one sentence the figure must prove; remove panels and series that do not serve it.
2. **Scales and baselines.** Check axis truncation, log vs linear choices, dual axes, and whether bar lengths start at zero where length encodes value.
3. **Uncertainty shown.** Error bars/intervals defined in the caption (SD, SE, or CI), sample sizes stated, and individual points shown where n is small.
4. **Colour and encoding.** Colourblind-safe palette, no rainbow for ordered data, direct labels instead of legend hunting where space allows.
5. **Annotation honesty.** No cherry-picked ranges without disclosure; outliers shown or their exclusion stated with reason.
6. **Reproducibility.** Figure regenerates from data plus code in one run; caption states data source, n, and statistical test where used.

## Quality Checks / Verification

- The figure's visual emphasis matches the statistical evidence.
- Uncertainty and n are visible or stated in the caption.
- Palette passes colourblind simulation and greyscale print.
- Figure rebuilds from source data without manual edits.

## Common Pitfalls

- Truncated axes exaggerating small effects.
- Error bars with no definition.
- Smoothing or binning choices that invent patterns.

## Expected Output

An audited figure set, a caption checklist, and notes on any data-display decisions.

*Informed by trending scientific-visualisation skills (Dec 2026); written originally.*
