---
name: ai-agent-permission-approval-gate-designer
description: Design approval gates for AI agents: which actions need human approval, how requests are presented, timeouts, audit logs and least-privilege scopes. Use when agents can spend money, publish, delete or message people.
---

# AI Agent Permission Approval Gate Designer

## When to use

Agents should move fast on safe work and stop for consequential actions.

## Inputs to gather first

Agent capabilities, tools available, risk tolerance, approvers, and compliance needs.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Classify actions by reversibility and blast radius: read, write, publish, spend, delete.
2. Require approval for irreversible or external actions; batch related approvals into one card.
3. Show approvers exact payload, destination and cost, not a vague summary.
4. Set timeouts that fail closed, and log who approved what and when.
5. Review approval logs monthly; tighten scopes that are never used.

## Verification checklist

- [ ] No irreversible action runs without a recorded approval.
- [ ] Approval requests show exact content and destination.
- [ ] Timeouts fail closed, never auto-approve.

## Pitfalls and guardrails

- Approval fatigue causes rubber-stamping; keep cards rare and meaningful.
- Never let the agent approve its own requests.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Defensive agent-governance practice. Written originally for the Torve AI catalog; no third-party skill text copied.
