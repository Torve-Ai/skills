---
name: website-launch-readiness-site-check
description: Run a pre-launch site check: AI crawlers, llms.txt, sitemap, metadata, analytics, forms, performance, security headers and platform limits. Use before a site or major redesign goes live.
---

# Website Launch Readiness Site Check

## When to use

Launch day should have no preventable surprises.

## Inputs to gather first

Staging or production URL, launch date, platform, analytics/search-console access.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Crawl key pages for status codes, titles, canonicals and broken links.
2. Check robots, sitemap, llms.txt and AI crawler access match the intended policy.
3. Submit test forms end-to-end and confirm notifications arrive.
4. Measure performance and accessibility on a mid-range phone.
5. Verify analytics, consent, backups, SSL and security headers; list blockers vs nice-to-haves.

## Verification checklist

- [ ] No blocker items open at launch.
- [ ] Forms and analytics verified end-to-end.
- [ ] Search engines can crawl what should rank.

## Pitfalls and guardrails

- Do not launch with staging noindex left on production.
- Keep a rollback plan for launch day.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending AI site-check launch tools, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
