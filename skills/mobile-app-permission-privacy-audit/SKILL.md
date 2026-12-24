---
name: mobile-app-permission-privacy-audit
description: Audit a mobile app you own for permission and privacy hygiene: permission justification, data collection inventory, SDK tracking, privacy labels and store declarations. Use before store submission or after adding SDKs and features.
---

# Mobile App Permission Privacy Audit

Every permission is a promise. If the app cannot explain why it needs access at the moment it asks, users and reviewers will assume the worst.

## Scope and Inputs

- App builds or codebase, platform targets (Android/iOS) and store listings.
- SDK list: analytics, ads, crash reporting, social login.
- Privacy policy and current store privacy declarations.

## Workflow

1. **Permission inventory.** List every requested permission, the feature needing it, and when it is requested; remove or defer anything not tied to a visible feature.
2. **Just-in-time requests.** Ask in context with a plain-language rationale; handle denial gracefully with a degraded path, not a dead end.
3. **Data flow inventory.** What personal data leaves the device, to whom, for what purpose; match against SDK documentation, not assumptions.
4. **Store declarations.** Align Apple privacy labels and Google Data safety with the actual inventory; mismatches are a rejection and trust risk.
5. **Policy consistency.** Privacy policy, in-app disclosures and consent flows say the same thing in language a user can parse.
6. **Regression gate.** New SDK or permission requires updating the inventory and declarations in the same release checklist.

## Quality Checks / Verification

- Every permission maps to a feature and a request moment.
- Data inventory matches SDK behaviour and store declarations.
- Denial paths work without breaking core features.
- Privacy policy and labels agree with reality.

## Common Pitfalls

- Requesting all permissions on first launch.
- Declaring 'no data collected' while an analytics SDK phones home.
- Copying another app's privacy policy.

## Expected Output

A permission/data inventory with fixes, updated store declarations and a release checklist gate.

*Defensive mobile privacy practice (Dec 2026); written originally.*
