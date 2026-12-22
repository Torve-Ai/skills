---
name: gsap-scroll-animation-builder
description: Build scroll-triggered web animations with GSAP and ScrollTrigger: reveals, pinned sections, horizontal scroll and progress indicators. Use when a site needs polished scroll motion that stays smooth and accessible.
---

# GSAP Scroll Animation Builder

Scroll animation should reward scrolling, never punish it. If removing the animation breaks comprehension, the design is wrong.

## Scope and Inputs

- Page/sections to animate, brand motion style, target devices.
- Existing stack and whether GSAP/ScrollTrigger are already loaded.
- Reduced-motion and mobile requirements.

## Workflow

1. **Motion inventory.** List each animated element, trigger point, and purpose (reveal, emphasise, transition). Delete animations with no purpose.
2. **ScrollTrigger setup.** Use start/end positions relative to viewport, scrub only for progress-linked motion, toggle actions for one-shot reveals.
3. **Pinning with care.** Pin sparingly, account for pin spacing, and test resize/refresh mid-page so triggers recalculate correctly.
4. **Performance.** Animate transform and opacity, batch triggers, avoid animating layout properties, and test on a mid-range phone.
5. **Accessibility.** Respect prefers-reduced-motion by disabling scrub/pin effects; content visible without JavaScript.
6. **Cleanup.** Kill triggers on route change/unmount in SPAs; verify no duplicate triggers after navigation.

## Quality Checks / Verification

- Animations trigger at intended scroll positions on desktop and mobile.
- Reduced-motion users get a complete static page.
- No jank or layout shift during scroll on a mid-range phone.
- SPA navigation does not duplicate or leak triggers.

## Common Pitfalls

- Scrubbing everything, making text unreadable while moving.
- Pinning multiple sections until scroll feels hijacked.
- Forgetting refresh after images/fonts load, misaligning triggers.

## Expected Output

Implemented scroll animations with a motion inventory and accessibility fallback.

*Informed by official GSAP skill trends (Dec 2026); written originally.*
