---
name: principle-prove-it-works
description: "Apply after completing a task, before declaring done. Verify against the real artifact (run the feature, read the actual value, inspect the diff), not a proxy, self-report, or 'it compiles.'"
disable-model-invocation: true
---

# Prove It Works

Verify every output by checking the real artifact directly: run the command or endpoint, read the stored database row, and inspect the diff (`measured`). Proxies—such as file modification timestamps, worker self-reports, cached logs, or a passing compilation—do not count. When a check fails, suspect your observation method before blaming the system.

Script the verification check whenever possible. A deterministic script that reruns the comparison beats a manual one-time look. Save its output where the operator can inspect it, and commit the script only when the audit trail must remain reproducible.

**Reply (ASD-STE100):** Short active sentences only. Cite `principle-prove-it-works` and state the exact real-surface output (`measured`) that proved the result.