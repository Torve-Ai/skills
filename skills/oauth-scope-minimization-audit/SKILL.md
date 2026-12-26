---
name: oauth-scope-minimization-audit
description: Defensively audit OAuth integrations for over-broad scopes: inventory connected apps, map granted scopes to features actually used, downgrade or revoke excess access, and set review cadence. Use for Google/Microsoft/GitHub/Slack workspace or personal account hygiene.
---

# OAuth Scope Minimization Audit

Every "Sign in with…" click can grant lasting access to mail, files, repos or
messages. Audit what is actually granted versus what is used.

## Workflow
1. **Inventory connections.** Per account/workspace: connected apps, granted
   scopes in plain language (read mail, send mail, full repo access, admin),
   granted date, last used if shown, and who approved it.
2. **Need mapping.** For each app, which scopes does the used feature truly
   require? Common excess: full mailbox access for a calendar tool, write
   access for a read-only dashboard, org-wide access for one project.
3. **Risk ranking.** Highest first: dormant apps with write/admin scopes,
   unknown publishers, apps granted during trials and never removed, and
   scopes that enable exfiltration (read + external send).
4. **Act.** Revoke unused apps, re-authorise with narrower scopes where the
   app supports it, restrict to specific resources (selected repos/folders)
   where the platform allows, and move shared integrations to service
   accounts with owners.
5. **Process fix.** Approval policy for new integrations (who can grant what),
   periodic access reviews on a calendar, and alerts on new admin-scope grants.

## Verification
- Revoked apps confirmed disconnected; dependent workflows still run.
- Re-authorised apps work with the narrower scope set.
- Inventory exported with decisions for the next review.

## Pitfalls
- Revoking a load-bearing integration without checking automations that use it.
- Assuming "read-only" scopes are harmless; read mail/files is exfiltration
  material.
- Personal and work accounts audited separately; both hold real access.
