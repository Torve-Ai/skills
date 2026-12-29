---
name: research-lab-agent-workflow-planner
description: Plan scientific agent workflows: literature search, data cleaning, analysis scripts, figure generation and reproducibility records. Use for research tasks where methods must be auditable.
---

# Research Lab Agent Workflow Planner

## When to use

A research task needs agent help without losing reproducibility.

## Inputs to gather first

Research question, data sources, tools/environment, output format (paper, report, notebook).

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Write the analysis plan before touching data: hypotheses, variables, exclusions, tests.
2. Script every step (no manual spreadsheet edits); pin versions and seeds.
3. Generate figures from scripts with labelled axes, units and sample sizes.
4. Keep a lab notebook file: decisions, dead ends, data provenance and checksums.
5. Deliver results with limitations and a rerun command that reproduces them.

## Verification checklist

- [ ] One command reruns the full analysis.
- [ ] Figures trace to scripted data, not hand edits.
- [ ] Limitations stated beside every claim.

## Pitfalls and guardrails

- Never fabricate data, citations or p-values.
- Check journal/institution AI-use disclosure rules.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending scientific-agent-skills collections, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
