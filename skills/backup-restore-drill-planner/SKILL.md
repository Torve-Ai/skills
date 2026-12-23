---
name: backup-restore-drill-planner
description: Plan and run backup restore drills: inventory, recovery objectives, isolated restore tests, timing and gap fixes. Use when a team has backups but has never proven a restore, before migrations, or for compliance evidence.
---

# Backup Restore Drill Planner

A backup you have never restored is a hope, not a backup. Drills turn hope into a timed, known procedure.

## Scope and Inputs

- Systems and data stores, backup tooling, schedules and retention.
- Recovery time/point objectives (RTO/RPO) the business actually needs.
- Isolated environment available for restore tests; data sensitivity rules.

## Workflow

1. **Inventory and coverage.** List every system, its backup method, frequency, retention, encryption and where copies live; flag anything with no backup at all.
2. **Restore test design.** Pick representative restores: one database point-in-time, one file set, one full service. Define pass criteria before starting.
3. **Isolated restore.** Restore into an isolated environment, never over production; verify integrity checks, row counts, and application boot.
4. **Time it.** Measure actual restore duration and data loss window against RTO/RPO; record where time went.
5. **Access and keys.** Confirm restore credentials and encryption keys are available to the on-call team without the primary admin.
6. **Gap fixes and cadence.** Fix failures found, update the runbook with exact steps, schedule drills quarterly and after major changes.

## Quality Checks / Verification

- A real restore completed in isolation within the stated objectives, or gaps are documented with owners.
- Runbook steps were followed by someone other than their author.
- Encryption keys and credentials are recoverable under pressure.
- Drill cadence and next date are on the calendar.

## Common Pitfalls

- Testing only that backup jobs report success.
- Restoring over production to 'save time'.
- Backups stored only in the same account/region they protect.

## Expected Output

A drill report with timings, pass/fail per system, gap fixes and an updated restore runbook.

*Defensive resilience practice (Dec 2026); written originally.*
