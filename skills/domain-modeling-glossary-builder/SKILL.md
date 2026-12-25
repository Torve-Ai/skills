---
name: domain-modeling-glossary-builder
description: Build a shared domain glossary and bounded-context map so humans and coding agents use the same words for the same concepts. Use at project start or when terminology arguments keep recurring.
---

# Domain Modeling Glossary Builder

## When to use

At project start or when terminology arguments keep recurring.

## Inputs to gather first

- Existing docs, code naming and stakeholder vocabulary
- The core workflows the system supports
- Known synonym collisions (same word, two meanings)

## Workflow

### 1. Harvest the words in use

Collect terms from code, tickets, support chats and stakeholder speech. Note where the same concept has three names and where one name covers three concepts.

### 2. Define by example and counter-example

Each glossary entry: definition, an example that qualifies, and a near-miss that does not. Counter-examples are where precision lives.

### 3. Draw bounded contexts

Group terms into contexts where they have one meaning; the same word may legitimately differ across contexts if the boundary is explicit.

### 4. Rename code to match

Schedule renames so code, API and UI use glossary terms. A glossary the codebase ignores becomes shelfware.

### 5. Keep it living

Add terms during design reviews, and let agents read the glossary file at session start so generated code speaks the domain language.

## Verification checklist

- [ ] Every core term has definition, example and counter-example
- [ ] Synonym collisions resolved or bounded explicitly
- [ ] Code naming aligned or renames scheduled
- [ ] Glossary is read by the team and by coding agents

## Pitfalls

- Defining terms nobody uses while real collisions persist
- One giant context where 'account' means four things
- Writing the glossary once and never updating it

## Source note

Written originally for the Torve AI catalog, inspired by current trending practice: Trending engineering skills (domain-modeling). No third-party text is copied; verify licences before reusing any external material.
