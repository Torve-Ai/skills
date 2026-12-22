---
name: godot-scene-connection-debugger
description: Debug broken Godot 4 scenes: missing node paths, disconnected signals, and GDScript errors after refactors. Use when a Godot project throws null-instance errors, buttons stop responding, or scenes break after renaming nodes.
---

# Godot Scene Connection Debugger

Most Godot breakage is references, not logic. Find every broken reference before rewriting scripts.

## Scope and Inputs

- Godot version, project or the failing scene/scripts, exact error messages.
- What changed recently: renamed nodes, moved scenes, refactored scripts.
- How to run the project or a minimal reproduction scene.

## Workflow

1. **Read the first error.** Fix errors in order; later null errors are usually fallout from the first failed node lookup or signal connection.
2. **Audit node paths.** Search scripts for get_node/$ paths and unique-name (%) references; confirm each target exists in the scene tree with that exact name.
3. **Audit signals.** List signal connections in scene files and code; check emitter, signal name, receiver method signature, and connections to freed nodes.
4. **Check scene instancing.** Instanced scenes with overridden properties, editable children, and inherited scenes are where silent breakage hides.
5. **Fix in a copy first.** Reproduce, patch references (prefer unique names or exported NodePaths over brittle paths), and re-run the failing flow.
6. **Prevent recurrence.** Adopt naming conventions, connect signals in code where scenes are instanced dynamically, and add a smoke-test scene that loads every major scene.

## Quality Checks / Verification

- Project runs the failing flow with no errors in the debugger.
- Every $/get_node path resolves; no orphan signal connections remain.
- Fixes prefer robust references over fragile absolute paths.
- A scene-load smoke check exists for next time.

## Common Pitfalls

- Rewriting scripts before checking references.
- Renaming nodes without searching scripts and animations for the old name.
- Connecting signals both in editor and code, causing double calls.

## Expected Output

A root-cause note, patched scenes/scripts, and a reference-audit checklist for the project.

*Informed by trending Godot debugging skills (Dec 2026); written originally.*
