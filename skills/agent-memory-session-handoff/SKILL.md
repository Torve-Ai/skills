---
name: agent-memory-session-handoff
description: Design memory and session-handoff practices for AI agents so work survives context resets — what to store, how to summarise, and how the next session resumes. Use when building long-running agents, multi-session projects, or fixing agents that forget decisions.
---

# Agent Memory and Session Handoff

An agent that forgets every decision re-litigates the whole project each
session. Memory is a designed artifact: small, current, and written for the
next session, not a transcript dump.

## Scope and Inputs

- The agent's job, session length, and where state can persist (files, DB, repo).
- What must survive: decisions, preferences, progress, open questions, artifacts.
- Privacy boundaries: what must never be stored (secrets, personal data).
- How the next session starts and what it reads first.

## Workflow

1. **Define memory tiers.** Working notes for the current task, project memory
   for durable decisions, and user preferences. Each tier has an owner,
   a size budget, and a pruning rule.
2. **Write decisions, not transcripts.** Record what was decided, why, and
   what was rejected — the reasoning the next session would otherwise redo.
3. **Handoff note format.** End every session with: goal, current state,
   completed with evidence, next step, blockers, and files changed. Short
   enough to read in one minute.
4. **Resume protocol.** Next session reads the handoff and project memory
   before acting, verifies claimed state against reality (files, commits),
   and only then continues.
5. **Keep it current.** Update memory when facts change; delete or supersede
   stale entries explicitly so old instructions do not fight new ones.
6. **Guard the store.** Never write credentials, tokens, or sensitive personal
   data into memory files; reference where they live instead.
7. **Test the handoff.** Start a fresh session with only the memory artifacts
   and see whether it can state the goal, state, and next step correctly.

## Quality Checks / Verification

- A fresh session resumes correctly from memory alone in a test.
- Memory files stay within budget and contain no secrets.
- Stale or contradicted entries are marked superseded, not left ambiguous.
- Handoff notes name evidence (paths, commits), not just claims.

## Common Pitfalls

- Dumping full transcripts that no future session will read.
- Recording conclusions without reasons, inviting re-litigation.
- Letting memory grow unbounded until it crowds out the task context.
- Trusting memory over reality when files or systems have moved on.

## Expected Output

A memory-tier design, handoff note template, resume protocol, pruning rules,
and a fresh-session test result.

*Original skill written for this catalogue, informed by trending agent-workflow practice.*
