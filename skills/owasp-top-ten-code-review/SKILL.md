---
name: owasp-top-ten-code-review
description: Review your own codebase against the OWASP Top 10 and ASVS basics: access control, injection, auth failures, misconfiguration, vulnerable components and logging gaps. Use as a structured defensive pass before release.
---

# OWASP Top 10 Code Review

## When to use

A release needs a security review with a recognised checklist.

## Inputs to gather first

Codebase, stack, deployment config, auth model, data sensitivity.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Map entry points and trust boundaries; list where user input reaches queries, files or shells.
2. Check each OWASP category with code evidence: file, line, exploit scenario in plain words.
3. Verify dependency versions against known CVEs; note unmaintained packages.
4. Prioritise fixes by exploitability x impact; propose the smallest correct fix per finding.
5. Re-test fixed paths and add regression tests or CI checks where possible.

## Verification checklist

- [ ] Every finding has code evidence and severity.
- [ ] No category skipped silently; N/A needs a reason.
- [ ] Fixes verified, not just suggested.

## Pitfalls and guardrails

- Defensive only: review code you own or are authorised to test.
- Do not publish exploit details for unpatched third-party systems.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending claude-code-owasp review skills, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
