---
name: principle-build-the-lever
description: "Apply to any non-trivial work, not just bulk work: edits, migrations, analyses, checks. Build the tool that does it or proves it (codemod, script, generator, or a skill your subagents follow) instead of working by hand. The tool is the artifact a reviewer can rerun."
disable-model-invocation: true
---

# Build the Lever

When the work is non-trivial, build the deterministic tool that executes or proves it (a script, codemod, generator, or rerunnable check) instead of modifying files by hand. The threshold is non-triviality, not repetition count. Skip the tool only for one or two obvious edits.

- Complete the first unit by hand, then build the tool and prove it works by rerunning it against that first unit (`measured`). Make the tool idempotent and safe to rerun.
- A deterministic script beats fan-out subagents. When you must fan out across `javis-agent` workers, encode the recipe, the verification contract, and the edit boundaries inside one read-only skill file that workers read and cannot alter.
- Applying this principle produces a concrete artifact on disk. If no script, codemod, generator, or worker contract appears in the diff or `/tmp/`, you did not apply it. Commit the tool when the check must outlive the current session.
- Build the smallest script that executes or verifies the exact job; never build a generic framework.

**Reply (ASD-STE100):** Short active sentences only. Cite `principle-build-the-lever` and name the exact script or contract file created (`measured`).