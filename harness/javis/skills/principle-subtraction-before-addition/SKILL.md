---
name: principle-subtract-before-you-add
description: "Apply when sequencing an addition, refactor, or rewrite. Remove dead code, redundant validators, and stub references first, then build on the simpler base."
disable-model-invocation: true
---

# Subtract Before You Add

When evolving a system, remove complexity first, then build. Default to subtraction.

Make simplification a continuous investment. Leave the design slightly simpler and more capable behind the same or smaller public surface than you found it.

- Sequence dead-code and unused-branch removal before constructing new features (`measured` green between deletion and addition).
- Cut before you polish: strip the module down to its minimal working core before investing in optimization or edge handling.
- Design strictly for observed production usage, not speculative edge cases.
- Reject speculative validators, parsers, or defensive guards beyond what the specification demands.
- Simplify prompts and skill files by deleting redundant rules and bloated templates.
- When a reference or helper holds no novel logic, delete it completely rather than leaving an empty stub.

**Reply (ASD-STE100):** Short active sentences only. Cite `principle-subtract-before-you-add` and report what dead code, layers, or stubs were deleted before adding new code (`measured`).