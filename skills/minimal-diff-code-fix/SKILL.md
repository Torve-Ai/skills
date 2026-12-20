---
name: minimal-diff-code-fix
description: Fix a bug or add a small feature with the smallest safe change to existing code. Use when working in a codebase you did not write, when review time is scarce, or when a previous fix ballooned into an unwanted refactor.
---

# Minimal-Diff Code Fix

The best fix is the one a reviewer can verify in minutes. Change
the fewest lines that fully solve the problem, in the style the
codebase already uses, and prove it with tests.

## Scope and inputs

- Inputs: a bug report or small feature request, the repository,
  and how to run its tests.
- In scope: the reported problem only. Refactors, renames,
  formatting sweeps, and dependency upgrades are separate changes.
- If the true fix genuinely requires restructuring, say so first
  and get agreement before expanding the diff.

## Workflow

1. **Reproduce before touching code.** Write or run the smallest
   check that shows the bug: a failing test, a script, or exact
   steps. If you cannot reproduce it, report that instead of
   guessing at a fix.
2. **Find the narrowest cause.** Trace from the symptom to the
   specific line or condition responsible. Read the surrounding
   code and its callers before deciding where the change belongs.
   Prefer fixing the cause over patching each symptom.
3. **Match local conventions.** Copy the file's existing naming,
   error handling, logging, and formatting. Do not introduce a new
   library, pattern, or abstraction for a small fix.
4. **Delete before you add.** Check whether removing dead code, a
   wrong condition, or a redundant branch solves it. A fix that
   nets fewer lines is usually easier to trust than one that adds
   a new layer.
5. **Make the change.** Keep it in as few files as possible.
   Avoid touching unrelated lines; do not let an editor reformat
   the whole file. If formatting must change, isolate it.
6. **Verify.** Re-run the reproduction check (now passing), then
   the relevant test suite. Add one regression test that would
   have caught this bug, named for the behaviour, not the ticket.
7. **Check the blast radius.** Search for other callers of what
   you changed. Confirm edge cases: empty input, nulls, boundary
   values, and error paths behave sensibly.
8. **Explain the diff.** Summarise what changed, why this spot,
   what you deliberately did not change, and how it was verified.
   State the diff size (files and lines) honestly.

## Quality checks

- The bug is demonstrably fixed by a check that failed before.
- No unrelated files, formatting, or behaviour changed.
- Existing tests pass; a new regression test covers the bug.
- The change reads like the surrounding code wrote it.
- Anything left unfixed is listed explicitly, not hidden.

## Common pitfalls

- "While I'm here" refactors that make review and rollback hard.
- Fixing the symptom in three places instead of the cause in one.
- Adding a config flag or abstraction for a single use case.
- Declaring success without re-running the reproduction.
- Silently changing public behaviour (return values, error types,
  ordering) that callers may depend on.
- Huge generated rewrites of a file to change two lines.

## When a bigger change is right

If the minimal fix would be a fragile hack — the design itself
causes the bug class — say so plainly: present the small fix, the
proper fix, and the risk of each, and let the owner choose. Do
not smuggle the big change in under a bug-fix label.

## Expected output

A small, reviewable diff; a reproduction that now passes; a
regression test; and a short explanation of the change, its size,
its verification, and anything intentionally left alone.

*Original skill written for this catalogue, informed by trending community practice: https://www.hyperautomationlabs.co/blog/best-claude-skills-december-2026-15-ranked-by-github-stars*
