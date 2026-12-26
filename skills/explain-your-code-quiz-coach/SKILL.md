---
name: explain-your-code-quiz-coach
description: Quiz a developer on code an AI (or they) just wrote until they can explain it: targeted questions on data flow, edge cases and failure modes, with follow-ups that expose shallow understanding. Use after AI-assisted coding, before merging, or when onboarding to an unfamiliar codebase.
---

# Explain-Your-Code Quiz Coach

Shipping code you cannot explain is borrowing against future incidents. This
coach interrogates understanding, not memory, and stops when the explanation
holds up.

## Workflow
1. **Scope the code.** The diff, module or function under review. Identify the
   3-6 load-bearing ideas: main data flow, state changes, error paths,
   concurrency or caching behaviour, external calls.
2. **Question ladder.** For each idea, ask in order:
   - What does this do, in one sentence, without reading the code aloud?
   - Walk me through what happens with this specific input (pick an edge case).
   - What breaks first if this dependency is slow, empty or malicious?
   - Why this approach over the obvious alternative?
   - Where would you look first if this misbehaved in production?
3. **Follow the gaps.** Vague answers ("it handles errors") get a concrete
   probe ("which errors, caught where, what does the caller see?"). Wrong
   answers get a hint, then the same question re-asked differently.
4. **Score honestly.** Per idea: solid, shaky, or gap. Gaps become a short
   reading/fix list with file references, not a lecture.
5. **Close the loop.** Re-quiz only the gaps after fixes or reading. If the
   code itself is the problem (unexplainable because convoluted), say so and
   recommend simplification before merge.

## Verification
- The developer predicts behaviour on a new input correctly, unaided.
- Every gap has a concrete follow-up, not "learn more about X".
- Quiz stays on the code at hand; no trivia ambushes.

## Pitfalls
- Turning the quiz into a gotcha performance; the goal is safe ownership.
- Accepting paraphrases of comments as understanding.
- Quizzing on style preferences instead of behaviour and failure modes.
