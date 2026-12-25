---
name: data-retention-privacy-audit
description: Audit what personal data your product keeps, why, and for how long, then set retention and deletion that actually runs. Use before a privacy review, launch in a new market or after a data incident.
---

# Data Retention Privacy Audit

## When to use

Before a privacy review, launch in a new market or after a data incident.

## Inputs to gather first

- Data inventory: stores, logs, backups, analytics and support tools
- Legal or contractual retention obligations per data type
- Deletion mechanisms that exist today, if any

## Workflow

### 1. Inventory beyond the database

Include logs, backups, exports, analytics events, crash reports and support attachments. Forgotten copies are where retention policies go to die.

### 2. Justify each category

For every data type write the purpose, owner and retention period. 'Might be useful someday' is not a purpose.

### 3. Automate deletion

Schedule deletion jobs with dry-run reports first, then enforce. Manual deletion promises fail at scale and under staff turnover.

### 4. Handle backups honestly

Define how deleted data ages out of backups and document the maximum window, instead of claiming instant erasure everywhere.

### 5. Verify with a test account

Create a test user, run the deletion path, and search every store for remnants. Repeat after major schema changes.

## Verification checklist

- [ ] Every personal-data store has an owner, purpose and retention period
- [ ] Deletion runs automatically and reports what it removed
- [ ] Backup ageing window documented
- [ ] Test-account deletion verified across stores

## Pitfalls

- A privacy policy promising deletion the systems cannot perform
- Keeping raw logs forever because storage is cheap
- Forgetting analytics and support tools in the inventory

## Source note

Written originally for the Torve AI catalog, inspired by current trending practice: Privacy engineering practice. No third-party text is copied; verify licences before reusing any external material.
