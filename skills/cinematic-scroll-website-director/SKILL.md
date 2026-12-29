---
name: cinematic-scroll-website-director
description: Build cinematic scroll-driven websites where scrolling plays the story: pinned scenes, parallax layers, text reveals and a performance budget. Use for product launches, portfolios and brand stories that must feel like a film, not a page.
---

# Cinematic Scroll Website Director

## When to use

A landing page should unfold as a film as the visitor scrolls.

## Inputs to gather first

Brand assets, story beats, target devices, and performance budget (LCP/CLS limits).

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Storyboard 4-7 scroll scenes, each with one message and one visual change.
2. Build with semantic sections first so content works without JavaScript or with reduced motion.
3. Animate transform/opacity only; pin sparingly; preload hero media and lazy-load the rest.
4. Test scroll on a mid-range phone: no jank, no trapped scrolling, text never clipped.
5. Ship with prefers-reduced-motion fallback and a static summary for SEO crawlers.

## Verification checklist

- [ ] Content readable with animation disabled.
- [ ] No layout shift during scroll scenes.
- [ ] Mobile scroll stays smooth at 60fps target.

## Pitfalls and guardrails

- Do not hijack scroll speed or block keyboard navigation.
- Heavy video backgrounds need poster frames and data-saver respect.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending cinematic-scroll website skills, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
