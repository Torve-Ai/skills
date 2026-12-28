---
name: rate-limit-abuse-defense-design
description: Design rate limits and abuse defences for your own APIs and forms: per-key/IP/user limits, burst handling, CAPTCHA triggers and graceful 429s. Use when endpoints face scraping, credential stuffing or spam.
---

# Rate Limit Abuse Defense Design

## When to use

Public endpoints need protection without punishing real users.

## Inputs to gather first

Endpoint inventory, traffic baselines, auth model and infrastructure (CDN/WAF/app).

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Classify endpoints by abuse value: login, signup, search, write actions, expensive queries.
2. Set layered limits (IP, account, API key) from real usage percentiles, with burst allowances.
3. Add progressive friction: slow down, then CAPTCHA, then block — never hard-block shared IPs on first offence.
4. Return honest 429s with Retry-After; log limit hits with enough context to tune.
5. Test with a load script against staging; review false positives after launch.

## Verification checklist

- [ ] Legitimate peak usage stays under limits.
- [ ] Login endpoint resists credential-stuffing pace.
- [ ] 429 responses include Retry-After and a clear message.

## Pitfalls and guardrails

- Defensive only: protect systems you own or are authorised to test.
- Do not use limits to block competitors' legitimate API access contrary to terms.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Defensive application-security practice. Written originally for the Torve AI catalog; no third-party skill text copied.
