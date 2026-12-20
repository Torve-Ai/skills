---
name: geo-aeo-citability-audit
description: Audit how citable a website is by AI answer engines such as ChatGPT, Perplexity, and Google AI Overviews, producing a scored report with prioritised fixes. Use when a user asks why their site is not cited in AI answers, wants GEO/AEO improvements, or wants an AI-visibility check before a content or SEO push.
---

# GEO / AEO Citability Audit

Assess whether AI answer engines can find, understand, trust, and quote a
site's content — and turn the gaps into concrete, ordered fixes.

## Scope and Inputs

- Site URL and, if available, its sitemap, robots.txt, and top 5–10 pages.
- The brand's canonical facts: legal/trading name, what it offers, location,
  pricing model, founder/team, and official profiles.
- 5–15 target questions a real customer would ask an AI assistant.
- Competitors the user believes are being cited instead (optional).
- Confirm you are auditing public pages only; never log in or scrape
  behind authentication without explicit permission.

## Workflow

1. **Crawler access.** Read robots.txt. Check rules for AI crawlers
   (e.g. GPTBot, OAI-SearchBot, PerplexityBot, Google-Extended, ClaudeBot,
   CCBot). Note whether search/retrieval bots are allowed even if training
   bots are blocked, and whether important paths are accidentally disallowed.
2. **Entity clarity.** On the homepage and About page, check that a stranger
   can answer in 10 seconds: who is this, what do they do, for whom, where.
   Flag vague slogans with no plain-language definition of the offering.
3. **Answer-first structure.** For each target question, find the best page.
   Score whether the direct answer appears in the first 1–2 sentences of a
   clearly headed section, before background or marketing copy.
4. **Extractability.** Check for short self-contained paragraphs, lists,
   tables, definitions, and dated facts an engine can lift cleanly. Flag
   answers buried in images, PDFs, scripts, or long unbroken prose.
5. **Structured data.** Inspect schema.org markup: Organization, WebSite,
   Article, FAQPage, Product, LocalBusiness as relevant. Validate required
   fields, `sameAs` profile links, and that markup matches visible content.
6. **Brand fact consistency.** Compare name, description, location, prices,
   and contact details across the site and major public profiles. List every
   contradiction; engines distrust entities whose facts disagree.
7. **Freshness and authority signals.** Check visible dates, author names
   with credentials, citations to primary sources, and original data or
   first-hand experience that gives an engine a reason to cite this site
   over a summary of it.
8. **Citation spot-check.** Where tools allow, ask 3–5 target questions of
   an answer engine and record whether the site is cited, mentioned without
   a link, or absent — with the date. Never invent results you did not see.
9. **Score.** Rate each area 0–5: crawler access, entity clarity,
   answer-first structure, extractability, schema, fact consistency,
   freshness/authority. Convert to a total out of 35 and a plain verdict.

## Quality Checks / Verification

- Every score cites a specific page URL and observed evidence, not a vibe.
- Robots.txt findings quote the exact directives found.
- Schema claims are based on markup actually present in the page source.
- Recommendations are ordered by impact ÷ effort, with the top 3 flagged.
- Distinguish confirmed facts from inferences throughout the report.

## Common Pitfalls

- Treating GEO as keyword stuffing; engines cite clear answers, not density.
- Blocking all AI bots while expecting AI citations — surface the trade-off
  and let the owner decide per bot type.
- Adding FAQ schema for questions not visible on the page.
- Recommending fake reviews, fabricated stats, or astroturfed mentions.
- Auditing only the homepage when citable answers live on deeper pages.

## Expected Output

A scored report: total and per-area scores with evidence, the citation
spot-check results, a contradiction list, and a prioritised fix list split
into quick wins (under a day), content work, and technical work — each fix
naming the page, the change, and how to verify it afterwards.

*Original skill written for this catalogue, informed by trending community practice; background: https://beket.ai/blog/best-claude-skills-aeo-geo/*
