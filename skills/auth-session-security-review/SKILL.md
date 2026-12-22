---
name: auth-session-security-review
description: Review authentication and session handling in your own app: password flows, tokens, cookies, MFA, and account recovery. Use before launch, after adding social login, or when users report being logged out or staying logged in too long.
---

# Auth Session Security Review

Auth bugs are account-takeover bugs. Review the whole lifecycle: signup, login, session, recovery, logout.

## Scope and Inputs

- App you own or are authorised to test, auth stack/library and config.
- User types and privilege levels, session length needs, MFA availability.
- Relevant logs or prior incident notes, with secrets redacted.

## Workflow

1. **Credential flows.** Passwords hashed with a modern KDF, breached-password screening where feasible, rate limiting and lockout/backoff on login, no user-enumeration differences in errors or timing.
2. **Session tokens.** High-entropy tokens, rotation on login and privilege change, server-side invalidation on logout and password change, sensible idle/absolute timeouts.
3. **Cookies.** HttpOnly, Secure, SameSite set deliberately; session cookie scope as narrow as possible; CSRF protection on state-changing requests.
4. **Recovery and MFA.** Reset tokens single-use, short-lived, and bound to the account; MFA enrolment/recovery codes handled as credentials; support process cannot bypass MFA casually.
5. **OAuth/social login.** State/PKCE where applicable, redirect URI allowlist exact-match, account linking requires proof of ownership of both accounts.
6. **Logging and alerts.** Log auth events without secrets; alert on credential-stuffing patterns and impossible-travel signals where available.

## Quality Checks / Verification

- Logout and password change actually invalidate other sessions (tested).
- Reset and MFA flows resist enumeration and token reuse.
- Cookie flags verified in a real browser response.
- Findings are ranked by account-takeover impact with fixes.

## Common Pitfalls

- Rolling custom crypto or token formats instead of the framework's.
- Long-lived sessions with no revocation path.
- Recovery flows weaker than the login they protect.

## Expected Output

A lifecycle review report with verified findings, fixes, and retest steps.

*Defensive use only, on systems you own or are authorised to test. Informed by trending auth-security skills (Dec 2026); written originally.*
