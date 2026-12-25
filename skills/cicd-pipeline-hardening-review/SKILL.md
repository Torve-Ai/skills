---
name: cicd-pipeline-hardening-review
description: Review your own CI/CD pipeline for token scope, untrusted-code execution, secret exposure and artifact integrity. Use before granting a pipeline production deploy rights.
---

# CI/CD Pipeline Hardening Review

## When to use

Before granting a pipeline production deploy rights.

## Inputs to gather first

- Pipeline definitions and trigger configuration
- Secrets and cloud roles the pipeline can access
- Who can modify pipeline files and branch protection rules

## Workflow

### 1. Map trust boundaries

Identify which events run code (push, pull request, fork PR, manual) and what each can access. Untrusted code must never reach production secrets.

### 2. Minimise token scope

Default tokens read-only; grant write per job, per environment. Prefer short-lived OIDC federation over long-lived cloud keys stored as secrets.

### 3. Pin third-party actions

Pin external actions and images by digest, review their source, and treat a floating tag as unreviewed code with your credentials.

### 4. Protect the pipeline itself

Require review for changes to pipeline files, protect release branches, and separate build from deploy so artifacts are promoted, not rebuilt.

### 5. Sign and attest artifacts

Generate provenance/SBOM for release artifacts and verify signatures at deploy time, so what ships is what was built.

## Verification checklist

- [ ] Fork/untrusted runs cannot access production secrets
- [ ] Tokens least-privilege; OIDC preferred over stored cloud keys
- [ ] Third-party actions pinned by digest
- [ ] Deploy verifies artifact provenance

## Pitfalls

- Echoing secrets into logs for debugging
- One god-token shared by every job and environment
- Letting any contributor edit release pipeline files unreviewed

## Source note

Written originally for the Torve AI catalog, inspired by current trending practice: DevSecOps practice. No third-party text is copied; verify licences before reusing any external material.
