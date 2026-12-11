### Visual parity

**You own pixel-exact equivalence. The baseline is the spec. You do not touch it.** Equivalence is verified by image diff, not by eye.

1. Establish the baseline first, before any migration or UI edit: build or run a visual regression harness (such as Playwright screenshot comparison) that captures the current component across every state, plus the target mockup when matching two implementations. No baseline, no parity claim. This is a blocking prerequisite, not a follow-up.
2. Anti-shortcut clauses, stated and held: no harness modifications, no baseline tampering, no tolerance threshold relaxation, and no component restructuring to force a diff pass. If the baseline looks wrong, stop and ask the operator; do not edit it.
3. Migrate one component at a time. Parallelize across isolated git worktrees, assigning one fresh `javis-agent` owner per component (kickoff first line: `Read <path>/worker.md before anything else.`) per **principle-separate-before-serializing-shared-state**. Shared primitives migrate first as a blocking phase.
4. Verify each component against its baseline via automated image diff on the real rendered surface. A nonzero pixel diff is a fail (`measured`). Investigate the exact pixel delta and iterate per component until the diff equals zero.
5. Run `deslop`, spawn `comment-sicko`, and execute **Opening a PR** per component or per safe batch.

**Reply (ASD-STE100):** Short active sentences only. Report the migrated components, the exact pixel diff result for each (`measured`), the baseline harness path, and any remaining components.