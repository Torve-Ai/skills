---
name: framer-motion-spring-system
description: Define a spring-based motion system for React apps with Framer Motion: layout animations, gestures, page transitions and shared-element moves. Use when UI animation feels inconsistent, bouncy in the wrong places, or janky on layout changes.
---

# Framer Motion Spring System

Consistency beats cleverness: three spring presets used everywhere feel more premium than thirty custom tweens.

## Scope and Inputs

- React app, components/flows to animate, design-system constraints.
- Brand feel: snappy, soft, playful; performance targets.
- Reduced-motion requirements.

## Workflow

1. **Preset tokens.** Define named springs (e.g. snappy, gentle, bouncy) with stiffness/damping values and rules for where each is allowed.
2. **Layout animation.** Use layout props for reordering/expanding elements; guard against animating large lists and measure frame rate.
3. **Gestures.** Drag, hover and tap states with the same presets; constraints and elastic values set so gestures feel physical, not rubbery.
4. **Page and shared-element transitions.** AnimatePresence for route changes, layoutId for shared elements; keep exits faster than entrances.
5. **Reduced motion.** useReducedMotion to swap springs for fades or instant states; never remove feedback entirely.
6. **Audit.** Search the codebase for one-off durations/easings and replace with tokens; document the system for the team.

## Quality Checks / Verification

- All animation uses named presets; no stray durations remain.
- Layout animations hold 60fps on target devices.
- Reduced-motion mode is complete and tested.
- Exits are faster than entrances throughout.

## Common Pitfalls

- Bouncy springs on serious actions like payments or errors.
- Animating width/height where transform would do.
- Presence exits that block navigation or trap focus.

## Expected Output

A motion token set, refactored components, and usage rules for the design system.

*Informed by trending Framer Motion skills (Dec 2026); written originally.*
