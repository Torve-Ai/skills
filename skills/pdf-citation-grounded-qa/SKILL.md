---
name: pdf-citation-grounded-qa
description: Answer questions over a set of PDFs/documents with grounded citations: chunk and index locally, retrieve passages, answer only from retrieved text with page-level citations, and say when the documents do not contain the answer. Use for contracts, manuals, papers and reports where hallucinated answers are unacceptable.
---

# PDF Citation-Grounded Q&A

When the answer must come from the documents and nowhere else, retrieval and
citation discipline matter more than model size.

## Workflow
1. **Ingest.** Extract text with page numbers preserved (and table structure
   where feasible). OCR scanned pages; flag pages where extraction quality is
   poor instead of silently indexing garbage.
2. **Chunk by meaning.** Split on headings/sections with overlap, keeping
   document name, page range and section title on every chunk. Tables and
   clause lists stay intact as single chunks where possible.
3. **Index locally.** Embeddings or keyword index stored with the documents;
   note privacy: confidential sets stay on local infrastructure.
4. **Retrieve then answer.** For each question, retrieve top passages, then
   answer using only those passages. Every factual claim carries a citation
   (document, page, section). Quote key wording for definitions and numbers.
5. **Refuse gracefully.** If retrieved passages do not answer the question,
   say so and show the closest passages found. Never fill gaps from general
   knowledge without labelling it as outside the documents.
6. **Cross-document checks.** For comparisons ("which contract has the longer
   notice period?"), retrieve from each document separately and cite both
   sides before concluding.

## Verification
- Spot-check citations: open the cited page, confirm the claim is there.
- Test with a question the documents cannot answer; expect a refusal.
- Numbers and dates quoted exactly, with units and context.

## Pitfalls
- Chunking that separates a number from its heading or footnote.
- Citations to the wrong page after PDF re-export; cite section too.
- Answering from the model's memory of a famous document instead of the copy
  provided, which may differ.
