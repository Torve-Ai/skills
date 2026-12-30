---
name: rag-chunking-retrieval-quality-tuner
description: Tune RAG chunking and retrieval: chunk size, overlap, metadata, hybrid search and reranking, measured with a question set. Use when answers miss facts that exist in the documents.
---

# RAG Chunking Retrieval Quality Tuner

## When to use

Retrieval should find the right passage before generation starts.

## Inputs to gather first

Document corpus, sample questions with known answers, current pipeline settings.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Build a 30-50 question test set from real user questions.
2. Baseline retrieval: is the correct passage in the top results?
3. Tune chunk size/overlap by document type; keep headings with their text.
4. Add metadata filters and hybrid keyword+vector search where names/numbers matter.
5. Add reranking only if it measurably improves the test set.

## Verification checklist

- [ ] Test set results recorded per change.
- [ ] Citations point to retrieved passages.
- [ ] No tuning by vibes; every change measured.

## Pitfalls and guardrails

- Bigger chunks are not always better; watch context dilution.
- Keep private documents out of shared indexes.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

AI application practice. Written originally for the Torve AI catalog; no third-party skill text copied.
