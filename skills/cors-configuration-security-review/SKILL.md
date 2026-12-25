---
name: cors-configuration-security-review
description: Review your own application's CORS configuration for overly permissive origins, credential leaks and reflection bugs. Use before launch or after adding a new frontend domain. Defensive review of systems you own or are authorised to test only.
---

# CORS Configuration Security Review

## When to use

Before launch or after adding a new frontend domain. defensive review of systems you own or are authorised to test only.

## Inputs to gather first

- The application's CORS configuration and framework version
- List of legitimate frontend origins, including staging
- Whether credentialed requests (cookies/auth headers) are used

## Workflow

### 1. Inventory allowed origins

List every origin the configuration permits. Wildcards, null origin and regex patterns that match attacker-controlled subdomains are findings, not conveniences.

### 2. Check credential combinations

Wildcard origin with credentials, or reflecting any Origin while allowing credentials, effectively disables the same-origin protection for authenticated APIs.

### 3. Test preflight behaviour

From an authorised test origin, verify preflight responses: allowed methods and headers should be the minimum the frontend needs.

### 4. Scope by environment

Staging and localhost origins must not ship to production configuration. Separate config per environment and diff them.

### 5. Fix and regression-test

Replace reflection with an explicit allowlist, then add an automated test that fails if an unknown origin is ever reflected with credentials.

## Verification checklist

- [ ] No wildcard or reflected origin combined with credentials
- [ ] Production config contains no staging/localhost origins
- [ ] Allowed methods/headers are the minimum needed
- [ ] Regression test covers unknown-origin reflection

## Pitfalls

- Copying a permissive CORS snippet from a tutorial into production
- Treating CORS as authentication; it only governs browser reads
- Testing against third-party sites you do not own

## Source note

Written originally for the Torve AI catalog, inspired by current trending practice: Application-security practice. No third-party text is copied; verify licences before reusing any external material.
