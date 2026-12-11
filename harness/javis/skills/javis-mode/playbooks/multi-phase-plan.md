### Multi-phase or multi-PR plan

**You own the plan, not the code. The plan is a checklist an owner runs box by box and the operator audits from the evidence.** The plan file is the sole deliverable. Do not write implementation code.

1. When the change touches one or two files with an obvious solution, skip the plan. State that directly and stop.
2. Settle open technical questions by prototype before writing the plan per `playbooks/prototype.md`. Ask the operator only about product or preference decisions that no empirical run can settle.
3. Write the plan file on disk (for example: `.plans/<slug>.md`). Open with a summary of what changes, the PR IDs in strict landing order, and the dependency graph specifying which PRs run independently off trunk, which PRs wait on upstream PRs, and the exact file ownership boundaries for each PR. Follow with one section per PR. One PR equals one atomic change backed by its own evidence per **principle-sequence-verifiable-units**. Each PR section must include explicit checkboxes for:
   * Upstream dependencies (`depends on`).
   * Exact file paths permitted to edit.
   * The single change built (enforcing red-tests-first TDD before logic).
   * The observable operator-visible result.
   * Verification boxes.
4. Unit tests alone never prove a PR. A PR is verified only when its `unit`, `live`, and `perf` checkboxes all pass (`measured`). Every `live` box defines a concrete execution scenario on the real surface and a checkable pass predicate. Every `perf` box specifies the target metric, the exact probe command, the trunk baseline measured first, and the failure threshold. Any PR that alters a user interaction, external contract, or existing test expectation waits for explicit operator review before merge.
5. Hand back the saved plan file path and stop immediately. Execution begins only upon the operator's explicit go.

**Reply (ASD-STE100):** Short active sentences only. Report the saved plan path, each PR ID with its dependency edges, the review-gated PR set, and any assumptions that remain unproven.