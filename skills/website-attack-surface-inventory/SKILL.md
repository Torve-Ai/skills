---
name: website-attack-surface-inventory
description: Inventory everything your organisation exposes to the internet (domains, subdomains, services, forgotten staging sites) so defensive work covers the real surface. Use before a security review or after an acquisition. Defensive use only, on assets you own or are authorised to assess.
---

# Website Attack Surface Inventory

## When to use

A security review is coming and nobody has a complete list of public assets.

## Inputs to gather first

Known domains, cloud accounts, DNS providers and registrar access.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Collect assets from DNS zones, certificate transparency logs, cloud consoles and registrar accounts you control.
2. Resolve each hostname, record what it serves, who owns it internally, and whether it should be public at all.
3. Flag orphans: staging, test, old campaign and vendor-managed hosts with no internal owner.
4. Prioritise by exposure: login pages, admin panels, APIs and anything holding customer data first.
5. Assign an owner and a disposition (keep, restrict, retire) to every asset, with a review date.

## Verification checklist

- [ ] Every discovered host has an owner or an explicit orphan flag.
- [ ] Inventory stored somewhere access-controlled; it is a target map.
- [ ] Re-run on a schedule and after launches or acquisitions.

## Pitfalls and guardrails

- Only inventory assets you own or are authorised to assess.
- Do not probe third-party systems beyond public DNS/certificate records.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Defensive asset-inventory practice from application-security programmes. Written originally for the Torve AI catalog; no third-party skill text copied.
