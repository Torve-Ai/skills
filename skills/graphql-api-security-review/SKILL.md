---
name: graphql-api-security-review
description: Review a GraphQL API you own or are authorised to test: authorisation per field, query depth/complexity limits, introspection exposure, batching abuse and error leakage. Defensive hardening guide, not an attack playbook.
---

# GraphQL API Security Review

GraphQL moves authorisation from endpoints to fields. If every resolver does not check, the schema is the vulnerability.

## Scope and Inputs

- Schema and resolver code for the API in scope; auth model.
- Clients: public web, mobile, partners; what each may access.
- Rate limiting and gateway setup, if any.

## Workflow

1. **Field-level authorisation.** For each type and field, who may read/write it; test that object-level checks (own records only) run in resolvers, not just the UI.
2. **Query cost limits.** Depth limits, complexity scoring and timeouts so nested or aliased queries cannot exhaust the server.
3. **Introspection and suggestions.** Disable introspection and field suggestions in production for private APIs; document the public schema deliberately instead.
4. **Batching and aliasing abuse.** Limit batched operations and alias counts that bypass per-request rate limits, especially on login/OTP mutations.
5. **Error and data leakage.** Errors should not reveal stack traces, SQL or existence of other users' records; null-vs-error behaviour checked for IDOR hints.
6. **Persisted queries option.** For first-party clients, consider persisted/allowlisted queries to shrink the attack surface.

## Quality Checks / Verification

- Resolvers enforce per-object authorisation, verified by tests.
- Depth/complexity limits reject abusive queries in staging.
- Production introspection matches the intended exposure.
- Auth mutations are rate-limited against batching.

## Common Pitfalls

- Authorisation only on the top-level query field.
- Introspection left on because a tool needed it once.
- Rate limiting per HTTP request while batching multiplies work.

## Expected Output

A GraphQL hardening report with field-authorisation matrix, limit settings and regression tests.

*Defensive API-security practice (Dec 2026); written originally. For authorised systems only.*
