---
name: dependency-confusion-prevention-audit
description: Audit your own project's package setup so private package names cannot be hijacked from public registries. Use when a team publishes internal packages or uses scoped registries.
---

# Dependency Confusion Prevention Audit

## When to use

When a team publishes internal packages or uses scoped registries.

## Inputs to gather first

- Package manifests and lockfiles for each service
- Private registry configuration and scopes in use
- CI install commands and registry credentials handling

## Workflow

### 1. List private package names

Extract every internal package name and check whether the same name exists, or could be registered, on the public registry.

### 2. Scope and pin the registry

Use organisation scopes for private packages and configure the package manager so that scope resolves only to the private registry, never falling back to public.

### 3. Lock versions and hashes

Commit lockfiles with integrity hashes and install in CI with frozen/ci mode so resolution cannot drift silently.

### 4. Reserve defensively where allowed

Where policy permits, claim your organisation's names on public registries with placeholder packages that contain no code and no credentials.

### 5. Alert on resolution changes

Monitor lockfile diffs in review: a private name suddenly resolving to a public registry is a stop-the-line event.

## Verification checklist

- [ ] Private names scoped to the private registry with no public fallback
- [ ] Lockfiles committed with integrity hashes; CI installs frozen
- [ ] No credentials inside placeholder or internal packages
- [ ] Lockfile registry changes are reviewed explicitly

## Pitfalls

- Relying on a private name being 'too obscure to guess'
- CI installs that resolve fresh versions outside the lockfile
- Publishing internal packages publicly by accident during a release

## Source note

Written originally for the Torve AI catalog, inspired by current trending practice: Supply-chain security practice. No third-party text is copied; verify licences before reusing any external material.
