---
name: session-cookie-security-review
description: Review session cookies and tokens on your own site: flags, lifetime, rotation, fixation and logout invalidation. Use during auth hardening or after adding login.
---

# Session Cookie Security Review

## When to use

Login exists but session handling has never been reviewed.

## Inputs to gather first

Site URL/stack, auth flow, session store and compliance needs.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Inspect Set-Cookie headers: HttpOnly, Secure, SameSite, Path and expiry on every auth cookie.
2. Check session ID rotation on login and privilege change; confirm old IDs die.
3. Verify logout invalidates server-side, and password change kills other sessions.
4. Review token storage: no session tokens in localStorage for sensitive apps; short access-token lifetimes with rotating refresh.
5. Document findings with severity and fix order; re-test after changes.

## Verification checklist

- [ ] All auth cookies carry HttpOnly, Secure and SameSite.
- [ ] Session fixation test fails (new ID after login).
- [ ] Logout truly ends the session server-side.

## Pitfalls and guardrails

- Review only your own systems or with authorisation.
- Do not log or share real session tokens during testing.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Defensive application-security practice. Written originally for the Torve AI catalog; no third-party skill text copied.
