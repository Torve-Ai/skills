---
name: api-rate-limit-abuse-defense
description: Design rate limiting and abuse defenses for your own API: quotas, burst control, cost-based limits and graceful degradation. Use when an API is being scraped, brute-forced, or one client can starve everyone else.
---

# API Rate Limit Abuse Defense

Limit by cost and identity, not just requests per minute. A cheap read and an expensive export are not the same request.

## Scope and Inputs

- API you own: endpoints, auth model, typical client behaviour.
- Abuse observed: scraping, credential stuffing, quota exhaustion, cost spikes.
- Infrastructure: gateway/CDN/framework available for enforcement.

## Workflow

1. **Classify endpoints.** Group by cost and sensitivity: auth endpoints strictest, expensive computations cost-weighted, public reads cached and generous.
2. **Identity tiers.** Limits per API key/account first, per IP as a backstop; anonymous traffic gets the smallest allowance. Shared NATs mean IP-only limits punish innocents.
3. **Algorithms.** Token bucket for bursts with a sustained rate; return 429 with Retry-After and clear quota headers so good clients back off politely.
4. **Abuse signals.** Alert on enumeration patterns, error-rate spikes, and quota burn anomalies; add proof-of-work/CAPTCHA only at friction points like signup and login.
5. **Protect downstream.** Concurrency caps and queueing for expensive jobs, timeouts, and circuit breakers so abuse cannot cascade into the database.
6. **Test the limits.** Load-test your own staging: verify limits trigger, headers are correct, and legitimate burst patterns still succeed.

## Quality Checks / Verification

- Auth and expensive endpoints have stricter, cost-aware limits.
- 429 responses include Retry-After and quota information.
- Legitimate clients are unaffected in staging load tests.
- Abuse alerts fire on simulated attack patterns.

## Common Pitfalls

- One global limit that is too strict for reads and too loose for exports.
- IP-only limiting behind shared networks.
- Silent throttling with no headers, breaking good clients.

## Expected Output

A per-endpoint limit table, implementation notes for the stack, and staging test results.

*Defensive use only, on APIs you own or are authorised to protect. Written originally from current API-security practice.*
