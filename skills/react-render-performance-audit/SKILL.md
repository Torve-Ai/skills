---
name: react-render-performance-audit
description: Audit a React app for wasted re-renders, oversized bundles, and slow interactions, then fix the measured hotspots. Use when a React UI feels sluggish, typing lags, or lists stutter on mid-range phones.
---

# React Render Performance Audit

Measure first, memoise second. Most React slowness is a few components
re-rendering too often or shipping too much JavaScript, not a missing
`useMemo` sprinkled everywhere.

## Scope and Inputs

- The slow screens and interactions, and the devices users actually have.
- React version, bundler, and whether server components are in play.
- Access to a production or profiling build for realistic numbers.
- Current bundle size and any performance budget the team has set.

## Workflow

1. **Profile the interaction.** Record a React Profiler session of the slow
   action. Rank components by render count and self-time; note what triggered
   each render (props, state, context, parent).
2. **Find unstable inputs.** Inline objects/arrays/functions passed to memoised
   children, context providers whose value changes every render, and state
   lifted higher than the components that need it.
3. **Fix render scope.** Colocate state, split contexts by change frequency,
   memoise only proven hot components with stable props, and virtualise
   long lists instead of rendering thousands of rows.
4. **Audit the bundle.** Analyse chunk composition: duplicate libraries,
   moment-sized dependencies, code for routes the user has not opened.
   Lazy-load heavy routes and below-the-fold widgets.
5. **Images and fonts.** Right-size images, modern formats, explicit
   dimensions, and font-display settings so paint is not blocked.
6. **Interaction responsiveness.** Break long tasks, defer non-urgent updates
   with transitions, and keep input handlers free of synchronous heavy work.
7. **Re-profile and compare.** Same scenario, same device class, before/after
   numbers for render counts, bundle size, and interaction latency.

## Quality Checks / Verification

- Every optimisation cites a profiler or bundle measurement.
- Before/after numbers recorded from comparable builds and devices.
- No memoisation added without a measured re-render problem.
- Behaviour unchanged: existing tests pass, UI states verified manually.

## Common Pitfalls

- Memoising everything, adding comparison cost and stale-closure bugs.
- Profiling the dev build and optimising numbers users never see.
- Splitting bundles so aggressively that waterfalls replace one download.
- Ignoring third-party scripts that dominate main-thread time.

## Expected Output

A hotspot report with profiler evidence, fixes applied in impact order,
before/after metrics, and a lightweight budget to prevent regressions.

*Original skill written for this catalogue, informed by trending frontend-performance practice.*
