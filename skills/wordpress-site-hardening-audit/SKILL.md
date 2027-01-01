---
name: wordpress-site-hardening-audit
description: Audit and harden your own WordPress site: updates, admin accounts, plugins, file permissions, backups and login protection. Defensive only, for sites you own or are authorised to manage.
---

# WordPress Site Hardening Audit

## When to use

A WordPress site should be updated, minimal and recoverable.

## Inputs to gather first

Site access, hosting panel, backup location, plugin list, admin users.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Back up files and database first; verify the backup restores.
2. Update core, themes and plugins; remove unused plugins/themes entirely.
3. Audit admin accounts: unique users, strong passwords, MFA, no default admin.
4. Set least-privilege file permissions and disable file editing in wp-admin.
5. Add login rate-limiting, security headers and uptime/malware monitoring; schedule monthly checks.

## Verification checklist

- [ ] Verified backup exists before changes.
- [ ] No unused plugins or default admin.
- [ ] MFA on all admin accounts.

## Pitfalls and guardrails

- Only harden sites you own or manage with permission.
- Test updates on staging for business-critical sites.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Defensive WordPress security practice. Written originally for the Torve AI catalog; no third-party skill text copied.
