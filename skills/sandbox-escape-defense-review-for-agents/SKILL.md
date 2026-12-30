---
name: sandbox-escape-defense-review-for-agents
description: Review defences against AI agent sandbox escapes in your own systems: tool permissions, network egress, file access, prompt injection paths and monitoring. Defensive only, for systems you own or are authorised to assess.
---

# Sandbox Escape Defense Review for Agents

## When to use

An agent should not be able to leave its intended boundaries.

## Inputs to gather first

Agent architecture, tool list, sandbox technology, network policy, and logs.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Inventory every tool and its real capabilities, including shell and browser access.
2. Check egress: can the agent reach internal metadata endpoints or unknown hosts?
3. Test prompt-injection paths from web, email and files in a staging copy.
4. Verify file-system isolation, credential scoping and resource limits.
5. Add alerting on boundary probes and rehearse the kill-switch.

## Verification checklist

- [ ] Egress restricted to an allowlist.
- [ ] Credentials scoped per task, not ambient.
- [ ] Kill-switch tested, not just documented.

## Pitfalls and guardrails

- Defensive review only; do not attack third-party systems.
- Findings with secrets must be redacted in reports.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Defensive AI application-security practice. Written originally for the Torve AI catalog; no third-party skill text copied.
