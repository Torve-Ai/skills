---
name: supabase-rls-policy-audit
description: Audit Supabase Row Level Security policies and exposed tables so anonymous and authenticated users can only reach their own data. Use before launching a Supabase app, after adding tables, or when data appears visible to the wrong users.
---

# Supabase RLS Policy Audit

In Supabase the anon key is public by design; Row Level Security is the wall.
This audit proves, table by table, that the wall has no gaps.

## Scope and Inputs

- Project ref and schema access (SQL editor or migration files).
- Table list with, for each, who should read/write: public, owner, role, nobody.
- How the app authenticates and where the service-role key is used.
- Confirm this is the user's own project before running any query.

## Workflow

1. **RLS enabled everywhere.** List tables in exposed schemas and confirm
   row level security is enabled on each; an unprotected table is fully open
   to the anon key.
2. **Policy inventory.** For every table, list policies per operation
   (select/insert/update/delete) and per role (anon/authenticated). Flag
   missing operations and overly broad `using (true)` rules.
3. **Ownership checks.** Owner policies must compare against `auth.uid()`
   on a column users cannot spoof; verify insert policies set or check the
   owner column with `with check`, not just `using`.
4. **Test as each role.** With test users A and B plus anonymous access,
   attempt cross-user reads and writes on every sensitive table and record
   the actual results, not the intended ones.
5. **Storage and functions.** Audit storage bucket policies the same way;
   review `security definer` functions for search-path and privilege issues.
6. **Service-role hygiene.** Confirm the service-role key exists only on the
   server, never in client bundles, mobile apps, or public repos.
7. **Fix and re-test.** Write corrective migrations, apply them, and repeat
   the role tests until cross-user access fails everywhere it should.

## Quality Checks / Verification

- Every exposed table: RLS on, policies listed, role tests recorded.
- User B cannot read or modify user A's rows in any tested table.
- Anonymous role can reach only intentionally public data.
- No service-role key found in client-side code or bundles.

## Common Pitfalls

- Enabling RLS but adding a permissive policy that reopens everything.
- Policies on select but not update/delete, allowing silent tampering.
- Trusting a client-supplied user_id column instead of `auth.uid()`.
- Forgetting storage buckets and realtime channels in the audit.

## Expected Output

A table-by-table matrix of policies and role-test results, gaps found with
corrective SQL migrations, and a re-test record proving the fixes.

*Original skill written for this catalogue, informed by defensive database-security practice.*
