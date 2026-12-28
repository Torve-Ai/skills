---
name: secrets-in-git-history-remediation
description: Respond when a secret lands in git history: revoke first, purge history, force-push safely, and add prevention so it cannot recur. Use the moment a key, token or password is committed to any repo you own.
---

# Secrets in Git History Remediation

## When to use

A credential was committed, even briefly, even to a private repo.

## Inputs to gather first

Which secret, which repos/branches, who has clones, and the provider's revocation path.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Revoke/rotate the secret at the provider immediately — history cleanup does not un-leak it.
2. Search all branches, tags and forks for the secret and any siblings committed with it.
3. Purge with git filter-repo or BFG; force-push and have collaborators re-clone.
4. Audit provider logs for use of the old secret between commit and revocation.
5. Add prevention: pre-commit secret scanning, CI scanning, and .env discipline with example files.

## Verification checklist

- [ ] Old secret confirmed dead at the provider.
- [ ] History search returns no copies on any ref.
- [ ] Scanning gate blocks a test secret commit.

## Pitfalls and guardrails

- Never paste the secret into tickets, chats or this report.
- Do not rewrite history on shared branches without telling collaborators.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Defensive DevSecOps practice; secret-scanning workflows trending in December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
