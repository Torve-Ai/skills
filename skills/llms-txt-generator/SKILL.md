---
name: llms-txt-generator
description: Generate and validate an llms.txt file (and an optional llms-full.txt) that helps AI tools find a site's most important documentation and pages. Use when a user wants to add llms.txt to their site, improve how AI assistants read their docs, or check an existing llms.txt for format errors.
---

# llms.txt Generator

Produce a clean, spec-shaped `/llms.txt` index of a site's key pages, with
short honest summaries, plus an optional full-text companion file.

## Scope and Inputs

- Site root URL and sitemap URL (usually `/sitemap.xml`), or a docs folder.
- Which audiences matter most: developers, customers, support, partners.
- Pages to exclude: login, checkout, legal boilerplate, thin tag pages.
- Whether an `llms-full.txt` is wanted (full text of key docs in one file).
- Note: llms.txt is a community proposal, not a guarantee of AI citation;
  say so plainly if the user expects guaranteed visibility.

## Workflow

1. **Inventory.** Fetch the sitemap (follow nested sitemaps) and list URLs
   with last-modified dates. For a local docs repo, walk the Markdown tree.
2. **Select.** Keep pages that answer real questions: getting started,
   core concepts, API/reference, pricing, key product pages, support.
   Prefer 10–60 links; a dump of every URL defeats the purpose.
3. **Group.** Organise links under a few `##` sections by task or audience
   (e.g. `## Docs`, `## API`, `## Optional` for secondary material).
4. **Summarise.** Write a one-line summary per link from the page's actual
   content — what it covers and who it is for. Never copy marketing claims
   you have not verified on the page.
5. **Draft the file** in the conventional shape:
   - `# Site or Product Name` as the only H1.
   - A `>` blockquote with a 1–3 sentence summary of what the site is.
   - Optional short paragraphs of essential context (versions, constraints).
   - `## Section` headings with `- [Title](URL): summary` list items.
   - `## Optional` last, for links an AI may skip when context is tight.
6. **Optional llms-full.txt.** Concatenate the full Markdown text of the
   selected docs in reading order, each preceded by its title and source
   URL. Strip navigation, scripts, and boilerplate. Warn if the result is
   extremely large and suggest trimming to the core set.
7. **Validate.** Check: single H1, blockquote present, every link absolute
   and returning 200, no duplicate URLs, summaries present, file is plain
   UTF-8 Markdown, and it will be served from the site root as
   `text/plain` or `text/markdown`.
8. **Maintenance plan.** Note how to regenerate when docs change: tie it to
   the docs build or sitemap generation, review quarterly, and remove links
   to retired pages promptly.

## Quality Checks / Verification

- Every URL in the file was fetched or confirmed against the sitemap.
- Summaries match page content; no invented features or prices.
- Link count and section count are reported, with excluded categories named.
- The file parses as Markdown and follows the H1 → blockquote → sections
  order with no HTML mixed in.

## Common Pitfalls

- Listing hundreds of URLs; curation is the whole point of the format.
- Relative links, which break when the file is read out of context.
- Stale links to removed pages — worse than no file at all.
- Putting secrets, staging URLs, or internal docs in a public file.
- Promising ranking or citation benefits the format cannot guarantee.

## Expected Output

The ready-to-publish `llms.txt` content (and `llms-full.txt` if requested),
a short validation report (links checked, dead links found, sections used),
placement instructions for the site root, and a one-paragraph maintenance
note the owner can hand to whoever updates the docs.

*Original skill written for this catalogue, informed by trending community practice; background: https://beket.ai/blog/best-claude-skills-aeo-geo/*
