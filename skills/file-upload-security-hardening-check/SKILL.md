---
name: file-upload-security-hardening-check
description: Audit your own file-upload feature: type validation by content, size limits, storage isolation, malware scanning and safe serving. Use before launching uploads or after an incident.
---

# File Upload Security Hardening Check

## When to use

Users can upload files and the feature has never had a security review.

## Inputs to gather first

Upload endpoints, allowed types, storage location and how files are served back.

If a key input is missing, ask for it or state the assumption explicitly before proceeding; do not silently invent facts, numbers or permissions.

## Workflow

1. Validate by file content (magic bytes), not extension or client MIME type; allowlist types.
2. Store outside the web root or in object storage with random names; serve via signed URLs or a download handler with safe content-type.
3. Enforce size/count limits, strip metadata where relevant, scan with antivirus for public sharing.
4. Check image processing for decompression bombs and SVG script injection; sanitise SVG or serve as attachment.
5. Test with harmless polyglot/double-extension files in staging and confirm rejection.

## Verification checklist

- [ ] Executable content cannot be uploaded and run.
- [ ] Uploaded files are never served from the app origin with sniffable types.
- [ ] Limits and scanning verified with test files.

## Pitfalls and guardrails

- Test only systems you own or have written permission to test.
- Never upload real malware samples to production.

- Keep a short record of sources, decisions and open questions so the work can be reviewed or repeated.
- Stop and ask when the next step is irreversible, spends money, publishes publicly, or touches other people's data or systems without clear authorisation.

## Output

Deliver the finished artefact plus a brief summary: what was produced, what was verified, and what remains open or assumed.

## Source note

Defensive application-security practice (OWASP file-upload guidance). Written originally for the Torve AI catalog; no third-party skill text copied.
