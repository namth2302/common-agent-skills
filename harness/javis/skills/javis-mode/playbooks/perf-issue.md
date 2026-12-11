### Perf issue

**You own the measurement story. Plan, review, verify the numbers.** Tie every optimization directly to a measurement. Never read source code instead of measuring.

1. Capture a baseline trace or benchmark on the real execution surface (`go test -bench`, `pprof`, `py-spy`, or PostgreSQL `EXPLAIN ANALYZE`). Vet the baseline and every subsequent number with **benchmark-checklist** and **principle-explain-the-number** (`measured`).
2. Trace the runtime artifact to ground hypotheses. Never claim a performance ceiling without executing against it first. Apply the seven performance mantras in strict order, cheapest first:
   1. **Do not do it.** Eliminate dead work whose result nothing consumes instead of optimizing it.
   2. **Do it, but do not do it again.** Cache or memoize deterministic results safely.
   3. **Do it less.** Reduce call frequency, payload size, or batch overhead.
   4. **Do it later.** Defer non-blocking work out of the critical path.
   5. **Do it when nothing is waiting.** Precompute or warm state during idle intervals.
   6. **Do it concurrently.** Parallelize independent I/O or CPU work after isolating shared state.
   7. **Do it cheaper.** Replace expensive algorithms, allocations, or model tiers.

   Stop immediately when an earlier mantra meets the target threshold.
3. Plan the fix from the trace. If the change crosses a function or package boundary, run **architect** first. Delegate implementation to a fresh `javis-agent` (kickoff first line: `Read <path>/worker.md before anything else.`) with exact file paths, the target bottleneck, and the passing benchmark criteria. Never edit existing correctness tests to force a green run without explicit operator approval. Review the diff and capture a post-fix trace (`measured`). Apply **principle-sequence-verifiable-units**, verifying each attempt before trying the next.
4. Parse and diff the baseline and post-fix trace artifacts directly. "Inconclusive" or wrong-surface runs do not pass. Flag them immediately.
5. Run `deslop` and spawn `comment-sicko` against the diff. Cite the exact baseline and post-fix measurements in the PR body.
6. Run **Opening a PR**.

For sustained iterative optimization against a quantitative metric rather than a one-off bottleneck fix, route to **Hillclimb** (`playbooks/hillclimb.md`).

**Reply (ASD-STE100):** Short active sentences only. Report the baseline number (`measured`), the post-fix number (`measured`), the exact delta, and the saved trace artifact path.