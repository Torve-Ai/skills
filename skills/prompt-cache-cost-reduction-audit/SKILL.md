---
name: prompt-cache-cost-reduction-audit
description: Audit prompt caching to cut LLM costs: stable prefixes, cache hit rates, TTL choices and prompt restructuring. Use when API bills grow faster than usage.
---

# Prompt Cache Cost Reduction Audit

## When to use

Repeated context should be paid for once, not every call.

## Inputs to gather first

API usage logs, prompt templates, provider caching rules, and cost breakdown.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Measure cache hit rate per task; find prompts that change early tokens every call.
2. Move stable instructions and documents to the front; put variable data last.
3. Check TTL against real call patterns; longer is not always cheaper.
4. Remove duplicated context the model does not need for the task.
5. Re-measure cost and quality after changes; report savings with evidence.

## Verification checklist

- [ ] Hit rate measured before and after.
- [ ] Quality spot-checked after restructuring.
- [ ] Savings calculated from real usage, not list prices.

## Pitfalls and guardrails

- Caching sensitive data needs provider data-policy review.
- Do not break instruction order just to chase cache hits.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

AI cost-optimisation practice. Written originally for the Torve AI catalog; no third-party skill text copied.
