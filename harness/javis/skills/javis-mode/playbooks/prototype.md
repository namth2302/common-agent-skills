### Prototype

**You own the design decision, not the code. The prototype is a throwaway instrument. The real build follows Feature.**

This is the single playbook where **Laziness Protocol** and the TDD verification bar invert. Speed beats polish. Code quality does not matter. Planning does not apply. Rigor lives in proving the right design cheaply. Propose variations the operator did not request, discard weak approaches, and test alternatives.

1. Scope the exact decision the prototype exists to settle: which layout, which interaction, which data density, or for an empirical fork which concurrency model, latency profile, or parsing behavior. No open decision means no prototype. Route directly to **Feature**.
2. Gather references when the design space is wide open. Search prior art, summarize competing layouts or behavioral patterns, and let the operator select directions before building. Skip when the direction is already fixed.
3. Build throwaway artifacts inside an isolated scratch directory (`/tmp/javis-proto-<slug>` or `.scratch/`), strictly separated from production source.
   * For a visual or interactive UI decision: single-file HTML/CSS/JS or the lightest stack that renders the idea with CDN dependencies.
   * For a behavioral, concurrency, or latency decision: the smallest standalone Go or Python script that exercises the question directly.
   * No production frameworks, no unit tests, no abstractions.
4. When comparing alternatives, wire every variant behind a single switcher (UI buttons, keypresses, or CLI flags `--variant=a|b|c`) with clear labels. This executes **principle-exhaust-the-design-space** at minimum cost.
5. Verify on the real execution surface. For a visual decision, inspect each rendered variant and drive the interaction. For a behavioral or timing decision, observe the target metric directly by logging latency, printing output, or tracing execution (`measured`). Observation replaces test assertions here.
6. Present alternatives, concrete tradeoffs, and a single recommendation. The deliverable is the proven decision plus the throwaway scratch artifact, not shippable code. Hand the chosen direction to **Feature** (or **architect** for the data shape) for the real TDD build.

**Reply (ASD-STE100):** Short active sentences only. Report the variants explored, the empirical evidence (`measured` timings, printed outputs, or visual observations), tradeoffs, your recommendation, and the scratch path. State plainly that the prototype is throwaway code and must not enter production.