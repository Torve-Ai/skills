---
name: ui-taste-art-direction
description: Give frontend work deliberate art direction instead of a generic AI-generated look. Use when building or restyling a website, landing page, dashboard, or app screen, especially when the result must feel designed for a specific brand and audience.
---

# UI Taste and Art Direction

Generic is a choice, and usually the wrong one. Before writing
markup, decide what this interface should feel like, for whom,
and which visual decisions will carry that feeling.

## Scope and inputs

- Inputs: product/brand, audience, page purpose, existing brand
  assets (logo, colours, fonts), and 2–3 reference sites the user
  likes or hates.
- Output: a short art-direction brief plus the built/restyled UI
  following it. If only advice is asked, deliver the brief alone.
- Accessibility is a floor, not a style: contrast, focus states,
  and readable sizes are never traded away for looks.

## Workflow

1. **Name the feeling in three words.** E.g. "calm, precise,
   trustworthy" or "loud, playful, street". Every later choice
   must argue for these words or be cut.
2. **Analyse references, do not copy them.** For each reference,
   extract principles: type scale, colour temperature, density,
   corner radius, motion speed, imagery style. Note what to
   borrow and what to deliberately avoid.
3. **Set typography first.** Choose one display face and one text
   face with a real hierarchy (sizes, weights, line-height,
   letter-spacing). Type carries more identity than decoration.
   Avoid defaulting to the same geometric sans for everything.
4. **Build a restrained palette.** One primary, one accent, and
   neutrals with a temperature (warm or cool, not both). Define
   surface, text, muted, border, success, and danger roles.
   Check contrast ratios for text on every surface.
5. **Define spacing and shape.** Pick a spacing scale and stick
   to it; decide density (airy vs compact) from the audience and
   task. Choose one corner-radius language and one shadow style.
6. **Direct imagery and iconography.** Photography, illustration,
   or abstract — pick one world and stay in it. Icons share one
   stroke weight and style. No random stock-photo collage.
7. **Choreograph motion.** Motion should explain (where things
   came from, what changed), not decorate. Set durations and
   easing; respect reduced-motion preferences; keep hover states
   subtle and consistent.
8. **Build one screen, then judge it.** Compare against the
   three feeling words and the references. Fix the loudest
   mismatch first, then roll the system out to other screens.

## Anti-patterns to avoid

- Purple-to-blue gradients as a substitute for a palette.
- Identical rounded cards in a grid for every kind of content.
- Centred everything, oversized hero text, and three feature
  boxes with generic icons.
- Glassmorphism, glow, and blur applied because they look
  "modern" rather than because they mean something.
- Emoji as interface icons; mixed icon styles on one screen.
- Lorem-ipsum thinking: real copy lengths change every layout.

## Quality checks

- A stranger can describe the brand feeling from one screenshot.
- Type hierarchy is obvious at a glance; body text is comfortable.
- Colour roles are consistent; no one-off hex values creep in.
- Spacing follows the scale; alignment is exact, not eyeballed.
- Interactive states (hover, focus, active, disabled) all exist.
- It still works at mobile width and with reduced motion.

## Expected output

A brief (feeling words, type, palette with roles, spacing/shape,
imagery, motion rules, anti-patterns for this project) and UI
built to it, with a short note on the key taste decisions made.

*Original skill written for this catalogue, informed by trending community practice: https://whatstrending.ai/repos/topics/claude-code-skills*
