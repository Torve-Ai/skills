---
name: accessibility-wcag-quick-audit
description: Run a quick WCAG 2.2 AA accessibility audit of a web page or app — colour contrast, focus order and visibility, form labels, keyboard traps, alt text, and target size — producing a prioritised fix list with code examples. Use before launch, after a redesign, or when users report difficulty using a site.
---

# Accessibility WCAG Quick Audit

Most accessibility barriers come from a short list of repeat mistakes. This skill checks a page or app against the highest-impact WCAG 2.2 AA criteria and returns fixes in priority order, each with a concrete code example.

## Scope and Inputs

- Inputs: the page/app URL or build, key user journeys (sign up, checkout, search), and target level — AA by default.
- Test with keyboard only, at 200% zoom, and ideally one screen reader pass (NVDA, VoiceOver, or TalkBack). Automated tools help but catch only part of the issues.
- This is a quick audit, not a formal conformance certification.

## Workflow

1. **Keyboard walkthrough.** Tab through the whole journey: every interactive element reachable, focus order matches visual order, focus indicator clearly visible, no keyboard traps in menus/modals, and Esc closes dialogs returning focus to the trigger. Add a skip-to-content link if navigation is long.
2. **Contrast check.** Measure text against its background: at least 4.5:1 for normal text, 3:1 for large text and essential UI components/icons. Check placeholder text, disabled states, and text over images — the usual failures.
3. **Labels and names.** Every form field has a visible label programmatically linked (`label for`/`id`), errors are described in text and associated with the field, and icon-only buttons have an accessible name (`aria-label`) that says what they do.
4. **Images and media.** Informative images have meaningful alt text, decorative ones have empty alt (`alt=""`), and no information exists only inside an image. Video has captions; audio-only content has a transcript.
5. **Structure and semantics.** One logical heading hierarchy, landmarks (`header`, `nav`, `main`, `footer`), lists marked up as lists, tables with header cells, and the page language declared (`lang` attribute). Links describe their destination — no bare "click here".
6. **Target size and spacing.** Interactive targets at least 24×24 CSS pixels (WCAG 2.2 AA minimum), preferably larger, with enough spacing that adjacent targets are not hit by mistake. Nothing essential requires hover or precise dragging alone.
7. **Motion and timing.** Animations respect `prefers-reduced-motion`, nothing flashes more than three times per second, and time limits can be extended or turned off where they exist.
8. **Report by impact.** Group findings as blockers (journey impossible), serious (hard or confusing), and minor (polish). For each: location, criterion, who it affects, and a before/after code snippet.

## Quality Checks

- The full key journey is completable by keyboard alone, with visible focus throughout.
- Automated scan (axe, Lighthouse) run and its findings merged with manual ones — manual findings usually matter more.
- Screen reader announces page title, headings, form labels, and error messages sensibly.
- At 200% zoom and 320px width, content reflows without horizontal scrolling or overlap.
- Fixes verified by re-testing the exact spot, not just by reading the code change.

## Common Pitfalls

- Removing focus outlines for aesthetics and never replacing them.
- Placeholder text used as the only label, vanishing as soon as typing starts.
- Colour alone signalling errors, required fields, or chart categories.
- Divs with click handlers instead of real buttons and links.
- Alt text that repeats the filename or says "image of" instead of conveying meaning.

## Worked Example Fixes

- Low-contrast grey text: change `#9aa0a6` on white to `#5f6368` or darker to pass 4.5:1 for body text.
- Icon button with no name: `<button aria-label="Close dialog">×</button>` instead of a bare clickable span.
- Unlabelled field: pair `<label for="email">Email</label>` with `<input id="email" type="email">`; do not rely on placeholder.
- Missing focus style: add `:focus-visible { outline: 3px solid currentColor; outline-offset: 2px; }` rather than removing outlines.
- Tiny tap target: pad the button to at least 24×24 CSS pixels, ideally 44×44 for primary actions.

## Decision Rules

- Fix blockers on the main journey before polishing minor issues elsewhere.
- Prefer native HTML elements over ARIA workarounds; correct semantics come free.
- If a fix needs a redesign, ship the quick semantic fix now and log the redesign separately.

## Expected Output

A prioritised fix list with WCAG criterion references, affected users, locations, and before/after code examples, plus a short summary of what already passes so regressions are visible later.

*Original skill written for this catalogue, informed by trending community practice.*
