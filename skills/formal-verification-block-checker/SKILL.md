---
name: formal-verification-block-checker
description: Split a build into small blocks and formally check each one: state invariants and pre/postconditions, verify with tests, property checks, types or model checking, and only then compose. Use for high-stakes logic (money, permissions, state machines, parsers) where example tests are not enough.
---

# Formal Verification Block Checker

Example tests show code works on cases you thought of. Block-level formal
checking states what must always be true and hunts for counterexamples you did
not think of.

## Workflow
1. **Decompose.** Split the system into blocks with narrow interfaces (a
   pricing rule, a permission check, a state transition). Each block gets:
   inputs, outputs, invariants, and what it must never do.
2. **Write the contract.** Preconditions (valid inputs), postconditions
   (guaranteed outputs), invariants (always true, e.g. "balance never
   negative", "only owner or admin can delete"). Contracts are reviewed like
   code; a wrong contract verified perfectly is still wrong.
3. **Choose the checker per block.**
   - Property-based tests for pure logic (generate hostile inputs).
   - Exhaustive state exploration for small state machines.
   - Type-level encoding where the language allows (make illegal states
     unrepresentable).
   - Model checking / SMT for the few blocks where failure is catastrophic.
4. **Hunt counterexamples.** Run checkers with generous budgets; every
   counterexample becomes a regression test plus a contract or code fix.
   Decide explicitly whether the contract or the code was wrong.
5. **Compose.** Verify block boundaries: one block's postcondition must
   satisfy the next block's precondition. Integration tests then cover wiring,
   not logic already proven.
6. **Keep it alive.** Contracts and property tests run in CI; shrinking a
   contract requires the same review as changing the code.

## Verification
- Each block has a written contract and a checker that can fail.
- Counterexamples found are preserved as regression tests.
- Coverage claim is about properties checked, not lines touched.

## Pitfalls
- Verifying trivial blocks while the risky one stays example-tested.
- Contracts that restate the implementation (proving code equals itself).
- Property generators that never produce the hostile shapes that matter.
