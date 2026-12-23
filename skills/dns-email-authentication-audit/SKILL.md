---
name: dns-email-authentication-audit
description: Audit SPF, DKIM, DMARC and related DNS records for a domain you own: alignment, policy strength, subdomain coverage and reporting. Use when mail lands in spam, a domain is being spoofed, or before tightening DMARC to quarantine/reject. Defensive only, for domains you control.
---

# DNS Email Authentication Audit

Email authentication is three records agreeing with each other. Audit the agreement, not just each record alone.

## Scope and Inputs

- Domain(s) and subdomains that send mail; every sending service (ESP, CRM, support desk).
- Current SPF/DKIM/DMARC records and any DMARC aggregate reports.
- Who can change DNS and the change window.

## Workflow

1. **Sender inventory.** List every legitimate sender and its SPF include / DKIM selector; unknown senders in reports are investigated, not ignored.
2. **SPF check.** One SPF record, under the 10-lookup limit, no overly broad mechanisms (+all, large netblocks), ends with -all or ~all deliberately.
3. **DKIM check.** Selectors present and aligned for each sender, key length adequate, rotation plan noted, signing actually applied on test mail.
4. **DMARC check.** Policy, alignment mode, subdomain policy, rua/ruf reporting addresses monitored; p=none treated as a starting point, not a finish.
5. **Alignment test.** Send test mail from each service to a checker mailbox; confirm SPF and DKIM alignment pass for the visible From domain.
6. **Tightening plan.** Move p=none to quarantine to reject in steps, watching aggregate reports at each step for legitimate senders breaking.

## Quality Checks / Verification

- All legitimate senders pass aligned SPF or DKIM.
- No sender is missing from SPF/DKIM after the audit.
- DMARC reports go to a mailbox someone reads.
- Policy tightening is staged with report checks between steps.

## Common Pitfalls

- Jumping straight to p=reject and breaking payroll or CRM mail.
- Multiple SPF records, which invalidates SPF entirely.
- Forgetting subdomains and third-party senders in the inventory.

## Expected Output

An audit table per sender/record, test results, and a staged DMARC tightening plan.

*Defensive email-security practice for domains you own or administer (Dec 2026); written originally.*
