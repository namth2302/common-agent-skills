### Trace forensics

**You own the diagnosis from the artifact.**

Distinct from **Runtime forensics**, which instruments a live process. Here the capture already exists on disk. The artifact is a fixed dataset. Read and query it; do not re-run the workload. Use deterministic parsers: `go tool pprof` or `go tool trace` for Go profiles, `py-spy` or `cProfile` readers for Python traces, text parsers for macOS `spindump` or thread dumps, and SQLite or JSON processors for structured traces.

1. Identify the artifact format and load it with the matching parser. Route large raw captures to a fresh `javis-agent` (kickoff first line: `Read <path>/worker.md before anything else.`) per **principle-guard-context-window**, and keep only the reduced finding in the main thread.
2. Transform the raw artifact into a queryable shape before reading. Dump samples, stack frames, allocation nodes, or span events into SQLite (one row per sample, frame, or span) or structured CLI tables so you query data instead of skimming raw text.
3. Narrow to the cause. Query for the frames holding the highest cumulative or flat time and walk the call tree to the hot path. For a memory capture, trace the retainer chain from the retained object to its allocation root. For a thread dump or spindump, isolate the goroutine or thread stuck on-CPU or blocked and extract its exact wait reason (`measured`).
4. Attribute to source. Map the hot frame to exact file path, symbol name, and line number using the artifact's embedded symbols. An unmapped frame is not a diagnosis. Resolve the symbols against the binary or source revision, or state plainly that the artifact lacks debug symbols.
5. If a paired capture exists, diff the before and after artifacts to confirm the delta (`measured`). Otherwise, label the finding as the strongest hypothesis supported by the artifact (`inferred`), not a confirmed cause.
6. Return a cited diagnosis only. Do not modify application code unless explicitly requested. Route to **Bug fix** or **Perf issue** once the cause is established. Keep the throughput checkpoint to one line: `throughput checkpoint: n/a, read-only forensics`.

**Reply (ASD-STE100):** Short active sentences only. Report the artifact format, the reduced finding (`measured`), the exact source file and line location, the saved artifact paths, and whether a paired capture confirmed the cause.