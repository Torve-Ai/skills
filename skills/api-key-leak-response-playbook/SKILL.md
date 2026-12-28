---
name: api-key-leak-response-playbook
description: A step-by-step playbook for when your API key leaks: scope the exposure, rotate without downtime, check usage for abuse, notify affected users and prevent recurrence. Use as a prepared runbook before an incident.
---

# API Key Leak Response Playbook

## When to use

An API key is found in a repo, screenshot, log or third-party report.

## Inputs to gather first

Provider console access, where the key is used, and who must be notified.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Confirm the leak and scope: which key, what permissions, since when, where seen.
2. Create the replacement key, deploy it everywhere, then revoke the old one — in that order to avoid downtime.
3. Review provider usage/billing for the exposure window; dispute fraudulent usage with evidence.
4. Notify affected users/partners with what happened and what changed; keep it factual.
5. Post-incident: scoped keys per service, spending caps, alerts on anomalous usage, secret scanning.

## Verification checklist

- [ ] Old key revoked and verified rejected.
- [ ] Usage during exposure window reviewed and documented.
- [ ] New keys are scoped and capped, not one master key.

## Pitfalls and guardrails

- Never confirm a leaked key's validity by using it against third parties.
- Do not delay rotation while investigating — rotate first.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Defensive incident-response practice for API businesses. Written originally for the Torve AI catalog; no third-party skill text copied.
