---
name: design-token-theme-migration
description: Migrate a UI to design tokens and themes: token taxonomy, semantic naming, dark mode, and component-by-component adoption without a big-bang rewrite. Use when colours and spacing are hard-coded across a codebase or a rebrand/dark-mode request lands.
---

# Design Token Theme Migration

Tokens are a contract between design and code. Name by purpose, not by colour, or dark mode will rename your whole system.

## Scope and Inputs

- Codebase/framework, current styling approach and component inventory.
- Brand palette, typography, spacing scale; dark mode or multi-brand needs.
- Design tool source of truth, if any.

## Workflow

1. **Audit current values.** Extract hard-coded colours, spacing, radii and shadows; cluster near-duplicates to find the de facto system.
2. **Token taxonomy.** Primitive tokens (raw values) under semantic tokens (surface, text-primary, border-danger); components consume semantic only.
3. **Theme mapping.** Each theme (light, dark, brand variants) assigns primitives to semantics; check contrast pairs per theme.
4. **Incremental adoption.** Migrate by component family behind visual-regression tests; ban new hard-coded values with lint rules from day one.
5. **Build pipeline.** Single token source generating CSS variables/platform files; version and changelog token changes like an API.
6. **Deprecation path.** Old values mapped to tokens, codemods where safe, and a burn-down list until hard-coded values reach zero.

## Quality Checks / Verification

- Components reference semantic tokens only.
- Dark theme passes contrast checks on text/surface pairs.
- Lint blocks new hard-coded colour/spacing values.
- Token changes ship through one generated pipeline.

## Common Pitfalls

- Naming tokens blue-500 and using them as text colour in dark mode.
- Big-bang rewrite that stalls halfway with two systems.
- Tokens defined in design tool and code separately, drifting.

## Expected Output

A token taxonomy, theme maps, migration burn-down and lint/pipeline setup.

*Informed by trending design-system workflows (Dec 2026); written originally.*
