---
name: third-party-script-integrity-audit
description: Audit the third-party JavaScript on your site (tags, widgets, chat, analytics) for necessity, permissions and integrity controls, and remove what nobody owns. Use for performance, privacy and supply-chain security reviews.
---

# Third-Party Script Integrity Audit

## When to use

Tag manager has grown for years and nobody knows what half the scripts do.

## Inputs to gather first

Site access, tag manager access, and privacy/consent requirements.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Inventory every external script by page template: vendor, purpose, owner, data it can access.
2. Check each script's loading: async/defer, consent gating, and whether it runs on sensitive pages like checkout or account.
3. Apply Subresource Integrity where the vendor supports pinned files; otherwise restrict with Content Security Policy allowlists.
4. Remove or replace unowned, duplicated or unused scripts; measure performance before and after.
5. Document the approved script list and require review for additions.

## Verification checklist

- [ ] No script without a named owner and purpose.
- [ ] Consent mode verified: non-essential scripts wait for consent.
- [ ] CSP reports reviewed after changes for breakage.

## Pitfalls and guardrails

- Removing a script can break attribution or support chat; warn owners first.
- A vendor breach becomes your breach; fewer scripts is a security control.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Defensive web supply-chain practice. Written originally for the Torve AI catalog; no third-party skill text copied.
