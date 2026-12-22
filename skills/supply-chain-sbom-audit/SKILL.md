---
name: supply-chain-sbom-audit
description: Build and audit a software bill of materials (SBOM) for your own project: dependencies, licences, known vulnerabilities and update risk. Use when a user needs supply-chain visibility for security, compliance, or a customer security questionnaire.
---

# Supply Chain SBOM Audit

You cannot patch what you cannot list. The SBOM is the list; the audit is deciding what on it can hurt you.

## Scope and Inputs

- Repository or build artefacts you own, package manifests and lockfiles.
- Compliance needs: licence policy, customer questionnaire, export rules.
- Runtime context: internet-facing, handles personal/payment data.

## Workflow

1. **Generate the inventory.** Produce an SBOM (SPDX or CycloneDX) from lockfiles/build, including transitive dependencies and versions actually shipped.
2. **Vulnerability match.** Check components against known-vulnerability data; prioritise by exploitability and exposure, not CVSS alone.
3. **Licence review.** Flag copyleft or unknown licences against the project's distribution model; record obligations (notices, source offers).
4. **Maintenance risk.** Note abandoned, single-maintainer, or typosquat-suspect packages, and dependencies pinned far behind current releases.
5. **Provenance basics.** Verify packages come from expected registries, lockfile integrity hashes are present, and build steps do not fetch unpinned code.
6. **Action plan.** Upgrade, replace, or accept-with-rationale per risky component, with owners and dates; regenerate the SBOM each release.

## Quality Checks / Verification

- SBOM covers transitive dependencies of the shipped artefact.
- Critical vulnerabilities have an owner and a fix or mitigation date.
- Licence conflicts are identified before distribution.
- SBOM generation is automated in the build, not a one-off spreadsheet.

## Common Pitfalls

- Listing only direct dependencies.
- Treating every CVE as equally urgent regardless of reachability.
- Auditing once and never regenerating after updates.

## Expected Output

An SBOM file, a risk-ranked component report, and an upgrade/replace plan.

*Defensive use only, on software you own or are authorised to audit. Informed by trending supply-chain security practice (Dec 2026); written originally.*
