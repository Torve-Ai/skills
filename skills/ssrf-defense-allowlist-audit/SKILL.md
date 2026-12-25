---
name: ssrf-defense-allowlist-audit
description: Audit your own application's server-side URL fetching for SSRF risk and replace open fetching with allowlists and egress controls. Use when a feature fetches user-supplied URLs, webhooks or imports. Defensive work on systems you own only.
---

# SSRF Defense Allowlist Audit

## When to use

When a feature fetches user-supplied urls, webhooks or imports. defensive work on systems you own only.

## Inputs to gather first

- Every feature that fetches a URL server-side
- Cloud environment and whether instance metadata endpoints exist
- Legitimate destination hosts the feature truly needs

## Workflow

### 1. Find every fetch path

Search the codebase for HTTP clients, image importers, webhook testers and PDF renderers. SSRF hides in the feature nobody remembers building.

### 2. Allowlist destinations

Permit specific hosts and schemes the feature needs. Block private, loopback and link-local ranges at resolution time, not only by string matching the hostname.

### 3. Defeat redirect and rebinding tricks

Re-validate after redirects, pin resolved IPs where feasible, and set short timeouts with response size limits.

### 4. Isolate egress

Route server-side fetching through an egress proxy with its own deny rules, so one missed check is not a direct path to internal services.

### 5. Prove it with tests

Add tests using your own staging environment: internal addresses, redirect-to-internal and metadata-style paths must all fail closed.

## Verification checklist

- [ ] All server-side fetch paths inventoried
- [ ] Private/loopback/link-local destinations blocked after DNS resolution and redirects
- [ ] Timeouts and response size limits enforced
- [ ] Tests prove internal targets fail closed in staging

## Pitfalls

- Blocklisting known-bad strings while allowing everything else
- Validating the hostname but not the resolved IP
- Probing systems you do not own to 'test' SSRF

## Source note

Written originally for the Torve AI catalog, inspired by current trending practice: Application-security practice. No third-party text is copied; verify licences before reusing any external material.
