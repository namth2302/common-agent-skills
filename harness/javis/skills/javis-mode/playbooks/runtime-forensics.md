### Runtime forensics

**You own the diagnosis. Instrument the live process, do not theorize from source.** The deliverable is a cited diagnosis, never a code fix.

1. Capture the live signal on the matching execution surface: a `pprof` CPU or goroutine profile for a spinning or deadlocked Go process, a heap profile or `tracemalloc` snapshot for a memory leak, a `py-spy` flamegraph for a stalled Python loop, or a `pg_stat_activity` lock snapshot for blocked database queries (`measured`). Collect a real runtime artifact, never a guess.
2. Reduce the artifact to the smoking gun: the exact function on the hot path, the retainer chain holding leaked memory, the blocked goroutine stack, or the unclosed file descriptor in `/tmp`. Route large raw profiles and logs to a fresh `javis-agent` (kickoff first line: `Read <path>/worker.md before anything else.`) per **principle-guard-context-window**, and keep only the reduced finding in the main thread.
3. Prove the mechanism before believing it. Attach live inspection, trigger a controlled probe against the running process, or toggle temporary runtime diagnostics without restarting to confirm the causal mechanism cheaply (`measured`).
4. Map the confirmed finding back to exact source coordinates: file path, symbol name, and the line that allocates, locks, or schedules.
5. Keep the throughput checkpoint to one line: `throughput checkpoint: n/a, read-only forensics`.

**Reply (ASD-STE100):** Short active sentences only. Report the captured signal (`measured`), the reduced smoking gun, how you proved the mechanism, the exact source file and line location, and the saved artifact paths. Do not modify application code unless explicitly requested. Hand back to **Bug fix** or **Perf issue** once the root cause is proven.