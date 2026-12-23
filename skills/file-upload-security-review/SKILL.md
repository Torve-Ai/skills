---
name: file-upload-security-review
description: Review a file-upload feature you own for abuse cases: type validation, storage isolation, malware scanning, size limits and access control. Use when adding uploads (avatars, documents, media) or auditing an existing endpoint. Defensive only, for systems you are authorised to test.
---

# File Upload Security Review

An upload endpoint is remote code and storage you lend to strangers. Design it like both will be abused.

## Scope and Inputs

- Upload feature description: file types, sizes, who can upload, where files are stored and served.
- Current validation code path and storage configuration.
- Compliance needs: retention, scanning, privacy of uploaded files.

## Workflow

1. **Allowlist validation.** Validate by content type sniffing plus extension allowlist, never by user-supplied MIME alone; reject double extensions and polyglot tricks.
2. **Storage isolation.** Store outside the web root or in object storage with no execute permission; random file names; serve via a controlled route or signed URLs.
3. **Content safety.** Antivirus/malware scan before availability, strip EXIF/metadata from images, re-encode images where feasible, sandbox document parsing.
4. **Limits and quotas.** Per-file and per-user size/count/rate limits, timeouts on processing, and cleanup of orphaned uploads.
5. **Access control.** Uploaded files private by default; authorisation checked on every download; predictable URLs never grant access.
6. **Abuse monitoring.** Log upload metadata, alert on rejection spikes and scanning hits, and have a takedown path for abusive content.

## Quality Checks / Verification

- Executable and script types cannot be stored or served as active content.
- Files are unreachable without authorisation where they should be private.
- Scanning and metadata stripping happen before files go live.
- Limits stop storage-exhaustion abuse.

## Common Pitfalls

- Trusting the extension or Content-Type header the client sent.
- Serving uploads from the main domain with script execution possible.
- Public buckets for private documents because it was simpler.

## Expected Output

A findings list mapped to the upload flow, fixes in priority order, and abuse-monitoring rules.

*Defensive application-security practice for systems you own or are authorised to test (Dec 2026); written originally.*
