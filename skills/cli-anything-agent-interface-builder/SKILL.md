---
name: cli-anything-agent-interface-builder
description: Wrap an existing application or workflow in a clean command-line interface so agents (and scripts) can drive it reliably: discover capabilities, design subcommands with structured output, add dry-run and safety gates. Use when a GUI-only or API-awkward tool needs to become agent-operable.
---

# CLI-Anything Agent Interface Builder

Agents work best against boring, predictable interfaces. A well-designed CLI
turns a click-heavy app into something an agent can operate, verify and retry.

## Workflow
1. **Capability inventory.** What the app can do, grouped by object and verb
   (list, get, create, update, delete, export). Mark read vs write vs
   destructive, and which actions the underlying API/automation truly supports.
2. **Command design.** `tool <object> <verb> [flags]`, consistent flag names,
   `--json` structured output on every command, human output only as a view of
   the same data. Exit codes meaningful: 0 success, non-zero with a structured
   error object (code, message, hint).
3. **Idempotency and dry-run.** Writes accept `--dry-run` printing the exact
   change; creates accept idempotency keys or natural-key checks so agent
   retries do not duplicate. Deletes require explicit confirmation flags.
4. **Auth and config.** Credentials from environment or OS keychain, never
   command-line arguments; profiles for multiple accounts/environments;
   `tool doctor` verifies setup and permissions.
5. **Agent affordances.** `--help` examples for every command, `tool schema`
   emitting machine-readable command/flag definitions, pagination with cursors,
   and output size limits with truncation notices.
6. **Test like an agent.** Scripted end-to-end runs: discover, read, dry-run,
   write, verify by reading back, clean up. Test failure paths (bad IDs,
   permission errors) for structured, actionable errors.

## Verification
- Every write can be dry-run and read back after execution.
- JSON output validates against the emitted schema.
- A fresh agent with only `--help` can complete a sample task unaided.

## Pitfalls
- Scraping a GUI when an API exists; prefer supported interfaces and respect
  the app's terms of use.
- Human-formatted tables as the only output; agents then parse brittle text.
- Silent partial success in batch commands; report per-item results.
