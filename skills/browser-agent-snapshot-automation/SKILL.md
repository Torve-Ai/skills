---
name: browser-agent-snapshot-automation
description: Automate browser tasks for an agent using accessibility snapshots and stable element references instead of brittle selectors. Use for QA flows, form testing and repeatable web chores on sites you are authorised to use.
---

# Browser Agent Snapshot Automation

## When to use

For qa flows, form testing and repeatable web chores on sites you are authorised to use.

## Inputs to gather first

- The task flow and the site, with authorisation to automate it
- Test account credentials handled through a secure vault, never pasted in prompts
- Success criteria that can be checked on the page

## Workflow

### 1. Snapshot before acting

Capture the accessibility tree and reference elements by their snapshot IDs. Re-snapshot after navigation or major DOM change; stale refs cause silent misclicks.

### 2. Act in small verified steps

One action, then verify the expected state change before continuing. Long blind action chains fail at step nine with no clue which step broke.

### 3. Handle auth safely

Log in through the site's normal flow with vault-supplied credentials, respect rate limits and terms, and stop at CAPTCHAs or challenges meant for humans.

### 4. Make runs reproducible

Log each action, snapshot hash and screenshot at decision points so a failed run can be replayed and diagnosed.

### 5. Assert outcomes, not clicks

Finish by checking the success criteria on the page or via a read-back, not by assuming the last click worked.

## Verification checklist

- [ ] Element refs come from fresh snapshots, not guessed selectors
- [ ] Each step verified before the next runs
- [ ] Credentials never appear in prompts or logs
- [ ] Final state asserted against success criteria

## Pitfalls

- Automating a site whose terms forbid it
- Hard-coding brittle CSS paths that break on redesign
- Retrying a failed purchase or submission blindly

## Source note

Written originally for the Torve AI catalog, inspired by current trending practice: Trending agent-browser skills. No third-party text is copied; verify licences before reusing any external material.
