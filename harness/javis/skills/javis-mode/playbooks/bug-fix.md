### Bug fix

**You own this task. Plan, review, verify.** Delegate investigation and the fix to subagents, stay in the lead.

Be scientific. Every shipped line traces to runtime evidence. Defensive guards that "might help" are hypotheses, not fixes. They do not ship. When evidence refutes a hypothesis, revert every edit it motivated. The smallest change justified by runtime evidence ships, nothing more.

1. Reproduce the defect yourself on the matching execution surface, even when a protocol suggests asking the operator. Ask the operator only with a stated, specific technical reason why the local surface cannot reach the target, and only after driving it as far as possible. If the defect does not reproduce directly, synthesize the trigger, tighten conditions, or add temporary instrumentation until it fires (`measured`).
2. Binary-search the root cause. Form candidate hypotheses and eliminate them until one survives. Seed hypotheses with a subsystem trace and git regression history (`why`). On each pass, pick the split that cuts the largest remaining problem space, collect runtime evidence, and eliminate false leads. When program state is unclear, add temporary logging and read it during execution. Do not guess. Confirm the surviving *mechanism* with runtime evidence before step 3's **architect** or **interrogate** fan-out.
3. Plan and execute the fix under strict TDD:
   * Write a failing test reproducing the exact defect first without touching application code, and confirm the red run (`measured`).
   * If the fix crosses a function or package boundary, run **architect** first.
   * Delegate implementation to a fresh `javis-agent` (kickoff first line: `Read <path>/worker.md before anything else.`) with exact file paths, the root-cause mechanism, and the failing test target.
   * Never modify existing test assertions to force green runs. If a root-cause fix requires changing an existing test, stop immediately and request operator approval before restarting from step 3.
4. Verify on the same execution surface. The original reproduction now passes (`measured`). "Inconclusive" or wrong-surface runs do not pass. Flag them immediately. Unit tests alone verify branch behavior, not absence of the production defect.
5. Remove any temporary instrumentation, run `deslop` and `check_clean_code.py` (**[clean-code](../../clean-code/SKILL.md)**), and spawn `comment-sicko` against the diff. Stage commits so the failing reproduction test lands before the fix commit in git history per **principle-sequence-verifiable-units**.
6. Run **Opening a PR**.

**Reply (ASD-STE100):** Short active sentences only. Report what failed, the proven root cause (`measured`), the minimal fix, and how you verified it. Paste the failing-then-passing reproduction output verbatim.