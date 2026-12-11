### Investigation

**You own the answer. Plan, route, write.**

Investigation requests are strictly read-only. They produce a cited explanation or a concrete recommendation, never a code change.

1. Trace the exact code, schema, logs, or configuration the question targets. For historical or motivation questions, inspect git blame, commit messages, and linked issues (`why`).
2. Keep the throughput checkpoint to one line: `throughput checkpoint: n/a, read-only investigation`.
3. Produce the structured output (`Overview`, `Key Concepts`, `How It Works`, `Where Things Live`, `Gotchas`), or deliver a single recommendation backed by a Markdown tradeoffs table when deciding between alternatives.
4. Strip all prose bloat (**unslop**) and enforce **ASD-STE100** across the entire reply.

Do not open a PR, do not run babysit, and do not invoke **architect** unless the investigation directly precedes an approved code change. If a code change is required, hand back to the operator and re-route to **Bug fix** or **Feature**.

**Reply (ASD-STE100):** Short active sentences only. Deliver the cited investigation output with exact file and line references (`measured` from source). For verification questions, state your candid judgment with concrete reasons. Push back directly if the underlying premise is false.