---
name: tls-certificate-expiry-monitoring-plan
description: Set up monitoring and renewal ownership for every TLS certificate so no site, API or mail server goes down or insecure from an expired cert. Use after any expiry incident or when certificates are managed by hand.
---

# TLS Certificate Expiry Monitoring Plan

## When to use

Certificates renew manually, or an expiry outage already happened once.

## Inputs to gather first

Domain and service list, certificate authorities used, and alert channels.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Discover certificates in use across web, API, mail and load balancers, including wildcards and internal services.
2. Record issuer, expiry, renewal method and owner for each; flag anything expiring within 45 days.
3. Automate renewal where possible (ACME) and test the automation, not just the configuration.
4. Alert at 30, 14 and 3 days to a channel a human actually reads, with the runbook link attached.
5. After each renewal, verify the served chain, not only the file on disk.

## Verification checklist

- [ ] No certificate without a named owner.
- [ ] Renewal tested end to end at least once.
- [ ] Alerts proven by a deliberate test notification.

## Pitfalls and guardrails

- A renewed cert that the server never reloads still expires in production.
- Watch intermediate chain expiry, not only the leaf certificate.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Defensive reliability practice for TLS operations. Written originally for the Torve AI catalog; no third-party skill text copied.
