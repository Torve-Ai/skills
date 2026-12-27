---
name: subdomain-takeover-defense-audit
description: Check your own DNS for dangling records pointing at deprovisioned third-party services, and remove or reclaim them before someone else can claim the hostname. Defensive use only, on domains you own.
---

# Subdomain Takeover Defense Audit

## When to use

Old campaign, support or vendor subdomains may point at services nobody uses anymore.

## Inputs to gather first

DNS zone access for your domains and a list of third-party services in use.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Export all DNS records and list CNAMEs pointing outside your own infrastructure.
2. For each external target, confirm the service still exists and belongs to your organisation.
3. Flag dangling records: target returns not-found, unclaimed or provider default pages.
4. Remove the record or reclaim the service name immediately; dangling records on login or cookie-scoped hosts are urgent.
5. Add a deprovisioning step to vendor offboarding so DNS is cleaned when a service is cancelled.

## Verification checklist

- [ ] Every external CNAME verified as owned and active.
- [ ] Removed records confirmed gone from public resolvers.
- [ ] Audit repeated quarterly and after vendor changes.

## Pitfalls and guardrails

- Only audit domains you own; never claim a hostname that is not yours.
- Coordinate with marketing before removing records that may be mid-campaign.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Defensive DNS hygiene practice from application-security programmes. Written originally for the Torve AI catalog; no third-party skill text copied.
