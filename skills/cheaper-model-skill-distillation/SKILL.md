---
name: cheaper-model-skill-distillation
description: Distil a task that currently needs an expensive frontier model into a skill, prompt pack and eval set that a cheaper model can run reliably: capture expert traces, extract rules, test the small model, and iterate until quality holds. Use to cut API cost on repeated agent tasks.
---

# Cheaper-Model Skill Distillation

If a task runs daily on a frontier model, much of its quality usually comes
from structure, not raw intelligence. Distillation moves that structure into
instructions a cheaper model can follow, and proves it with evals.

## Workflow
1. **Pick the task.** High volume, repeatable, verifiable output (classification,
   extraction, formatting, routine drafting). Tasks needing open-ended
   judgement distil poorly; say so early.
2. **Collect gold traces.** Run the frontier model on 30-100 representative
   inputs; keep inputs, outputs, and the reasoning steps that mattered
   (checks performed, edge cases handled, format decisions).
3. **Extract the skill.** Write explicit rules: decision criteria, worked
   examples (including tricky negatives), output schema, self-check list, and
   escalation triggers ("if X, stop and hand back"). Examples beat adjectives.
4. **Eval set.** Freeze a held-out test set with expected outputs or a scoring
   rubric. Score frontier vs cheap model with the skill; measure accuracy,
   format validity and failure types, not vibes.
5. **Iterate on failures.** Each failure becomes a rule, example or schema
   constraint. Re-run the full eval after each change to catch regressions.
6. **Route in production.** Cheap model first, automatic escalation to the
   frontier model on low confidence, schema failure or escalation triggers.
   Log escalation rate; it is your true cost and quality signal.

## Verification
- Cheap-model score within an agreed margin of frontier on the held-out set.
- Cost per successful task (including escalations) actually lower.
- Eval set re-run on any model version change before rollout.

## Pitfalls
- Distilling from traces that contain the frontier model's mistakes; curate.
- Overfitting rules to the eval set; keep a second untouched set for finals.
- Ignoring latency and rate limits of the cheaper route at real volume.
