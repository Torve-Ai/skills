---
name: agent-driven-3d-modeling-workbench
description: Model 3D objects through an agent using a scriptable engine or MCP/CLI: parametric parts, named components, iterative renders and export. Use when a product mockup, game asset or printable part is needed without manual modelling.
---

# Agent-Driven 3D Modeling Workbench

## When to use

A 3D asset is needed and the user can describe it better than model it.

## Inputs to gather first

Object description with dimensions, style references, target format (glTF/STL/FBX) and poly budget.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Decompose the object into named parametric parts with dimensions and materials.
2. Generate the model via script/CLI so every change is a parameter edit, not a rebuild.
3. Render turntable stills from fixed cameras; compare against references and list deltas.
4. Iterate part by part; keep versions so a bad change can roll back.
5. Export with correct scale/units, origin and naming; include the parameter sheet.

## Verification checklist

- [ ] Exports open cleanly in the target tool at correct scale.
- [ ] Renders reviewed from at least three angles.
- [ ] Parameter sheet matches the final model.

## Pitfalls and guardrails

- Do not ship non-manifold geometry for printing without a check.
- Licensed reference models are for study, not redistribution.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by the trending sculta agent 3D-modeling engine in December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
