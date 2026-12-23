---
name: cloud-iam-least-privilege-audit
description: Audit cloud IAM for over-privileged users, roles and keys, and produce a least-privilege remediation plan. Use when reviewing AWS, GCP or Azure access for your own organisation, after team changes, or before a compliance review. Defensive only, for accounts you administer.
---

# Cloud IAM Least Privilege Audit

Most cloud breaches are just valid credentials with too much permission. Shrink the blast radius before someone tests it.

## Scope and Inputs

- Cloud account(s) you administer and read-only audit access.
- List of human users, service accounts, roles and access keys with last-used data.
- Break-glass procedure and who approves permission changes.

## Workflow

1. **Inventory principals.** Export users, roles, policies and keys; flag admins, wildcard actions/resources, and keys older than 90 days.
2. **Usage analysis.** Compare granted permissions with actually used actions (access advisor / policy analyser / audit logs) over 60-90 days.
3. **Risk ranking.** Rank findings: internet-facing, data access, privilege-escalation paths, dormant accounts, shared credentials.
4. **Remediation design.** Propose scoped policies per role, short-lived credentials over static keys, MFA enforcement, and permission boundaries for automation.
5. **Staged rollout.** Apply in a test account or to one team first; watch for denied-action errors; keep a rollback policy ready.
6. **Ongoing guardrails.** Alerts on new admin grants, quarterly access reviews, automatic disabling of unused keys and accounts.

## Quality Checks / Verification

- No human uses daily admin or root-equivalent access.
- Static keys are inventoried, rotated or replaced with short-lived credentials.
- Every wildcard policy has a scoped replacement or a written exception.
- Changes are staged with monitoring and rollback.

## Common Pitfalls

- Deleting permissions blind and breaking production automation.
- Auditing humans but ignoring service accounts and CI roles.
- One-off cleanup with no alerts, so privilege creeps back.

## Expected Output

A risk-ranked findings table, scoped replacement policies, and a staged rollout plus guardrail plan.

*Defensive cloud-security practice for accounts you administer (Dec 2026); written originally.*
