---
name: incident-response-tabletop-exercise
description: Run a tabletop incident-response exercise for your team: scenario design, injects, decision logging and improvement backlog. Use to test readiness for outages, breaches or vendor failures without touching production. Defensive preparedness only.
---

# Incident Response Tabletop Exercise

A tabletop finds the missing phone number and the unclear decision right while the stakes are imaginary.

## Scope and Inputs

- Team roles: incident lead, engineering, support, comms, legal/privacy, leadership.
- Systems and vendors the scenario may involve; past incidents to learn from.
- Time box (usually 90-120 minutes) and facilitator who is not a player.

## Workflow

1. **Scenario selection.** Pick a plausible incident for this organisation: ransomware note, cloud region outage, leaked key, payment vendor down.
2. **Inject timeline.** Timed injects that escalate and contradict: first alert, customer reports, media query, regulator clock, partial recovery.
3. **Decision logging.** Scribe records decisions, owners and times; unanswered questions become findings, not embarrassments.
4. **Comms drafting.** Draft the actual status update and customer message during the exercise; vague comms are a finding.
5. **Hot wash.** Immediately after: what surprised us, where we waited for permission, which runbook was missing or wrong.
6. **Improvement backlog.** Convert findings to owned, dated actions: contacts list, access fixes, runbook updates, next exercise date.

## Quality Checks / Verification

- Every role made at least one real decision under time pressure.
- Decision log and draft comms exist as artefacts.
- Findings have owners and dates, not just discussion.
- Missing access/contacts discovered are fixed within the sprint.

## Common Pitfalls

- Scenario so exotic nobody believes it could happen here.
- Leadership answering every question for the team.
- No follow-up, so the same gaps appear next exercise.

## Expected Output

An exercise pack: scenario, injects, decision log, draft comms and an owned improvement backlog.

*Defensive incident-preparedness practice (Dec 2026); written originally.*
