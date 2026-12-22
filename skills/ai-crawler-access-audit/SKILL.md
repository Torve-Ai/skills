---
name: ai-crawler-access-audit
description: Audit how AI crawlers and answer engines can access a site: robots.txt rules, rendering, llms.txt, and citability basics. Use when a user wants their content discoverable and citable by AI search, or wants to restrict AI training crawlers deliberately.
---

# AI Crawler Access Audit

Decide policy first, then configure. Accidentally blocking the crawlers you want, or allowing ones you do not, are both common.

## Scope and Inputs

- Site URL, robots.txt, sitemap, and the owner's policy: welcome AI search, block training, or both separately.
- Priority pages that should be cited, and any paywalled/private areas.
- Server/CDN access for logs if available.

## Workflow

1. **Inventory crawler rules.** List current robots.txt groups; check for blanket blocks, conflicting rules, and rules for major AI crawlers (search vs training agents are different user-agents).
2. **Distinguish purposes.** Separate AI search/indexing crawlers (visibility) from training crawlers (model data) and apply the owner's policy to each group explicitly.
3. **Rendering check.** Fetch priority pages as a crawler would: is key content in server-rendered HTML, or hidden behind JavaScript, login or consent walls?
4. **Citability basics.** Clear headings, direct answers near the top, author/date signals, structured data, and an llms.txt index of key pages if the owner wants one.
5. **Log evidence.** Where logs exist, confirm which AI crawlers actually visit, what they fetch, and whether they hit errors or blocks.
6. **Document the policy.** Write the intended policy in plain language next to the rules so future edits do not silently reverse it.

## Quality Checks / Verification

- Robots rules match the stated policy for search vs training crawlers.
- Priority content is present in crawler-fetched HTML.
- No private/paywalled paths are exposed by the new rules.
- Policy is documented for the next editor.

## Common Pitfalls

- Blocking all bots and vanishing from AI answers unintentionally.
- Assuming robots.txt is access control; it is advisory only.
- Adding llms.txt while priority pages remain JavaScript-only.

## Expected Output

A crawler access report, corrected robots.txt, rendering/citability fixes, and a plain-language policy note.

*Informed by trending GEO/AEO and agent-readiness SEO skills (Dec 2026); written originally.*
