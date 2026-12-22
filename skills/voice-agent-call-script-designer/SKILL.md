---
name: voice-agent-call-script-designer
description: Design phone voice-agent conversations: greeting, intent handling, confirmations, fallbacks and human handoff. Use when building an AI receptionist, booking line, or outbound reminder call that must sound natural and never trap the caller.
---

# Voice Agent Call Script Designer

Voice has no back button. Every turn must offer progress, confirmation, or an exit.

## Scope and Inputs

- Call purpose, caller types, languages/accents expected, business hours.
- Systems the agent can act on: calendar, CRM, orders; what it must never promise.
- Compliance needs: recording disclosure, consent, opt-out for outbound.

## Workflow

1. **Opening contract.** Identify as an AI assistant where required, state what it can do in one sentence, and offer a human path early, not after failure.
2. **Intent map.** Top intents with example phrasings, required slots per intent, and the one clarifying question that resolves each ambiguity.
3. **Confirmation discipline.** Read back names, numbers, dates and amounts digit by digit where errors are costly; confirm before any irreversible action.
4. **Fallback ladder.** First miss: rephrase with options. Second miss: offer keypad or a short menu. Third: human handoff or callback with context summary.
5. **Latency and turn-taking.** Short sentences, natural pauses, barge-in handling, and filler that does not promise results ('one moment while I check').
6. **Test calls.** Script test scenarios: noisy line, accent variation, mid-call change of mind, angry caller, and silence. Review transcripts for loops.

## Quality Checks / Verification

- No test caller gets stuck in a loop; handoff always reachable.
- Costly details are confirmed before action.
- Disclosure and opt-out lines are present where required.
- Transcripts show short turns and clear next steps.

## Common Pitfalls

- Long monologues callers cannot interrupt.
- Collecting slots the agent cannot actually act on.
- Hiding the human option to inflate containment metrics.

## Expected Output

A call-flow script with intents, prompts, fallbacks, handoff rules, and test scenarios.

*Informed by trending voice-agent skills (Dec 2026); written originally.*
