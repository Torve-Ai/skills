---
name: log-injection-output-encoding-review
description: Review an application you own for log injection and output-encoding flaws: untrusted data in logs, terminal escape sequences, and context-appropriate encoding for HTML, JSON, CSV and shell. Defensive review for authorised systems only.
---

# Log Injection and Output Encoding Review

Data that is safe in one context is an attack in another. Logs, spreadsheets and terminals are output contexts too.

## Scope and Inputs

- Codebase or service in scope and where untrusted input enters.
- Log pipeline: files, aggregators, dashboards, who reads them.
- Export surfaces: CSV downloads, admin panels, email templates.

## Workflow

1. **Trace untrusted data.** Follow user input into logs, error messages, exports and admin views; mark every sink and its context.
2. **Log forging check.** Newlines and control characters in logged fields can forge entries or break parsers; require structured logging with field encoding.
3. **Terminal escape check.** ANSI escapes in usernames or filenames can attack operators tailing logs; strip or encode control sequences.
4. **Context encoding.** Verify HTML escaping, JSON encoding, CSV formula-injection guards (leading =, +, -, @) and shell argument handling separately; one escaper does not fit all.
5. **Fix and test.** Apply framework encoders at the sink, add tests with malicious payloads for each context, and re-scan similar code paths.
6. **Logging hygiene.** Ensure secrets and personal data are not logged while fixing injection; redaction at the logger, not by convention.

## Quality Checks / Verification

- Every untrusted-data sink has context-appropriate encoding.
- Log entries cannot be forged with embedded newlines.
- CSV exports neutralise formula injection.
- Tests cover payloads per output context.

## Common Pitfalls

- Escaping on input instead of at each output sink.
- Assuming the log viewer is a safe context.
- Fixing HTML encoding and forgetting the CSV export.

## Expected Output

A sink inventory with encoding fixes, payload tests and logging-hygiene notes for your own system.

*Defensive application-security practice (Dec 2026); written originally. For authorised systems only.*
