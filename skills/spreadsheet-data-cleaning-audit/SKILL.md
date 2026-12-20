---
name: spreadsheet-data-cleaning-audit
description: Audit and clean messy spreadsheet or CSV data — type inconsistencies, duplicates, missing values, mixed date and number formats — with validation rules and a before/after report. Use before importing data into a CRM, database, accounting tool, or analysis, and whenever a sheet "looks off".
---

# Spreadsheet Data Cleaning Audit

Clean data is a decision, not a cosmetic pass. This skill audits a spreadsheet or CSV, fixes what is safely fixable, flags what needs a human decision, and proves the result with a before/after report — while the original file stays untouched.

## Scope and Inputs

- Inputs: the file (CSV/XLSX), what each column is supposed to contain, the target system or analysis, and any rules (allowed values, required fields, unique keys).
- Always work on a copy. Keep the original read-only so every change can be traced or reverted.
- Agree what "clean" means before editing: which columns are keys, which may be empty, which formats are canonical.

## Workflow

1. **Profile first, edit later.** Count rows and columns; for each column record type mix (numbers stored as text, dates as strings), empty count, distinct values, and min/max or length range. Note encoding problems and stray whitespace.
2. **Check structural issues.** Merged cells, header rows repeated mid-file, blank rows/columns, trailing spaces, inconsistent capitalisation in category columns, and numbers with thousand separators or currency symbols baked in.
3. **Normalise formats.** Convert dates to one unambiguous format (ISO `YYYY-MM-DD`), numbers to plain numeric values, phone numbers and codes to a single pattern, and text categories to a controlled list (trim, consistent case, map synonyms like "BD"/"Bangladesh" to one value).
4. **Handle duplicates deliberately.** Find exact duplicate rows and near-duplicates on the key column. Decide with the owner: keep first, keep most complete, or merge — and record how many were removed and why.
5. **Deal with missing values explicitly.** Distinguish "genuinely unknown" from "should exist". Fill only where a defensible rule exists (for example, a default country); otherwise leave blank and flag. Never invent emails, amounts, or dates.
6. **Validate against rules.** Required fields present, values inside allowed ranges or lists, emails/URLs well-formed, totals that reconcile, dates that are possible (no 31 February, no future birth dates). List every violation with its row reference.
7. **Produce the cleaned file plus a report.** Deliver the cleaned copy and a before/after summary: rows in/out, duplicates removed, values normalised per column, missing values remaining, and unresolved flags needing a decision.

## Quality Checks

- Row count reconciles: original = cleaned + removed, with every removal explained.
- Spot-check a random sample of changed cells against the original.
- Re-run the profile on the cleaned file: one type per column, no stray whitespace, formats uniform.
- Confirm no formula cells were silently converted to wrong values, and leading zeros in codes/IDs survived.
- The original file is byte-identical to what was received.

## Common Pitfalls

- Editing the only copy, so mistakes cannot be undone or audited.
- Letting the spreadsheet auto-convert IDs, phone numbers, or dates into scientific notation or wrong dates.
- Deleting duplicates that were actually legitimate repeat transactions.
- Filling blanks with averages or guesses without saying so.
- Cleaning only what is visible and missing hidden sheets, filters, or extra columns.

## Worked Example: Customer List Import

- Profile finds 4,200 rows; 310 emails have trailing spaces, 96 phone numbers lost their leading zero, dates mix `12/03/2026` and `2026-03-12`.
- Normalise: trim all text, convert dates to ISO after confirming day/month order with the owner, restore phone format as text.
- Duplicates: 58 rows share an email; keep the most complete row, list the merged IDs in the report.
- Missing: 140 rows lack a city — left blank and flagged, not guessed.
- Validation: 12 emails fail format checks and are returned for correction before import.

## Decision Rules

- If a fix could change meaning (ambiguous dates, merged duplicates), ask the owner; never guess silently.
- If a column is an identifier, store and export it as text so leading zeros and long numbers survive.
- If more than a few percent of rows fail validation, send the file back rather than cleaning around a broken source.

## Expected Output

A cleaned file, a before/after audit report with counts per fix type, and a short list of unresolved items that need the owner's decision before import or analysis.

*Original skill written for this catalogue, informed by trending community practice.*
