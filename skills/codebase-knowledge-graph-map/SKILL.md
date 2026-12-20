---
name: codebase-knowledge-graph-map
description: Map an unfamiliar codebase into a queryable structure of entry points, modules, dependencies, and data flow. Use when onboarding to a new repository, planning a large change, or answering "where does X happen?" without reading every file.
---

# Codebase Knowledge Graph Map

Turn a repository you have never seen into a map you can query:
what runs first, what depends on what, where data flows, and
which parts are risky to touch.

## Scope and inputs

- Inputs: repository path or URL, the question motivating the map
  (onboarding, a planned change, a bug hunt), and any docs.
- Read-only by default. Do not modify code while mapping.
- Prefer manifests, lockfiles, and config over guessing from
  folder names. State confidence where you infer rather than know.

## Workflow

1. **Inventory the surface.** List top-level folders, languages,
   build files, package manifests, CI config, and README/docs.
   Note generated code, vendored code, and fixtures so they do
   not pollute the map.
2. **Find the entry points.** Main functions, CLI commands, HTTP
   routes, scheduled jobs, queue consumers, and public library
   exports. These are the roots every other node hangs from.
3. **Identify modules and responsibilities.** For each significant
   folder/package, write one line: what it owns, what it must not
   do, and who calls it. Merge trivia; a map with 400 nodes helps
   nobody.
4. **Draw dependency edges.** For each module, record what it
   imports/calls and what depends on it. Flag cycles, layering
   violations (UI importing the database directly), and
   "god modules" everything touches.
5. **Trace the main data flows.** Pick the 2–4 journeys that
   matter (e.g. request → auth → service → database → response)
   and walk them file by file, naming the exact functions and
   where state is stored or mutated.
6. **Mark hotspots.** Largest files, most-changed files (version
   history), most-imported modules, areas with no tests, and
   TODO/FIXME clusters. Hotspots are where change risk lives.
7. **Record external connections.** Databases, queues, third-party
   APIs, environment variables, and secrets locations (names
   only, never values).
8. **Make it queryable.** Present the map as structured lists or
   tables (node, type, depends-on, depended-on-by, notes) plus a
   simple diagram in text form, so later questions can be
   answered from the map instead of re-reading the repo.

## Onboarding tour

Finish with a guided reading order: start at an entry point,
follow one data flow end to end, then read the modules in
dependency order. For each stop, give the file path and the one
question it answers. End with "safe first changes" (well-tested,
low fan-in areas) and "handle with care" zones.

## Quality checks

- Every entry point found in config/manifests appears on the map.
- Edges were verified from imports/calls, not assumed from names.
- Each module has a one-line responsibility a newcomer can repeat.
- Hotspots cite evidence (size, churn, fan-in, missing tests).
- Unknowns are listed as unknowns with how to resolve them.

## Common pitfalls

- Mapping file trees instead of responsibilities and edges.
- Treating test, generated, or vendored code as core architecture.
- Inventing a clean layered design the code does not actually have.
- Tracing every flow instead of the few that carry the product.
- Producing a diagram with no file paths, so nobody can act on it.

## Expected output

A structured map (entry points, modules, dependency edges, main
data flows, external connections, hotspots), a text diagram, and
a short onboarding tour with safe-first-change guidance.

*Original skill written for this catalogue, informed by trending community practice: https://jayporelabs.com/blog/most-starred-claude-code-skills-github-2026*
