---
name: diagram-design-system-builder
description: Design clear technical and business diagrams with a consistent system: node shapes, connector rules, colour semantics and layout grids. Use when a user needs architecture, flow, sequence or org diagrams that look designed rather than clip-arty, in docs, decks or code.
---

# Diagram Design System Builder

A diagram is an argument. If the reader cannot trace the main path in five seconds, the layout is wrong.

## Scope and Inputs

- What the diagram must explain and to whom; source material or system description.
- Output format: SVG, Mermaid, draw.io, slides, or code-rendered.
- Brand colours/fonts if it must match existing documents.

## Workflow

1. **One message per diagram.** Write the sentence the diagram proves; split into multiple diagrams if there are two sentences.
2. **Semantic shapes.** Assign shape/colour meanings once: actor, service, data store, external system, decision. Legend included, never colour alone.
3. **Layout grid.** Align nodes on a grid, flow left-to-right or top-to-bottom consistently, route connectors orthogonally with minimal crossings.
4. **Label discipline.** Verb labels on arrows (sends, stores, approves), short node names, detail pushed to footnotes or a table below.
5. **Hierarchy.** Main path visually dominant; supporting elements muted. Whitespace is a feature, not wasted space.
6. **Export and reuse.** Vector export, editable source kept, and the token set documented so the next diagram matches.

## Quality Checks / Verification

- Main path traceable in five seconds by a fresh reader.
- Every colour/shape meaning is in the legend and used consistently.
- No connector crosses a node label; text is legible at final size.
- Editable source and vector export both delivered.

## Common Pitfalls

- Rainbow palettes where colour carries no meaning.
- Auto-layout spaghetti accepted without manual routing.
- Cramming a whole system into one unreadable poster.

## Expected Output

The diagram in editable and export formats, plus a small token/legend spec for reuse.

*Informed by trending diagram-design skills (Dec 2026); written originally.*
