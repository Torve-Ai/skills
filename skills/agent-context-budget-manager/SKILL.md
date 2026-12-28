---
name: agent-context-budget-manager
description: Manage an agent's context window like a budget: compress tool output, keep a rolling summary, offload detail to files and recall on demand so long tasks do not hit limits or forget decisions. Use for multi-hour agent sessions.
---

# Agent Context Budget Manager

## When to use

Long agent work degrades: limits hit, early decisions forgotten, huge tool outputs drown the signal.

## Inputs to gather first

Task goal, context limit, tools in use, and what must never be forgotten (decisions, IDs, constraints).

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Pin a small always-present block: goal, constraints, decisions log, open questions.
2. Summarise tool output at the source: counts, diffs and excerpts instead of full dumps; save raw output to files with pointers.
3. At fixed checkpoints, write a rolling summary (done, doing, next, risks) and drop stale detail.
4. Recall from files by search when a detail is needed instead of carrying everything.
5. Before irreversible steps, re-read the pinned block and the relevant file section aloud in the reply.

## Verification checklist

- [ ] Pinned block fits on one screen and is current.
- [ ] Any dropped detail is recoverable from a named file.
- [ ] Summaries never contradict the decisions log.

## Pitfalls and guardrails

- Do not compress away exact identifiers, prices or error messages.
- A summary is not evidence — verify against the raw file before acting.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by the trending context-mode skill in December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
