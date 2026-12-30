---
name: llm-router-fallback-policy-designer
description: Design model routing and fallback policies: quality tiers, cost caps, latency budgets, provider failover and eval gates. Use when one API serves many tasks with different quality needs.
---

# LLM Router Fallback Policy Designer

## When to use

Each request should get the cheapest model that reliably does its job.

## Inputs to gather first

Task types, quality requirements, budget, providers/models available, latency targets.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Classify tasks by difficulty and risk; route simple work to small models.
2. Define fallback chains for errors, rate limits and quality failures.
3. Set per-task cost and latency caps with alerts before caps are hit.
4. Eval each route on real samples; promote/demote models on evidence.
5. Log route decisions so cost and quality can be audited per task.

## Verification checklist

- [ ] Fallback tested by simulating provider failure.
- [ ] Cost per task visible in logs.
- [ ] Quality evals gate every route change.

## Pitfalls and guardrails

- Silent downgrades on hard tasks destroy trust; log and surface them.
- Do not route sensitive data to providers without a data agreement.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

AI agent workflow practice. Written originally for the Torve AI catalog; no third-party skill text copied.
