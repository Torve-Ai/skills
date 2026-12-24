---
name: passwordless-passkey-rollout-plan
description: Plan a passkey (WebAuthn) rollout for your own product: enrolment UX, fallback and recovery design, cross-device behaviour and migration from passwords. Use when adding passwordless login or reducing password-reset and phishing risk.
---

# Passwordless Passkey Rollout Plan

Passkeys remove the password; they do not remove account recovery. Design recovery first, or support tickets will design it for you.

## Scope and Inputs

- Current auth stack, platforms (web, iOS, Android) and user base devices.
- Existing MFA and recovery flows; regulatory requirements.
- Risk tolerance for lockout versus account takeover.

## Workflow

1. **Threat and UX goals.** Name what passkeys must fix (phishing, reuse, reset load) and success metrics: enrolment rate, login success, recovery volume.
2. **Enrolment design.** Offer passkey creation after a successful password login, explain in one sentence, allow naming devices, never force on day one.
3. **Login flows.** Discoverable credentials (autofill UI), cross-device QR/Bluetooth flow, and clear handling when no passkey exists on this device.
4. **Fallback and recovery.** Keep a deliberate fallback: existing MFA, recovery codes, or verified support process with anti-social-engineering checks.
5. **Account lifecycle.** Multiple passkeys per account, revocation on device loss, admin visibility, and what happens on account deletion.
6. **Rollout and measurement.** Phased rollout by cohort, monitor login success and lockouts, support scripts ready before launch.

## Quality Checks / Verification

- Recovery path is designed and tested before enrolment opens.
- Users can hold multiple passkeys and revoke lost devices.
- Login success and lockout rates are measured per cohort.
- Support has scripts for lost-device cases.

## Common Pitfalls

- Removing passwords before recovery works.
- One passkey per account, so a lost phone is a lost account.
- Enrolment prompt with no explanation, trained users to dismiss it.

## Expected Output

A passkey rollout plan covering enrolment, login, recovery, lifecycle and phased measurement.

*Defensive identity-security practice (Dec 2026); written originally.*
