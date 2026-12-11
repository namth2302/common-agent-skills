---
name: principle-encode-lessons-in-structure
description: "Apply when you catch yourself writing the same instruction a second time, or notice a recurring correction. Encode the rule as a lint, metadata flag, runtime check, or script instead of more text."
disable-model-invocation: true
---

# Encode Lessons in Structure

When a rule can be verified mechanically, encode it as a linter rule, type constraint, schema invariant, or deterministic check script instead of adding prose instructions.

If the lesson requires human or architectural judgment and cannot be enforced mechanically, move the rule higher in the prompt and attach one concrete example of the failure mode.

**Corollary:** When a structural enforcement gate exists, delete the prose instruction completely. The prose instruction is only a symptom of missing structure.

**Reply (ASD-STE100):** Short active sentences only. Cite `principle-encode-lessons-in-structure` and name the exact lint, schema, or check script that now enforces the rule (`measured`).