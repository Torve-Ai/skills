---
name: local-llm-hardware-fit-picker
description: Pick local LLMs that actually fit your hardware: VRAM/RAM maths, quantisation trade-offs, context length and speed estimates. Use before downloading multi-GB models that will not run.
---

# Local LLM Hardware Fit Picker

## When to use

The best local model is the largest one your machine runs at usable speed.

## Inputs to gather first

GPU/VRAM, RAM, CPU, storage, use case, context needs, OS/runtime.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Calculate memory: parameters x bytes-per-weight at chosen quantisation, plus KV cache for context.
2. Shortlist models by task (chat, code, vision) within the memory budget with headroom.
3. Estimate tokens/sec from memory bandwidth; set expectations before download.
4. Test with a fixed prompt set for quality, speed and thermal throttling.
5. Record the winning config: model, quant, context, runtime flags.

## Verification checklist

- [ ] Memory maths done before download.
- [ ] Speed measured on real prompts.
- [ ] Config recorded for reproducibility.

## Pitfalls and guardrails

- Context length eats memory; budget KV cache.
- Check model licence for your intended use.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Inspired by trending local-model fit tools, December 2026. Written originally for the Torve AI catalog; no third-party skill text copied.
