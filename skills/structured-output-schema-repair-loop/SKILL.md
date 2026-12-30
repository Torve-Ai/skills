---
name: structured-output-schema-repair-loop
description: Make LLM structured outputs reliable: schema design, validation, repair prompts, retry limits and fallback parsing. Use when JSON outputs break downstream code.
---

# Structured Output Schema Repair Loop

## When to use

Machine-readable output should validate every time or fail loudly.

## Inputs to gather first

Target schema, model/provider, sample inputs, downstream consumer requirements.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Design schemas with enums and required fields; avoid free-text where code needs values.
2. Validate every response; on failure, send the error back for one bounded repair.
3. Cap retries and log failure modes by field.
4. Add deterministic fallback for critical fields, never silent guessing.
5. Track validation pass rate as a release metric.

## Verification checklist

- [ ] Pass rate measured on real samples.
- [ ] Retries bounded and logged.
- [ ] Downstream code never receives invalid data silently.

## Pitfalls and guardrails

- Repair loops can hallucinate values to satisfy schema; flag repaired fields.
- Do not loosen validation to hide model problems.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

AI agent workflow practice. Written originally for the Torve AI catalog; no third-party skill text copied.
