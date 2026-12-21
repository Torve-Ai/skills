---
name: core-web-vitals-fix-plan
description: Diagnose and fix Core Web Vitals (LCP, INP, CLS) with field-data-first analysis and a sequenced performance plan. Use when a site is slow on mobile, PageSpeed scores are poor, or rankings and conversions suffer from sluggish pages.
---

# Core Web Vitals Fix Plan

Turn vague "the site is slow" into three measured problems — loading (LCP),
responsiveness (INP), and visual stability (CLS) — each with a named cause
and a fix that can be verified.

## Scope and Inputs

- The URLs or templates that matter, and the main traffic device mix.
- PageSpeed Insights / CrUX field data if available; lab data otherwise.
- Stack details: CMS, hosting, image pipeline, tag manager, ad slots.
- Any recent changes (new theme, plugins, banners) that correlate with drops.

## Workflow

1. **Field data first.** Read 28-day CrUX percentiles per template. Lab scores
   explain causes; field data decides whether users actually suffer.
2. **LCP hunt.** Identify the LCP element. Check its discovery time (is it in
   initial HTML?), server response (TTFB), image size/format, and whether
   fonts or CSS block its paint. Preload only the true LCP asset.
3. **INP hunt.** Find long tasks on interaction: heavy JavaScript bundles,
   third-party scripts, unoptimised event handlers. Measure with a CPU-
   throttled profile, not a desktop on fibre.
4. **CLS hunt.** List every late-loading element: images without dimensions,
   embeds, cookie banners, injected ads, webfont swaps. Reserve space for each.
5. **Third-party budget.** Inventory every external script, its cost, and its
   owner. Defer, facade, or remove anything nobody can justify.
6. **Sequence the fixes.** Quick wins (image sizing, dimensions, preload)
   before structural work (bundle splitting, rendering strategy). Estimate
   the metric movement each fix should produce.
7. **Verify like a user.** Re-measure lab after deploy, then watch field data
   for a full cycle before declaring victory.

## Quality Checks / Verification

- Each metric has a named culprit element or script, with evidence.
- Targets stated: LCP under 2.5 s, INP under 200 ms, CLS under 0.1 at p75.
- No fix trades one vital against another (e.g. preload everything).
- Before/after numbers recorded from the same measurement setup.

## Common Pitfalls

- Chasing a 100 lab score while field data tells a different story.
- Preloading many assets, which delays the one that matters.
- Lazy-loading the LCP image.
- Removing analytics or ads without the owner's explicit agreement.

## Expected Output

Per-template vitals table, culprit analysis for LCP/INP/CLS, a sequenced fix
plan with expected gains, and a verification checklist.

*Original skill written for this catalogue, informed by trending web-performance practice.*
