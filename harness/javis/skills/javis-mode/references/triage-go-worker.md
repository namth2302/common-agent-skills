# Go and Worker Triage

Use this reference when the diff modifies `.go` files, background workers, HTTP handlers, or external API integrations.

## Default to Fix (High-Risk Signals)
Fix immediately when a review comment identifies:
* Missing `defer resp.Body.Close()` or unclosed S3/file streams that leak memory or `/tmp` disk space.
* Missing `context.Context` propagation on database queries, HTTP calls, or S3 uploads.
* Worker lease renewal gaps where long uploads exceed the lease duration and trigger duplicate processing.
* Unbounded `io.ReadAll` calls on external webhooks or file downloads.
* Missing authentication middleware on `/admin` or webhook subscription routes.

## Verified Skip Patterns

### Deliberately narrow error checks
* **Confidence:** `recurring`
* **Skip when:** Code checks a specific sentinel error (such as `sql.ErrNoRows`, `os.ErrNotExist`, or S3 `NoSuchKey`) to separate expected empty states from real transport or permission failures.
* **Do not skip when:** Catching the narrow error silently drops failed uploads or leaves database rows stuck in a processing state.
* **Example signal:** "Only handles `ErrNoRows` and ignores other errors."

### Intentional error wrapping at system boundaries
* **Confidence:** `candidate`
* **Skip when:** The reviewer asks to log an error inside a helper function, and the function already returns `fmt.Errorf("...: %w", err)` to a top-level handler that logs it once.
* **Do not skip when:** The top-level caller discards the returned error.
* **Example signal:** "Error is returned without logging."

### Interface defined at consumer package for test mocking
* **Confidence:** `recurring`
* **Skip when:** A small interface with one production implementation exists solely in the consumer package to isolate unit tests (`*_test.go`) from S3 or external HTTP clients.
* **Do not skip when:** The interface is unused in both production and test files.
* **Example signal:** "Interface has only one implementation."