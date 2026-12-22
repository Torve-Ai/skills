---
name: tdd-red-green-refactor-coach
description: Coach test-driven development in small cycles: failing test, minimal implementation, refactor with safety. Use when adding features or fixing bugs in code with a test runner, especially where regressions are expensive.
---

# TDD Red Green Refactor Coach

The test is the spec you can run. Keep cycles minutes long so failures stay informative.

## Scope and Inputs

- Codebase and test runner, feature or bug to implement.
- Existing test style and coverage expectations.
- Areas that are hard to test (UI, time, randomness, network).

## Workflow

1. **Pick one behaviour.** Write the smallest test that describes one observable behaviour; name it by behaviour, not implementation.
2. **Red: watch it fail.** Run it and confirm it fails for the right reason. A test that passes immediately proves nothing.
3. **Green: minimal code.** Write the least code that passes, even if ugly. Resist building the general solution early.
4. **Refactor under green.** Clean names, duplication and structure while tests stay green; re-run after each small change.
5. **Bug-fix variant.** Reproduce the bug as a failing test first, fix, then keep the test as a regression guard.
6. **Hard-to-test seams.** Inject clocks/randomness, fake network at the boundary, and test UI logic separately from rendering.

## Quality Checks / Verification

- Every new behaviour has a test that failed before the code existed.
- Refactors happen only with a green suite.
- Bug fixes include a regression test.
- Test names read as behaviour statements.

## Common Pitfalls

- Writing all tests after the implementation and calling it TDD.
- Testing implementation details, making refactors painful.
- Huge cycles where a failure could mean anything.

## Expected Output

A test suite grown behaviour by behaviour, with implementation and refactor notes.

*Informed by trending engineering-methodology skills (Dec 2026); written originally.*
