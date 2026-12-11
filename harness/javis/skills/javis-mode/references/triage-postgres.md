# PostgreSQL and Migration Triage

Use this reference when the diff modifies `.sql` files, database schemas, queue queries, or dynamic ingestion pipelines.

## Default to Fix (High-Risk Signals)
Fix immediately when a review comment identifies:
* `CREATE INDEX` without `CONCURRENTLY` on large production tables.
* Queue claim queries missing `FOR UPDATE SKIP LOCKED`, which causes worker contention or duplicate claims.
* `ALTER TABLE` statements adding `NOT NULL` columns without a safe default or backfill path.
* Dynamic schema ingestion (such as Lark Base `sub_po` records) that fails fatally on unknown field types instead of isolating malformed payloads.

## Verified Skip Patterns

### Minimalist schema without speculative columns
* **Confidence:** `strong`
* **Skip when:** The reviewer suggests adding `updated_by`, `deleted_at`, or extra metadata columns that no current query or business requirement uses.
* **Do not skip when:** An active query, audit requirement, or idempotency check requires the column.
* **Example signal:** "Consider adding soft-delete or audit columns for future flexibility."

### Database constraint enforces application invariant
* **Confidence:** `recurring`
* **Skip when:** The reviewer flags a missing pre-insert duplicate check, and the table enforces a `UNIQUE` index (such as `sha256` hash or external record ID) with `ON CONFLICT` handling.
* **Do not skip when:** The `ON CONFLICT` clause silently ignores updates that must overwrite stale state.
* **Example signal:** "Check if record exists before inserting."