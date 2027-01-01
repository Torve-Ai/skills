---
name: multi-coding-agent-side-by-side-orchestrator
description: Orchestrate several coding agents side by side on one repo: worktree isolation, task partitioning, comparison of outputs and merge discipline. Use when parallel agents should speed work, not collide.
---

# Multi Coding Agent Side-by-Side Orchestrator

## When to use

Parallel agents need isolated workspaces and one merge owner.

## Inputs to gather first

Repo, agents available, task list, branch/worktree policy, review capacity.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Give each agent its own git worktree/branch and a non-overlapping task slice.
2. Write a shared brief: conventions, files off-limits, definition of done.
3. Compare outputs on tests and diff size before choosing what merges.
4. Merge sequentially with tests after each merge; resolve conflicts by the human owner.
5. Log which agent produced what for later quality comparison.

## Verification checklist

- [ ] Worktrees isolated, tasks non-overlapping.
- [ ] Tests pass after each merge.
- [ ] Authorship logged per change.

## Pitfalls and guardrails

- Agents editing the same files in parallel create merge chaos.
- Do not let agents approve or merge their own work.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending multi-agent orchestrators, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
