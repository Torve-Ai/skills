---
name: ui-ux-design-intelligence-system
description: Apply a systematic UI/UX design intelligence pass: choose layout, type scale, colour system, spacing and component patterns from proven design rules matched to product type and audience, then audit the result. Use when building or redesigning an interface that must look professional across platforms.
---

# UI/UX Design Intelligence System

Good interfaces come from matched systems, not taste alone: the right pattern
family for the product type, executed with consistent tokens.

## Workflow
1. **Classify the product.** SaaS dashboard, marketing site, e-commerce,
   mobile utility, game, editorial. Each family has proven layout, density and
   navigation patterns; start from the family, then differentiate.
2. **Design tokens first.** Colour system (brand, neutral ramp, semantic
   success/warning/error, dark-mode pairs), type scale with line heights,
   spacing scale (4/8pt), radius and shadow levels. Every later decision
   references tokens, never one-off values.
3. **Layout and hierarchy.** Grid, max content width, one primary action per
   view, visual hierarchy by size/weight/colour in that order. Check the
   squint test: the main action and heading survive blurring.
4. **Component patterns.** Buttons (primary/secondary/ghost states), forms
   (labels, errors, focus), tables, cards, empty/loading/error states for
   every data view. States are designed, not improvised.
5. **Platform fit.** Touch targets and gestures on mobile, keyboard and hover
   on desktop, safe areas, and responsive breakpoints where layout truly
   changes rather than merely shrinking.
6. **Audit pass.** Contrast ratios, focus visibility, consistent spacing,
   alignment to grid, icon style unity, and copy tone. Score against a
   checklist and fix the worst offenders first.

## Verification
- Tokens cover every colour/size used; no orphan hex values.
- All interactive states (hover, focus, active, disabled, loading) exist.
- Key screens pass contrast and touch-target checks.

## Pitfalls
- Copying a famous product's look without its underlying system.
- Designing only the happy-path, populated, desktop state.
- Trend-chasing (glass, gradients, 3D) that fights the product family.
