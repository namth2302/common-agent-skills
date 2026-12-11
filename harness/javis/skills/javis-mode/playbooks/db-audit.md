---
name: db-audit
description: Audit database schema design against real business logic and Golden Design Rules, surface structural flaws and dead elements, and propose a zero-data-loss Keep/Drop plan for operator approval.
---

# Database Design & Domain Audit

## Core Principles Applied
- `principle-subtract-before-you-add` — Identify and eliminate speculative columns, redundant tables, unused indexes, and dead states before adding new schema structures.
- `principle-prove-it-works` — Verify actual usage through live database statistics and codebase execution paths (`measured`), never by reading migration files alone.
- `principle-encode-lessons-in-structure` — Enforce domain invariants at the database layer (`NOT NULL`, `CHECK`, `UNIQUE`, foreign keys) instead of relying solely on application checks.
- `principle-sequence-verifiable-units` — Execute approved schema removals using the safe Expand-Contract sequence with verified backups and green integration tests after every step.

## Golden Rules of Database Design (Audit Rubric)
Evaluate every table, column, constraint, and index against these 8 invariants:

1. **Minimalist Domain Fidelity (Zero Speculative Schema):** Model only strictly required business facts. Flag "just-in-case" columns, unused polymorphism, or generic EAV key-value tables with no active domain consumer.
2. **Single Source of Truth (Zero Duplicated State):** Every business fact lives in one authoritative column or table. Flag duplicated status flags across parent/child tables that drift out of sync.
3. **Structural Integrity at the Boundary:** Enforce mandatory domain invariants in PostgreSQL (`NOT NULL`, `FOREIGN KEY`, `UNIQUE`, `CHECK` for valid enum states and non-negative amounts) rather than trusting application code alone.
4. **Explicit Lifecycle & State Machine:** Status columns must have bounded states (`CHECK` or enum) and clear transition rules. Flag boolean soup (`is_active`, `is_deleted`, `is_archived`, `is_cancelled` coexisting on one row with contradictory combinations).
5. **Clear Ownership & Auditability:** Every mutable business entity records creation and update timestamps (`created_at`, `updated_at` in `TIMESTAMPTZ`), plus actor/trace origin where financial or operational accountability applies.
6. **Right-Sized Types & Deliberate JSONB:** Use native types (`BIGINT`, `UUID`, `NUMERIC` for money, `TIMESTAMPTZ` for time). Restrict `JSONB` strictly to genuinely dynamic external payloads (such as variable webhook or Lark Base fields)—never use `JSONB` to hide core relational keys queried in `WHERE` or `JOIN` clauses.
7. **Intentional Indexing (Every Index Must Earn Its Write Cost):** Every index must map to an observed query pattern (`idx_scan > 0` or a unique/FK invariant). Flag duplicate prefix indexes (`(a)` alongside `(a, b)`) and zero-scan indexes slowing down `INSERT`/`UPDATE`.
8. **Safe Deletion Semantics:** Separate hard-deletable transient logs/caches from core business records requiring soft-delete or immutable audit trails.

## Hard Safety Fences (BLOCKED Actions)
- **BLOCKED:** Executing any `DROP`, `ALTER`, `TRUNCATE`, or `DELETE` during the audit phase. The audit phase is strictly read-only.
- **BLOCKED:** Proposing to drop a column or table without checking raw SQL strings, ORM/struct tags, background workers, webhooks, views, triggers, and live row counts (`measured`).
- **BLOCKED:** Dropping columns that still hold non-null historical data without a documented archival or backfill migration path.

## Execution Workflow

### 1. Read-Only Schema & Runtime Telemetry Extraction
1. Inspect the authoritative schema (migrations, Go/Python models, or `pg_dump --schema-only`) and live database metadata (`measured` when DB connection is available; tag static-only findings as `inferred`):
   - Table row counts, dead tuples, and disk size (`pg_total_relation_size`).
   - Column nullability, defaults, check constraints, and `pg_stats` (`null_frac`, `n_distinct`) to spot columns that are 100% `NULL` or single-value constants in production.
   - Index usage (`pg_stat_user_indexes.idx_scan`) and overlapping index definitions.
2. Cross-reference every table and column against the repository codebase (`rg`) to map:
   - **Writers:** Which service, worker, or webhook inserts/updates this field.
   - **Readers:** Which query, API endpoint, or report reads this field.
   - **Orphans:** Columns written to by code but never read anywhere, or read by dead code paths.

### 2. Business Logic & Golden Rule Violation Analysis
Compare the extracted schema against the 8 Golden Rules and actual domain workflows:
- Identify **Dead / Redundant Elements** (tables/columns with zero active readers, 100% NULL values, or superseded by newer tables).
- Identify **Design Flaws & Business Risks** (missing `UNIQUE` constraints allowing duplicate sync records, `FLOAT` used for currency, contradictory boolean status flags, missing FK indexes causing table locks, or unindexed `JSONB` fields used in filters).

### 3. Decision Matrix & Confirmation Gate (STOP FOR APPROVAL)
Present a structured decision table to the operator before touching any code or database state:

| Target (`table.column` / `index`) | Evidence (`measured` / `inferred`) | Golden Rule / Business Risk | Recommendation (`DROP` / `KEEP` / `REFACTOR`) | Data & Business Impact |
| :--- | :--- | :--- | :--- | :--- |

Wait for explicit operator confirmation on which items to **DROP**, **KEEP**, or **REFACTOR**.

### 4. Zero-Data-Loss Execution (After Operator Confirmation)
For every approved **DROP** or **REFACTOR** item, execute in verifiable brackets (`principle-sequence-verifiable-units`):
1. **Backup:** Export affected schema and non-null data rows to `/tmp/db-audit-backup-<timestamp>.sql` and verify non-empty file size (`measured`).
2. **Stop Writes / Decouple Code First (Expand-Contract):** Remove application struct fields and write paths first; run full unit and integration tests (`measured`).
3. **Archive & Drop:** If historical data exists, archive to a cold table or backup dump before issuing the schema migration (`ALTER TABLE ... DROP COLUMN` or `DROP INDEX CONCURRENTLY`).
4. **Verify:** Run the full test suite and inspect the resulting schema (`measured`). Run `deslop` and spawn `comment-sicko` before committing.

## Reply (ASD-STE100)
Short active sentences only. Present:
- Summary of audited tables, business flows, and data source (`measured` live DB vs `inferred` static code).
- The Keep/Drop/Refactor decision matrix with concrete evidence and business impact per item.
- Exact confirmation prompt listing the proposed items awaiting operator sign-off.