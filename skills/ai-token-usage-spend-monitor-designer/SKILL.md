---
name: ai-token-usage-spend-monitor-designer
description: Design an AI token usage and spend monitor across providers: per-project attribution, budget alerts, anomaly detection and monthly reports. Use when AI bills surprise you.
---

# AI Token Usage Spend Monitor Designer

## When to use

AI spend should be visible per project before the invoice arrives.

## Inputs to gather first

Providers/models used, API keys/projects, billing access, budget limits, alert channels.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Attribute usage by project/key/tag at the provider level wherever possible.
2. Ingest daily usage and cost; normalise across providers into one table.
3. Set budget alerts at 50/80/100 percent and anomaly alerts for sudden spikes.
4. Report monthly: cost per project, per user/feature, and waste candidates.
5. Review unused keys and idle projects; revoke and archive.

## Verification checklist

- [ ] Usage attributed per project.
- [ ] Alerts tested with a simulated spike.
- [ ] Monthly report produced from real data.

## Pitfalls and guardrails

- Never store raw API keys in the monitor; use provider usage APIs.
- Cost estimates must reconcile with invoices.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending token-monitor tools, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
