---
name: secrets-in-repo-remediation
description: Find leaked secrets in a Git repository, rotate them safely, purge history, and add prevention so it does not recur. Use when an API key, token, or password was committed, a scanner alert fires, or before making a private repo public.
---

# Secrets in Repo — Remediation

A committed secret is compromised the moment it is pushed, even if deleted a
minute later. Treat rotation as the fix; history cleanup is housekeeping.

## Scope and Inputs

- Repository and the suspected secret type (API key, token, password, cert).
- Which services the secret unlocks and who can rotate them.
- Whether the repo is or was public, forked, or cloned by others.
- Access to the provider dashboards needed for rotation.

## Workflow

1. **Assume compromise.** Note when the secret entered history and whether
   the repo was public then. Do not paste the secret into tickets or chat.
2. **Rotate first.** Issue a replacement credential, deploy it everywhere the
   old one was used, then revoke the old one. Verify the old value now fails.
3. **Check for abuse.** Review provider logs for unfamiliar usage between
   exposure and revocation; escalate anything you cannot explain.
4. **Purge history.** Rewrite history to remove the secret (e.g. git
   filter-repo), force-push with team coordination, and ask collaborators
   to re-clone. Warn that forks and caches may retain copies forever.
5. **Move secrets out of code.** Load from environment variables or a secret
   manager; commit only a documented `.env.example` with dummy values.
6. **Add prevention.** Pre-commit secret scanning, CI scanning on push, and
   provider-side push protection where available. Test with a fake secret.
7. **Close the loop.** Record timeline, rotation proof, and remaining risk;
   schedule a follow-up scan of related repos by the same authors.

## Quality Checks / Verification

- Old credential demonstrably revoked, new one working in production.
- Full-history scan after purge returns no matches for the secret pattern.
- Prevention hooks actually block a test commit containing a fake secret.
- No copy of the secret exists in the incident report itself.

## Common Pitfalls

- Deleting the file in a new commit and calling it fixed — history remains.
- Purging history before rotating, leaving a live secret in old clones.
- Rotating in one environment and breaking production in another.
- Force-pushing rewritten history without telling collaborators.

## Expected Output

An incident summary: exposure window, rotation and revocation proof, abuse
check result, history-purge status, and prevention measures now active.

*Original skill written for this catalogue, informed by defensive credential-hygiene practice.*
