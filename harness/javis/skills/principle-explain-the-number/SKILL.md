---
name: principle-explain-the-number
description: "Apply before you measure, and before you trust, report, or act on a number you measured: a speedup, a regression, a throughput, a latency, or an eval result. Find what limits it, and rule out that it measured something other than the work you think."
disable-model-invocation: true
---

# Explain the Number

- **Write the decision threshold before you run.** Define the exact result that alters your engineering decision and state the baseline noise floor. Stop and classify the result as inconclusive when the run-to-run spread exceeds the measured effect.
- **Ask "why is it not twice as fast?"** Identify the exact hardware resource or code path bounding the result using a live profiler or runtime counters captured during execution (`measured`). A hypothesis derived from reading source code is not a valid limiter.
- **List what else the number could measure**—such as early errors, skipped work, warm caches, dead code paths, an untuned bottleneck, ambient system noise, or a micro-slice too small to affect end-to-end latency—and rule out each item with concrete evidence.
- **Keep the trial count, spread, and limiter attached to every reported number.** Never report a single bare point estimate without sample variance and the active bottleneck.

For any performance or latency metric, execute [benchmark-checklist](../benchmark-checklist/SKILL.md) before reporting. For any evaluation result, verify that every run completed the task, confirm the gap holds across independent trials and models, and verify that the test scenario reflects real production workload.

**Reply (ASD-STE100):** Short active sentences only. Cite `principle-explain-the-number` alongside the sample size, run-to-run spread, proven limiter, and ruled-out confounders (`measured`).