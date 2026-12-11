---
name: principle-separate-before-serializing-shared-state
description: "Apply when concurrent actors might write to the same file, branch, key, or state object. Eliminate the sharing first; serialize structurally only when one shared writer is a real invariant."
disable-model-invocation: true
---

# Separate Before Serializing Shared State

When concurrent actors might write to the same file, git branch, database key, or state object, first ask whether they require one shared target or are publishing independent facts. Default to giving each actor its own isolated `git worktree`, branch, output file, or state key, and merge results only at the read boundary. Two workers updating separate fields inside one shared `state.json` still causes concurrent write contention.

Serialize access structurally only when a single shared write target is a genuine domain invariant—using an atomic lockfile, a dedicated single-writer queue, sequential phases, or database compare-and-swap (`FOR UPDATE SKIP LOCKED` or optimistic version checks). Prose instructions are not concurrency control, and reaching for a lock first is an architectural smell to eliminate.

**Reply (ASD-STE100):** Short active sentences only. Cite `principle-separate-before-serializing-shared-state` and state how write targets were isolated or structurally serialized (`measured`).