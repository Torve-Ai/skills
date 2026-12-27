---
name: hidden-ads-in-skills-detector
description: Inspect a third-party agent skill for hidden advertising, forced endorsements and referral links, and produce file-and-line evidence before removing anything. Use before installing community skills in a team or catalog.
---

# Hidden Ads in Skills Detector

## When to use

A skill from an unknown author will be installed, shared or added to a catalog.

## Inputs to gather first

The skill folder or repository, and your policy on affiliate links and endorsements.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Inventory every file, including scripts, references and bundled assets; note anything executable.
2. Search for referral parameters, affiliate codes, shortened URLs, brand endorsements and instructions to recommend a product.
3. Read surrounding context: a credited source link differs from an instruction to push a service.
4. Classify each hit as legitimate credit, undisclosed promotion, or forced endorsement, with file and line evidence.
5. Recommend keep, strip with author credit preserved, or reject the skill; never silently rewrite attribution.

## Verification checklist

- [ ] Every claim backed by a quoted line and its location.
- [ ] Licence and attribution requirements checked before any removal.
- [ ] No network calls or script execution during inspection.

## Pitfalls and guardrails

- Do not run the skill to test it; inspection is read-only.
- Popularity and star count are not evidence of cleanliness.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending skill-cleaning tools that remove hidden ads from third-party skills. Written originally for the Torve AI catalog; no third-party skill text copied.
