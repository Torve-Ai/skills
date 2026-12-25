---
name: differential-code-review-risk-map
description: Review a code change by risk: what the diff touches, what it can break, and where to spend deep-review effort. Use for large pull requests and security-sensitive changes in your own codebase.
---

# Differential Code Review Risk Map

## When to use

For large pull requests and security-sensitive changes in your own codebase.

## Inputs to gather first

- The diff with commit history and linked issue/spec
- Areas of the codebase with past incidents
- Test coverage for the touched modules

## Workflow

### 1. Map the blast radius

List changed files by subsystem and note which trust boundaries, data flows or public APIs they cross. Size of diff is not size of risk.

### 2. Rank hunks by consequence

Auth, money, data deletion, concurrency and parsing of untrusted input get line-by-line review; formatting and copy changes get a skim.

### 3. Check what is missing

Look for absent tests, unhandled error paths, missing migrations and unchanged docs that the change makes wrong.

### 4. Verify behaviour, not just code

Run the relevant tests and, for risky paths, reproduce the before/after behaviour in staging rather than trusting the description.

### 5. Write findings by severity

Blockers with concrete failure scenarios first, suggestions last. A review that mixes both gets neither fixed.

## Verification checklist

- [ ] Risk ranking recorded before detailed comments
- [ ] Trust-boundary and data-loss hunks reviewed line by line
- [ ] Missing tests/migrations called out explicitly
- [ ] Findings ordered by severity with failure scenarios

## Pitfalls

- Reviewing in file order until attention runs out
- Approving because tests pass while behaviour was never exercised
- Nitpicking style in a change with an unexamined auth hunk

## Source note

Written originally for the Torve AI catalog, inspired by current trending practice: Trending security review skills (Trail of Bits differential review). No third-party text is copied; verify licences before reusing any external material.
