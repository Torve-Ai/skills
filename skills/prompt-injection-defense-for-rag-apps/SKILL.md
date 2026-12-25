---
name: prompt-injection-defense-for-rag-apps
description: Harden your own retrieval-augmented or tool-using AI app against prompt injection from documents, web pages and user input. Use before exposing an assistant to untrusted content.
---

# Prompt Injection Defense for RAG Apps

## When to use

Before exposing an assistant to untrusted content.

## Inputs to gather first

- Where untrusted text enters: documents, web, tickets, user messages
- Tools the model can call and their side effects
- Data the assistant must never reveal or act on

## Workflow

### 1. Treat retrieved text as data

Instruct and architect so document content is quoted material, never instructions. Separate system, developer, user and retrieved channels in the prompt structure.

### 2. Constrain tools, not just words

Give tools allowlisted parameters, read-only defaults and human confirmation for state-changing actions. A fooled model with a harmless toolset is an annoyance, not a breach.

### 3. Validate outputs before acting

Check model-proposed actions against policy in code: recipient allowlists, amount limits, schema validation. Never let free text become a command unchecked.

### 4. Test with your own injections

Maintain a red-team set of injection attempts against your staging app — hidden instructions in documents, fake system messages, exfiltration requests — and track pass rate per release.

### 5. Log and review

Log tool calls with the retrieved sources that influenced them, so incidents can be reconstructed.

## Verification checklist

- [ ] Retrieved content cannot issue instructions to tools
- [ ] State-changing tools require policy checks or human confirmation
- [ ] Injection test set runs against staging each release
- [ ] Tool calls logged with influencing sources

## Pitfalls

- Relying on a system-prompt sentence as the only defence
- Giving the assistant broad write access 'for convenience'
- Testing injections against other people's AI products

## Source note

Written originally for the Torve AI catalog, inspired by current trending practice: AI application-security practice. No third-party text is copied; verify licences before reusing any external material.
