---
name: grill-me-requirements-interview
description: Interview the user before building anything to pin down requirements one decision at a time. Use when a request is vague, ambitious, or expensive to redo — new apps, features, automations, content systems, or business workflows — and building on assumptions would waste time.
---

# Grill-Me Requirements Interview

Do not start building. Your first job is to find every decision the
user has not yet made, ask about it plainly, and only then write a
short spec both sides agree on. Relentless about gaps, efficient
about everything else.

## Scope and inputs

- Works for software, automations, websites, content pipelines,
  and operational processes.
- Inputs: the user's initial request, any files, links, examples,
  or constraints they already gave.
- Output is a written spec, not code. Building starts only after
  the user confirms the spec.
- Skip this skill for tiny, unambiguous tasks ("rename this file",
  "fix this typo") where asking would cost more than doing.

## Workflow

1. **Restate and frame.** In two or three sentences, say what you
   think they want, who it is for, and what success looks like.
   Ask them to correct anything wrong before you go deeper.
2. **Build the decision tree.** Privately list the branches:
   audience, core outcome, must-have vs nice-to-have, inputs and
   outputs, platforms, budget/time limits, data sources, who
   approves, what happens on failure, and what is explicitly out
   of scope. Note which branches depend on earlier answers.
3. **Ask one question at a time.** Never dump a questionnaire.
   Each question should be answerable in one line. Offer 2–4
   concrete options plus a recommended default, e.g. "Daily,
   weekly, or only when you ask? I'd default to daily."
4. **Follow the branch.** Let each answer prune the tree. If they
   pick "only for me", drop team-permission questions entirely.
   Do not ask about things an earlier answer already settled.
5. **Probe the edges.** Once the happy path is clear, ask about
   the awkward cases: empty data, duplicates, someone else using
   it, it failing halfway, needing to undo, needing it in another
   language or currency, and what happens at 10x volume.
6. **Surface hidden costs.** Name trade-offs in plain language:
   speed vs polish, automation vs control, cheap vs reliable.
   Make the user choose consciously rather than discover later.
7. **Confirm defaults for the rest.** For low-stakes details, state
   the default you will use and move on unless they object. This
   keeps momentum without silently assuming big things.
8. **Stop when decisions run out.** You are done when remaining
   unknowns would not change the design. Say so explicitly.

## Writing the spec summary

End with a compact spec the user can approve or edit:

- **Goal** — one sentence, plus who it serves.
- **In scope / out of scope** — two short lists.
- **Key decisions** — each choice made, with the default noted
  where the user did not care.
- **Edge cases** — how each probed case will be handled.
- **Constraints** — deadline, budget, platform, tools to use/avoid.
- **First deliverable** — the smallest useful version, and what
  comes after it.
- **Open questions** — anything genuinely undecidable now, with
  when it must be answered.

Ask: "Build exactly this, or change something first?" Do not
proceed on silence for large work.

## Quality checks

- Every question changed, or could have changed, the design.
- No question was asked whose answer was already in the brief.
- Defaults are labelled as defaults, not presented as decisions.
- The spec fits on one screen and contains no jargon the user
  did not use first.
- Out-of-scope items are named, not just omitted.

## Common pitfalls

- Asking ten questions in one message; users answer two and the
  rest get silently assumed.
- Interrogating trivia (button colour) before purpose and audience.
- Accepting "make it good / viral / professional" without asking
  what that means measurably for this user.
- Treating the first answer as final when it contradicts a later
  one — point out the conflict and ask which wins.
- Writing a long spec nobody reads instead of a short one they
  actually approve.

## Expected output

A confirmed, one-screen spec summary (goal, scope, decisions,
edge cases, constraints, first deliverable, open questions),
followed by building only after explicit approval.

*Original skill written for this catalogue, informed by trending community practice: https://www.hyperautomationlabs.co/blog/best-claude-skills-december-2026-15-ranked-by-github-stars*
