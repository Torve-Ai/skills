---
name: icon-system-design-audit
description: Design or audit a consistent icon set: grid, stroke, corner radius, optical sizing and naming. Use when a user needs new icons that match an existing product, or an audit of why their current icons look inconsistent.
---

# Icon System Design Audit

Icons fail as a system, not one by one. Fix the grid and rules, then redraw outliers to the rules.

## Scope and Inputs

- Existing icons (SVG preferred), brand guidelines, sizes used in product.
- New icon concepts needed, platforms (web, iOS, Android).
- Style direction: outline, filled, duotone, rounded or sharp.

## Workflow

1. **Inventory.** Collect every icon, note grid size, stroke width, corner radius, padding and naming pattern. Screenshot them at actual use sizes.
2. **Define the system.** One grid (e.g. 24px, 2px padding), one stroke width, one corner radius, terminal style, and rules for filled vs outline states.
3. **Optical corrections.** Circles and triangles need overshoot; dense icons need simplified detail at small sizes. Judge at 16px and 24px, not at 200px.
4. **Redraw outliers.** Fix icons breaking the rules first; for new concepts, sketch three metaphors and pick the one readable without a label.
5. **Export and naming.** Clean SVG paths, consistent viewBox, kebab-case names by meaning not appearance, and a contact sheet for review.
6. **Accessibility.** Icons that act as buttons need labels; meaning must never rely on icon alone for critical actions.

## Quality Checks / Verification

- All icons share grid, stroke and padding; contact sheet looks even at 16px.
- Each icon is recognisable without its label in a quick test.
- SVGs are clean, single-path where possible, consistent viewBox.
- Names describe meaning and follow one convention.

## Common Pitfalls

- Designing at large size and never checking 16px.
- Mixing stroke widths and corner styles across the set.
- Clever metaphors nobody can decode.

## Expected Output

A system spec (grid/stroke/radius), redrawn/new SVG icons, a contact sheet, and naming list.

*Informed by trending icon-design skills (Dec 2026); written originally.*
