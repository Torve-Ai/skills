---
name: ransomware-readiness-backup-isolation-check
description: Check ransomware readiness for your own organisation: isolated/immutable backups, restore tests, admin separation and incident contacts. Defensive preparedness only.
---

# Ransomware Readiness Backup Isolation Check

## When to use

Backups only count if ransomware cannot reach them and restores work.

## Inputs to gather first

Systems inventory, backup tools/locations, admin accounts, incident contacts, downtime tolerance.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Verify at least one backup copy is offline or immutable and not deletable by normal admins.
2. Test-restore a critical system end-to-end and time it.
3. Separate backup admin credentials from daily admin accounts; MFA everywhere.
4. Document incident contacts: IT lead, legal, insurer, bank, communications.
5. Run a tabletop exercise: who decides, who communicates, what shuts down first.

## Verification checklist

- [ ] Isolated/immutable copy verified.
- [ ] Restore test timed and successful.
- [ ] Incident contact list current.

## Pitfalls and guardrails

- Untested backups are assumptions, not protection.
- Keep this defensive: preparedness for your own systems only.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Defensive ransomware-preparedness practice. Written originally for the Torve AI catalog; no third-party skill text copied.
