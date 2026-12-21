---
name: mobile-app-design-system-builder
description: Build a coherent mobile app design system — tokens, typography, components, and states — that a developer can implement directly. Use when starting a new app, redesigning an inconsistent one, or handing design to engineering.
---

# Mobile App Design System Builder

A design system is a set of decisions made once so every screen stops
re-deciding them. Produce tokens and components an engineer can build from
without guessing.

## Scope and Inputs

- App purpose, platforms (iOS/Android/both), and brand assets if any.
- Core screens and flows the system must cover first.
- Existing UI to preserve or replace, and the implementation stack.
- Accessibility requirements: text scaling, contrast, touch target sizes.

## Workflow

1. **Foundations.** Define colour tokens by role (surface, primary, error,
   success) with light and dark values; check contrast pairs numerically.
2. **Typography scale.** One or two type families, a size/weight scale tied
   to roles (display, title, body, caption), and line heights that survive
   large-text settings.
3. **Spacing and shape.** A 4/8-point spacing scale, corner-radius tokens,
   and elevation/shadow rules used consistently instead of per-screen values.
4. **Core components.** Buttons, inputs, cards, lists, tabs, sheets, dialogs —
   each with default, pressed, disabled, loading, and error states specified.
5. **Iconography and imagery.** One icon style and grid, image aspect ratios,
   and empty-state illustration guidance.
6. **Motion.** Duration and easing tokens, which transitions exist, and a
   reduced-motion fallback for every animation.
7. **Apply to real screens.** Build the three most important screens purely
   from system parts; any one-off value needed is a missing token — add it
   to the system or remove the need.
8. **Handover.** Export tokens in the stack's format (CSS variables, Swift,
   Kotlin, or JSON) with naming engineers can autocomplete.

## Quality Checks / Verification

- Every colour pair used for text passes WCAG AA contrast.
- Touch targets at least 44 pt; text survives 200% scaling without clipping.
- Sample screens use only system tokens and components, zero one-offs.
- Dark mode is designed, not inverted by accident.

## Common Pitfalls

- Designing components nobody needs while core screens lack states.
- Colour tokens named by appearance ("blue-500") instead of role.
- Forgetting loading, empty, and error states until development.
- A beautiful system that ignores platform conventions users expect.

## Expected Output

Token tables with values, component specifications with all states, three
reference screens built from the system, and developer-ready token exports.

*Original skill written for this catalogue, informed by trending mobile-design practice.*
