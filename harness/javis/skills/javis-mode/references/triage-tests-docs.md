# Tests and Documentation Triage

Use this reference when the diff modifies `*_test.go`, `test_*.py`, `SKILL.md`, `AGENTS.md`, or Markdown documentation.

## Default to Fix (High-Risk Signals)
Fix immediately when a review comment identifies:
* A test modified solely to make broken application code pass.
* Shared mutable state or uncleaned temporary files across parallel test cases.
* Broken file paths or missing referenced playbooks in `SKILL.md` or `AGENTS.md`.

## Verified Skip Patterns

### Contract test drift verification
* **Confidence:** `strong`
* **Skip when:** Never skip the check itself. Run the cited contract test on the current commit immediately. If the test passes, dismiss the comment with the command output. If the test fails, fix the drift.
* **Do not skip when:** The contract test fails or does not exist.
* **Example signal:** "Test assertion no longer matches documentation wording."

### Intentional terse ASD-STE100 prose
* **Confidence:** `strong`
* **Skip when:** The reviewer suggests expanding short declarative sentences in documentation or reports into conversational prose.
* **Do not skip when:** A technical instruction omits a mandatory command, path, or precondition.
* **Example signal:** "Consider adding more context or introductory explanation to this section."