---
name: principle-laziness-protocol
description: "Apply when refactoring, evaluating diff size, or tempted to add abstractions, layers, or signal threading. Bias toward deletion and the smallest change that solves the problem."
disable-model-invocation: true
---

# Laziness Protocol

- **Consolidate decisions.** Never repeat the same branch or condition across multiple files. Compute the decision once behind a single source of truth and pass the outcome as a simple boolean or enum flag.
- **Minimize the diff.** Write the smallest change that solves the verified requirement. Fewer direct lines beat speculative abstractions, wrapper layers, or "elegant" boilerplate.
- **Bias toward deletion.** Remove dead branches, unused parameters, and redundant indirection before adding new code. Revert any complexity that does not produce a measured improvement.

**Reply (ASD-STE100):** Short active sentences only. Cite `principle-laziness-protocol` and report the net line delta or deleted abstractions (`measured`).