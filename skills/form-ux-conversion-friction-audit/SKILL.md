---
name: form-ux-conversion-friction-audit
description: Audit signup, checkout or lead forms for friction: field necessity, error handling, autofill, mobile keyboards and trust signals. Use when form completion lags traffic, or before redesigning a key conversion form.
---

# Form UX Conversion Friction Audit

Every field is a tax. The audit's job is proving which fields earn their tax and which are habit.

## Scope and Inputs

- Form URL/flow, analytics on start vs completion and field-level drop-off if available.
- Business need per field: what breaks if it is removed or deferred.
- Devices and browsers your users actually use.

## Workflow

1. **Field-by-field justification.** For each field: who uses this data, when, and what happens if collected later; mark remove/defer/keep.
2. **Error experience.** Inline validation timing, error messages that say how to fix, preserved input after errors, error summary for screen readers.
3. **Autofill and input types.** Correct autocomplete attributes, inputmode for numeric fields, one field per concept (no split phone boxes).
4. **Mobile pass.** Complete the form on a small phone one-handed; check keyboard types, tap targets, sticky submit visibility.
5. **Trust and cost clarity.** Price, commitment and privacy expectations stated before submit; no surprise account creation.
6. **Test plan.** Prioritised changes as experiments with completion rate primary and data-quality guardrails.

## Quality Checks / Verification

- Every remaining field has a named consumer and timing.
- Errors are inline, fixable and never wipe input.
- Autofill works for name/email/address/payment fields.
- Form completable one-handed on a small phone.

## Common Pitfalls

- Asking for company size before showing any value.
- Validating on every keystroke and scolding mid-typing.
- CAPTCHA as the first thing a human meets.

## Expected Output

A friction audit with field decisions, error/autofill fixes and a prioritised experiment plan.

*Informed by conversion-optimisation practice (Dec 2026); written originally.*
