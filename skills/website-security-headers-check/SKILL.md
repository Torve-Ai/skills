---
name: website-security-headers-check
description: Defensive check of a website's security response headers, cookie flags, and TLS basics, with fix guidance per stack. Use only for sites the user owns or is authorised to test, when they ask to harden their site, review headers, or prepare for a security audit.
---

# Website Security Headers Check (Defensive)

Review the protective headers and transport settings of the user's own or
authorised site, explain each gap in plain language, and give copy-ready
fixes for their stack. This skill is for hardening, never for attacking.

## Scope and Inputs

- The site URL and confirmation the user owns it or has permission to test.
  If ownership is unclear, stop and ask before probing anything.
- The stack if known (Nginx, Apache, Cloudflare, WordPress, Next.js,
  Laravel, static hosting) so fixes match how headers are set there.
- Whether the site sets cookies, allows framing/embeds, or loads third-party
  scripts — these change what "correct" looks like.
- Only inspect response headers and TLS configuration of the given host.
  No port scanning, no vulnerability probing, no testing other people's
  sites, no bypass attempts of any kind.

## Workflow

1. **Fetch headers.** Request the homepage and one representative inner page
   (e.g. `curl -sI https://example.com`). Record status, redirects, and all
   response headers verbatim for the report.
2. **Transport.** Confirm HTTP redirects to HTTPS, the certificate is valid
   and not near expiry, and TLS 1.2+ is in use. Check for
   `Strict-Transport-Security` with a sensible `max-age` (start lower,
   e.g. 86400, then raise to 31536000; add `includeSubDomains` only when
   every subdomain is HTTPS-ready; `preload` only as a deliberate decision).
3. **Content Security Policy.** Check for a CSP header. Flag
   `unsafe-inline`/`unsafe-eval` and wildcard sources. If absent, draft a
   starter policy from the resources the page actually loads, and recommend
   rolling out as `Content-Security-Policy-Report-Only` first.
4. **Framing and sniffing.** Expect `X-Frame-Options: SAMEORIGIN` (or CSP
   `frame-ancestors`) unless embedding is a feature, plus
   `X-Content-Type-Options: nosniff`.
5. **Referrer and permissions.** Look for `Referrer-Policy`
   (e.g. `strict-origin-when-cross-origin`) and a `Permissions-Policy`
   disabling unused features (camera, microphone, geolocation).
6. **Cookies.** For each `Set-Cookie`, check `Secure`, `HttpOnly`, and
   `SameSite=Lax` (or `Strict` where flows allow). Note session cookies
   missing any of the three as a priority fix.
7. **Information leakage.** Flag version banners (`Server`, `X-Powered-By`)
   worth removing, and mixed-content references on HTTPS pages.
8. **Grade and prioritise.** Rate each control Pass / Improve / Missing,
   order fixes by risk and effort, and give the exact config snippet for
   the user's stack for each one.

## Quality Checks / Verification

- Findings quote the actual headers observed, with the date checked.
- Every recommended snippet matches the named stack's syntax.
- CSP advice is staged (report-only first) so the site does not break.
- Re-check instructions are included so the user can verify each fix.

## Common Pitfalls

- Copying a strict CSP from a blog and breaking scripts, fonts, or embeds.
- Enabling HSTS `preload` casually; it is hard to undo.
- Setting `SameSite=Strict` on cookies needed for cross-site login flows.
- Treating a good header score as proof the whole site is secure — say
  clearly this covers headers/TLS only, not application vulnerabilities.

## Expected Output

A short report: controls table (Pass / Improve / Missing with evidence),
prioritised fixes with stack-specific snippets, cookie findings, TLS notes,
and a re-verification checklist. No findings about third-party sites, and
no instructions that could be used to attack any system.

*Original skill written for this catalogue, informed by trending community practice.*
