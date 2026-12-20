---
name: mcp-server-tool-designer
description: Design Model Context Protocol (MCP) server tools that an AI agent can use reliably — clear naming, strict input schemas, helpful errors, pagination, least-privilege scopes, and agent-in-the-loop testing. Use when building or reviewing an MCP server, wrapping an API for agents, or debugging why an agent misuses your tools.
---

# MCP Server Tool Designer

An agent only knows what your tool definitions tell it. This skill designs MCP tools that are discoverable, hard to misuse, and honest about failure — so the agent succeeds on the first or second try instead of guessing.

## Scope and Inputs

- Inputs: the underlying API or system, the tasks users will ask an agent to do with it, and what must never happen (deletes, payments, bulk sends).
- List the five most common user intents first; design tools around intents, not around raw REST endpoints.
- Decide read vs write tools explicitly; writes get stricter schemas and confirmation-friendly design.

## Workflow

1. **Name tools by verb and object.** Use consistent, specific names like `search_invoices`, `get_invoice`, `create_invoice_draft` — never vague names like `process` or `handle_data`. Avoid names that collide with tools from other servers.
2. **Write descriptions for the model.** Each description states what the tool does, when to use it, when not to, and what it returns. Include one short example of a good call. Assume the agent reads nothing else.
3. **Make schemas strict and forgiving.** Type every parameter, mark required vs optional, use enums for fixed choices, set sensible defaults, and accept common formats (for example, dates) by normalising server-side. Reject unknown fields with a message naming the valid ones.
4. **Return agent-shaped results.** Structured, compact output: IDs, names, key fields, and a total count — not raw HTML or thousand-line JSON dumps. Truncate long text with a note and a way to fetch more.
5. **Paginate everything list-like.** `limit` with a sane default and maximum, plus a cursor or offset, and `has_more` in the response so the agent knows to continue.
6. **Write errors that teach.** Error messages say what was wrong, what valid input looks like, and what to try next ("invoice_id must look like INV-1234; use search_invoices to find IDs"). Distinguish not-found, permission, validation, and rate-limit errors.
7. **Apply least privilege.** Scope credentials to the minimum the tools need, separate read-only and write tools, require explicit parameters for destructive actions (no default-true force flags), and log every write with who/what requested it.
8. **Test with a real agent.** Give an agent ten realistic tasks in plain language and watch which tools it picks, what it passes, and where it gets stuck. Fix descriptions and schemas based on observed misuse, then re-test.

## Quality Checks

- A fresh agent completes the core tasks without human hints about tool names.
- Invalid inputs produce instructive errors, never stack traces or silent empty results.
- No tool can delete or send in bulk without an explicit, specific parameter.
- List tools respect limits and report totals accurately.
- Tool descriptions contain no stale endpoints, renamed fields, or copied boilerplate.

## Common Pitfalls

- One mega-tool with a `action` parameter doing ten unrelated things.
- Descriptions written for humans browsing docs, not for a model choosing between tools.
- Returning entire database rows when the agent needed three fields.
- Write tools that succeed silently with no ID or confirmation in the response.
- Testing only with hand-written calls, never with an agent choosing freely.

## Worked Example: Invoice Tools

- `search_invoices(query, status, limit, cursor)` returns ID, customer, amount, status, and `has_more`.
- `get_invoice(invoice_id)` returns full detail for one invoice; unknown IDs return a not-found error suggesting search first.
- `create_invoice_draft(customer_id, lines)` creates a draft only — sending is a separate, explicit tool.
- `send_invoice(invoice_id)` requires the exact ID, returns the sent timestamp, and refuses drafts with zero total.
- Scopes: read tools use a read-only key; draft/send tools use a separate write key with audit logging.

## Decision Rules

- If two tools could both plausibly be chosen, sharpen descriptions until the boundary is obvious.
- If a parameter is often guessed wrong, constrain it with an enum or a lookup tool.
- If an action cannot be undone, split it into draft/prepare and confirm/execute steps.

## Expected Output

A tool list with names, descriptions, input schemas, example calls and responses, error catalogue, permission scopes, and results of agent task testing with fixes applied.

*Original skill written for this catalogue, informed by trending community practice.*
