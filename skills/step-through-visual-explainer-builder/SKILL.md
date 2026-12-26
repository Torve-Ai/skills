---
name: step-through-visual-explainer-builder
description: Build a step-through visual explanation of a concept: a figure or simulation checked against a running model, a voice/text narration, and moments where the reader predicts and practises. Use for teaching maths, science, algorithms or systems where passive reading is not enough.
---

# Step-Through Visual Explainer Builder

The format that works: show a model running, narrate one idea at a time, and
make the reader predict before revealing. Prediction is where learning happens.

## Workflow
1. **Concept and misconception.** Name the concept and the one wrong intuition
   most learners bring. The explainer exists to replace that intuition.
2. **Running model.** Implement the smallest honest simulation or worked model
   (code, spreadsheet, or precise diagram states). Every figure in the
   explainer must be generated from this model, never hand-drawn numbers.
3. **Step script.** 5-10 steps. Each step: one visual state, 1-3 sentences of
   narration, and exactly one new idea. Order steps so each answers the
   question the previous step raises.
4. **Prediction gates.** Before key reveals, ask the reader to predict
   ("what happens to the period if mass doubles?") with 2-4 options or a
   slider. Reveal with the model, then explain the gap if they were wrong.
5. **Practice.** End with 3 practice items of rising difficulty, generated
   from the same model with different parameters, with worked solutions hidden
   until attempted.
6. **Voice and accessibility.** Narration script doubles as captions; every
   figure gets alt text stating the takeaway, not just the contents.

## Verification
- Re-run the model: every number and figure in the text matches its output.
- A reader who skips narration but does predictions still learns the core.
- No step introduces two new ideas at once.

## Pitfalls
- Decorative animation that does not come from the model teaches wrong values.
- Prediction gates with obviously silly options teach nothing; make distractors
  match real misconceptions.
- Walls of text between steps break the rhythm; keep narration tight.
