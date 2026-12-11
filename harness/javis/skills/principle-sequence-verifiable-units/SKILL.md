---
name: principle-sequence-verifiable-units
description: "Apply to multi-step work (sweeps, migrations, runs of similar edits) and to how you stack commits and PRs. Break work into small units that each end in a verifiable state, check each before the next, and order delivery so the sequence proves itself to a reviewer."
disable-model-invocation: true
---

# Sequence Work into Verifiable Units

Order work into small, atomic units that each end in a checkable state, and never advance to the next unit until the current check passes (`measured`).

In a multi-file sweep, migration, or batch of similar edits, treat every unit as a strict bracket: start from a known-good state, apply one atomic change, execute the per-unit verification check, and proceed only on green. Execute the per-unit check even when an automated script or codemod performs the edit.

Deliver commits and pull requests in the order that proves the change to a reviewer:
- The failing test commit before the minimal fix commit (never altering existing test assertions without explicit operator approval).
- Dead-code subtraction before structural reshaping.
- The measured baseline before any performance optimization.
- Each commit remains atomic and landable on its own.

**Reply (ASD-STE100):** Short active sentences only. Cite `principle-sequence-verifiable-units` and list the verified unit sequence with each unit's green gate (`measured`).