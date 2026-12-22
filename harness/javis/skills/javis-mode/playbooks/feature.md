### Feature

**You own the design and the red tests. Plan, review, verify.** Delegate implementation. Stay in the lead.

1. Trace the affected subsystem.
2. `architect` for the shape. Apply **[deslop](../../deslop/SKILL.md)** Phase 1 rules (deep modules, hidden fields, acyclic imports, deterministic test clocks) and **[clean-code](../../clean-code/SKILL.md)** Phase 1 rules (small functions, <= 3 args, no flag args, shallow nesting).
3. Write the throughput checkpoint as four todo items. A dimension that genuinely does not apply (single file, no fan-out) keeps its item with `n/a: <reason>` rather than being dropped:
   - **Blocking first steps.** Failing tests and schema gates run before fan-out.
   - **Independent workstreams.** Disjoint files, services, or layers parallelize. Shared writes serialize.
   - **Shared mutable state.** Default to splitting the target (the **principle-separate-before-serializing-shared-state** skill). Serialize only for real invariants.
   - **Smallest safe decomposition.** If one worker is best, name why.
4. Write failing tests first without touching application code and confirm the red run. Delegate code-writing to a fresh `javis-agent` (kickoff first line: `Read <path>/worker.md before anything else.`) with a specific scope (file paths, named data shape and its organizing structure per **principle-model-the-domain**, a state machine over scattered booleans, a table or registry over branching, a typed model over repeated shape assumptions, chosen before the delegate writes logic, and exact passing test criteria). Never edit existing test assertions to force green runs without explicit operator approval. When the implementation admits multiple valid shapes (error handling, abstraction layer, test structure), delegate via the **arena** skill instead so the runners surface the alternatives and the cross-judge guards the pick. Mandatory: no skip-with-reason escape, and Laziness Protocol does not override it (the gain is review separation, not lines saved). A subagent forbidden to spawn satisfies this by owning the diff directly with the same review separation. No "standing by" reply that waits on a nested agent. Surgical edits, re-ground against the source for upstream-derived files. Port shared-primitive improvements to all consumers and verify each. Commit liberally.
5. Verify on the matching surface. Run `deslop-please --json` per **[deslop](../../deslop/SKILL.md)** Phase 2 and `python3 harness/javis/scripts/check_clean_code.py <paths>` per **[clean-code](../../clean-code/SKILL.md)** Phase 2 before final commit. "Inconclusive" or wrong-surface is not a pass. Flag it.
6. Rebase into small, ordered commits. Stack follow-ups.
   Use the **principle-sequence-verifiable-units** skill, building, verifying, and committing each small unit before the next.
7. If the design is contested, `interrogate` before shipping.
8. Run **Opening a PR**.

Code-coupled work (one feature, one migration) goes to a single owner with the checkpoint inline. That owner fans out internally after the blocking phase. Parent-level fan-out is for slices that produce independent artifacts (audits, cross-subsystem investigations, competing experiments). Rewrite the checkpoint at phase boundaries. Spawn a fresh owner rather than chaining interrupts.

**Reply (ASD-STE100):** Short active sentences only. Report what you built, what you chose and why, the throughput checkpoint, and open decisions. Use tables for design alternatives.