---
name: lazy-senior-dev-simplicity-review
description: Review code or a plan like a lazy senior developer: hunt for over-engineering, premature abstraction and unneeded dependencies, and propose the smallest change that solves the real problem. Use before merging large diffs, adding frameworks, or when a fix feels heavier than the bug.
---

# Lazy Senior Dev Simplicity Review

The best code is the code you do not write. This review channels the senior
dev who has maintained enough clever systems to fear them.

## Review questions (in order)
1. **Is this needed at all?** What breaks if we do nothing for a month? Which
   real user or incident asked for this?
2. **Does it already exist?** Search the codebase, standard library and
   current dependencies before adding anything. Half of new utilities
   duplicate an existing helper.
3. **Smallest change?** Could a config tweak, a deleted branch, or ten lines
   in the existing module solve it? Prefer editing over adding files.
4. **Abstraction audit.** Every new interface, factory or config option must
   name its second real user today, not a hypothetical future one. One
   implementation means no interface yet.
5. **Dependency audit.** New dependency: maintenance status, size, licence,
   what it replaces, and the cost of the 30 lines it saves. Prefer boring,
   already-present tools.
6. **Failure surface.** What new ways can this break, page someone, or need
   migration later? Simplicity is measured over years, not the diff.
7. **Deletion opportunities.** What does this change let us remove? A diff
   that only adds is a smell.

## Output
- Verdict: ship as-is, shrink (with the specific smaller design), or stop
  (not needed / already exists, with pointers).
- The three largest simplifications, each with estimated lines/files saved.
- Anything genuinely complex that earns its complexity, said plainly.

## Pitfalls
- Laziness as an excuse for missing error handling, tests or security checks;
  simple is not sloppy.
- Golfing code into unreadable one-liners; clarity beats brevity.
- Blocking needed work with hypothetical simplicity that shifts cost elsewhere.
