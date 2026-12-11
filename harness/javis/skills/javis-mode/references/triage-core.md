# Review Triage Core

Load this file first during automated review triage. Load domain-specific triage files based on the changed file paths in the pull request.

## Routing Matrix
* `*.go` -> Load `triage-go-worker.md`
* `*.sql` or database query files -> Load `triage-postgres.md`
* `*.py` -> Load `triage-python-ai.md`
* `*_test.go`, `test_*.py`, or `*.md` -> Load `triage-tests-docs.md`

## Decision Rubric
Classify every review comment into one action:
* **`fix`:** The comment proves a defect in logic, security, data integrity, authentication, migration, idempotency, or concurrency. Fix the defect in the branch, reply with the commit SHA, and resolve the thread.
* **`dismiss`:** The comment matches a verified skip rule in the loaded domain file, and the current code proves no change is required. Reply with one short sentence and resolve the thread.
* **`ask`:** The comment is ambiguous, high-severity, or touches security, privacy, authentication, or data loss. Escalate to the operator.

## Non-Negotiable Escalations
Never dismiss findings in these areas without explicit operator approval:
* Authentication headers (`X-Client-Id`, `X-Client-Secret`), webhook signature checks, and RBAC boundaries.
* Destructive SQL migrations, index drops, and data retention rules.
* Worker lease expiration, duplicate file ingestion, and race conditions.