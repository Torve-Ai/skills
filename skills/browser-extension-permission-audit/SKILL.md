---
name: browser-extension-permission-audit
description: Defensively audit browser extensions for permission risk: inventory installed extensions, map requested permissions and host access to actual need, check publisher and update behaviour, and recommend keep, restrict or remove. Use for personal or team browser hygiene reviews.
---

# Browser Extension Permission Audit

Extensions run with deep access to every page you visit. Most users install
them once and never re-check what they can see.

## Workflow
1. **Inventory.** List installed extensions per browser/profile: name,
   publisher, version, install source (official store vs sideloaded), last
   updated, and whether still used.
2. **Permission mapping.** For each, record requested permissions and host
   access. Red flags: "read and change all your data on all websites" for a
   narrow tool, clipboard/history/downloads access without clear need,
   native-messaging hosts, and permissions added in recent updates.
3. **Publisher check.** Store listing history, ownership changes (sold
   extensions are a known takeover route), review patterns, and whether the
   publisher's other products look legitimate.
4. **Behaviour sanity.** Where feasible, check network activity in a test
   profile: unexpected beacons to unknown domains, especially from extensions
   that should work offline.
5. **Decide per extension.** Keep (needed, scoped), restrict (site-access set
   to "on click" or specific sites, disable in sensitive profiles), or remove
   (unused, over-privileged, dubious publisher). Separate work/finance
   profiles get the strictest set.
6. **Re-audit cadence.** Quarterly, and whenever an extension requests new
   permissions on update.

## Verification
- Every installed extension has a decision and a reason.
- Restricted extensions still work on the sites they are needed for.
- Removed extensions' data cleared where the browser offers it.

## Pitfalls
- "It has millions of users" is not a safety proof after an ownership sale.
- Disabling is not removing; disabled code can be re-enabled by sync.
- Auditing one browser while the same account syncs extensions to others.
