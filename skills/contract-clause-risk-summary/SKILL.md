---
name: contract-clause-risk-summary
description: Summarise a contract's key clauses and flag unusual or one-sided terms in plain language so a non-lawyer can prepare questions for counsel. Use when reviewing vendor, freelance, SaaS, or employment contracts before signing. This is information, not legal advice.
---

# Contract Clause Risk Summary

Translate contract language into plain consequences and a question list.
This skill informs preparation; it does not replace a qualified lawyer,
and it must say so in every output.

## Scope and Inputs

- The full contract text, including exhibits and referenced terms.
- The user's role (buyer, freelancer, employee) and what they care about most.
- Jurisdiction if stated, deal value, and signing deadline.
- Any clauses already negotiated or non-negotiable per the counterparty.

## Workflow

1. **Map the document.** Parties, term, renewal, termination rights, payment,
   deliverables, and governing law — the skeleton before the details.
2. **Clause-by-clause plain summary.** For each material clause: what it
   says, what it means for the user in practice, and a risk rating
   (standard / watch / one-sided) with the reason.
3. **Hunt the sharp edges.** Unlimited liability, broad IP assignment,
   non-compete scope, auto-renewal with price increases, unilateral change
   rights, indemnities, data use, and dispute venue.
4. **Check internal consistency.** Definitions used consistently, exhibits
   actually attached, numbers matching between body and schedules.
5. **Compare to market norms.** Note where terms differ from what is typical
   for this contract type, without inventing legal precedent.
6. **Prepare the ask list.** For each flagged clause: the concern, a
   reasonable fallback position, and the question to put to counsel or the
   counterparty.
7. **Decision brief.** One page: sign as-is risks, must-fix items, and
   nice-to-have changes, ordered by consequence.

## Quality Checks / Verification

- Every flagged clause quotes or precisely references its section number.
- Plain-language summaries do not overstate or soften the actual text.
- Output states clearly it is not legal advice and recommends counsel for
  high-value or high-risk agreements.
- No clause is rated risky without a stated practical consequence.

## Common Pitfalls

- Summarising only the main body and ignoring exhibits and linked terms.
- Treating standard boilerplate as sinister, or one-sided terms as standard.
- Giving a definitive "safe to sign" verdict.
- Missing auto-renewal and termination-notice windows.

## Expected Output

A plain-language clause map with risk ratings, the sharp-edge list with
section references, negotiation ask list, and a one-page decision brief.

*Original skill written for this catalogue, informed by legal-document review practice.*
