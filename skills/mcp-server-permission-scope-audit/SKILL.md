---
name: mcp-server-permission-scope-audit
description: Defensively audit an MCP (Model Context Protocol) server's tool permissions: inventory tools, map each to data access and side effects, check least-privilege scoping, approval gates and prompt-injection exposure. Use before connecting an MCP server to an agent or when reviewing one you operate.
---

# MCP Server Permission Scope Audit

An MCP server hands an agent real capabilities. Audit what each tool can
actually do, not what its description promises. Defensive review of servers
you operate or are considering connecting, with the operator's permission.

## Workflow
1. **Tool inventory.** List every tool with its parameters. For each, record:
   reads (what data, whose), writes (what changes), external calls (where data
   goes), and destructive potential (delete, send, pay, deploy).
2. **Scope check.** Compare granted credentials against need: a read-only
   reporting server holding admin tokens fails. Flag broad OAuth scopes,
   long-lived tokens, and shared credentials across environments.
3. **Approval gates.** Writes with external or irreversible effects (sending
   messages, payments, deletions, production changes) should require explicit
   human approval per call or per batch, with the exact payload shown.
4. **Injection surface.** Tool results are untrusted input to the model: check
   whether returned content (tickets, web pages, emails) can smuggle
   instructions, and whether the server marks external content as data.
   Confirm the agent cannot be talked into chaining a read tool into a write.
5. **Parameter safety.** Path traversal, SSRF via URL parameters, command
   injection via string parameters, and missing allowlists on file/network
   access.
6. **Logging and revocation.** Calls logged with parameters and actor, secrets
   never logged, credentials revocable, and a kill switch that actually
   disconnects the server.

## Verification
- Every tool classified read/write/destructive with evidence from its code or
  tested behaviour in a sandbox.
- Approval gate demonstrated on a destructive tool in a test environment.
- Credential scopes listed and matched to the minimum each tool needs.

## Pitfalls
- Trusting tool descriptions; a "search" tool that also writes is a write tool.
- Auditing the server but not the agent configuration that auto-approves it.
- Forgetting transitive access: one server's read plus another's send equals
  exfiltration.
