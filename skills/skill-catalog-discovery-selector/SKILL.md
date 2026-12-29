---
name: skill-catalog-discovery-selector
description: Discover the right skill from a large catalog for a task: search by job, compare candidates, preview the plan and check safety before installing. Use when thousands of skills exist and picking wrong wastes time.
---

# Skill Catalog Discovery Selector

## When to use

An agent needs a capability and the catalog is overwhelming.

## Inputs to gather first

Task description, agent platform, constraints (offline, no keys, licence), risk tolerance.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Restate the job in catalog terms and search multiple phrasings, not one keyword.
2. Shortlist 3-5 candidates; compare scope, maintenance, permissions and dependencies.
3. Read each candidate's SKILL.md fully; run a security scan for scripts and exfiltration patterns.
4. Preview what installing changes (files, config, hooks) before approving.
5. Install one, test on a small task, and record the choice and version.

## Verification checklist

- [ ] Choice justified against alternatives.
- [ ] Safety read done before install.
- [ ] Test task passed before real work depends on it.

## Pitfalls and guardrails

- Install counts and stars can be gamed; read the files.
- Avoid overlapping skills that fight over the same trigger.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending find-skills and catalog-discovery skills, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
