---
name: micro-interaction-motion-spec-designer
description: Specify micro-interactions — hover, press, toggle, modal, toast — with durations, easing and reduced-motion behaviour developers can implement exactly. Use when motion feels off but nobody can say why.
---

# Micro-Interaction Motion Spec Designer

## When to use

When motion feels off but nobody can say why.

## Inputs to gather first

- The component list and their states
- Existing motion values in the codebase, if any
- Performance constraints and reduced-motion policy

## Workflow

### 1. Classify by purpose

Feedback (press), orientation (modal in/out), continuity (shared element) or delight. Purpose decides duration: feedback is fastest, orientation can breathe.

### 2. Fix a small value set

Define three durations and two easing curves for the whole product. Per-component invention is why motion feels incoherent.

### 3. Specify the full state path

Enter, exit, interruption and reversal behaviour. An animation that cannot be interrupted gracefully will feel broken under fast clicking.

### 4. Respect reduced motion

Provide the reduced-motion variant per interaction: fade or instant, never vestibular triggers. Test with the OS setting on.

### 5. Hand off testable specs

Deliver values, curves and triggers in a table developers can implement and QA can verify, not adjectives like 'snappy'.

## Verification checklist

- [ ] Every interaction has duration, easing and trigger specified
- [ ] Value set is small and shared across components
- [ ] Interruption/reversal behaviour defined
- [ ] Reduced-motion variant exists and is tested

## Pitfalls

- Bouncy easing on serious or destructive actions
- Animations that block input until they finish
- Delight motion on elements users touch fifty times a day

## Source note

Written originally for the Torve AI catalog, inspired by current trending practice: Trending design-engineering motion skills. No third-party text is copied; verify licences before reusing any external material.
