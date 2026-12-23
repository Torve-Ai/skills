---
name: container-image-hardening-audit
description: Audit and harden container images you build: base image choice, non-root user, vulnerability scanning, secrets, image size and reproducible builds. Use when shipping Docker/OCI images to production or reviewing why an image scan is full of criticals. Defensive only.
---

# Container Image Hardening Audit

A container image is a supply-chain artefact. Harden it like you will have to defend every layer later, because you might.

## Scope and Inputs

- Dockerfile/Containerfile and base image; where images are built and stored.
- Scanner in use and current findings; runtime constraints (ports, writable paths).
- Update cadence for base images and dependencies.

## Workflow

1. **Base image review.** Prefer minimal, maintained bases (distroless/slim/alpine where compatible), pinned by digest, with a rebuild schedule for patches.
2. **Layer and secret check.** No secrets in layers, build args or history; multi-stage builds so compilers and credentials never reach the final image.
3. **Runtime posture.** Non-root user, read-only filesystem where possible, dropped capabilities, no shell/debug tools in production images.
4. **Vulnerability triage.** Scan and sort by exploitability and reachability, not just CVSS; fix by updating base/deps, document accepted risks with expiry dates.
5. **Size and startup.** Remove caches and docs, combine layers sensibly, measure pull/start time before and after.
6. **Pipeline gates.** Build fails on new criticals or embedded secrets; images signed and provenance recorded where the platform supports it.

## Quality Checks / Verification

- Final image runs as non-root with no secrets in any layer.
- Base image is pinned, minimal and rebuilt on a schedule.
- Scanner criticals are fixed or formally accepted with dates.
- CI blocks images that regress on secrets or critical CVEs.

## Common Pitfalls

- Running as root because a path permission was easier that way.
- Copying the whole build context, including .env files, into the image.
- Pinning an old base forever and calling it stability.

## Expected Output

A hardening checklist applied to the image, before/after scan and size, and pipeline gate rules.

*Defensive container-security practice (Dec 2026); written originally.*
