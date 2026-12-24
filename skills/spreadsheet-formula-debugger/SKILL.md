---
name: spreadsheet-formula-debugger
description: Debug spreadsheet formulas systematically: dependency tracing, error taxonomy, array-formula behaviour and audit checks for financial models. Use when a sheet shows errors, wrong totals or circular references and nobody knows which cell started it.
---

# Spreadsheet Formula Debugger

A spreadsheet error is a dependency problem wearing a value costume. Trace precedents before editing anything.

## Scope and Inputs

- The workbook (or a copy), what the correct result should be, platform (Excel/Sheets).
- Which cells are inputs, calculations and outputs, if known.
- Recent changes: new rows, pasted values, renamed sheets.

## Workflow

1. **Reproduce and locate.** Find the first error cell in dependency order; downstream errors are symptoms. Check for errors hidden by IFERROR.
2. **Trace precedents/dependents.** Walk the chain to inputs; look for text-that-looks-like-numbers, blank-vs-zero, and ranges that miss new rows.
3. **Error taxonomy.** #REF! (deleted), #VALUE! (type), #DIV/0! (empty denominator), #N/A (lookup miss), circular refs: each has a distinct fix.
4. **Lookup audit.** Exact-match flags, sorted-range assumptions, duplicate keys returning first match silently.
5. **Structural fixes.** Structured references/tables so ranges grow, named ranges for key inputs, input cells visually separated from formulas.
6. **Model checks.** Add balance/check cells that must be zero, totals cross-footed two ways, and change log for assumptions.

## Quality Checks / Verification

- Root-cause cell identified, not just symptoms patched.
- Ranges include all data rows and grow with tables.
- Check cells prove totals two independent ways.
- Inputs, calculations and outputs are visually distinct.

## Common Pitfalls

- Wrapping everything in IFERROR to hide the problem.
- Hard-coding a corrected total over a formula.
- Fixing one sheet while the same pattern breaks three others.

## Expected Output

A debugged workbook with root-cause notes, structural fixes and check cells.

*Informed by spreadsheet modelling practice (Dec 2026); written originally.*
