### Authoring or modifying a skill

**You own the skill's voice.**

1. Author or update the target `SKILL.md` inside `~/harness/javis/skills/<skill-name>/` following the harness frontmatter and ASD-STE100 conventions.
2. Validate the skill: confirm YAML frontmatter contains `name` and `description`, verify every referenced playbook or script path exists on disk, and verify all cross-skill links resolve.
3. Add deterministic test cases or validation checks if the skill enforces structural rules. Skip tests if the skill governs subjective style only.
4. Run `deslop`, run `check_clean_code.py` and spawn `comment-sicko` if code or scripts changed, and execute **Opening a PR**.

When in doubt, delete. Keep only prose that changes an agent decision. Command the action directly and omit the rationale. Add an explanation only when a rule causes confusion without one. Match tone to scope. Point at structural sources (types, schemas, linters, configs) per **principle-encode-lessons-in-structure**. Delegate to other skills by relative path; never restate their rules. When a recurring workflow lacks coverage, propose a new skill.

**Reply (ASD-STE100):** Short active sentences only. Report the skill summary, key design decisions, and exact validation results (`measured`).