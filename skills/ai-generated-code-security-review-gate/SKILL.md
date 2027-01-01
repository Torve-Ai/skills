---
name: ai-generated-code-security-review-gate
description: Gate AI-generated code before merge: secret scanning, dependency checks, auth/input-handling review and test requirements. Use when agents write a large share of your code.
---

# AI-Generated Code Security Review Gate

## When to use

AI-written code needs the same security bar as human code, checked faster.

## Inputs to gather first

Repo, CI system, languages/frameworks, security policy, review capacity.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Run secret scanning and dependency vulnerability checks on every AI-authored PR.
2. Require human review focus on auth, input validation, SQL/command construction and file handling.
3. Check for hallucinated packages and typosquatted dependencies before install.
4. Require tests for security-sensitive paths; reject code with no test evidence.
5. Log AI authorship in PRs so incidents can be traced to generation context.

## Verification checklist

- [ ] Scans run on every AI PR.
- [ ] Auth/input paths human-reviewed.
- [ ] No unverified dependencies merged.

## Pitfalls and guardrails

- Do not auto-merge AI code into production paths.
- Treat AI suggestions for crypto/auth as untrusted until reviewed.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Defensive secure-development practice. Written originally for the Torve AI catalog; no third-party skill text copied.
