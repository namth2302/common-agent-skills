---
name: skill-installer
description: "Auto-trigger whenever the user shares a Git URL (https:// or git@) and asks to install, import, clone, or add skills (e.g., 'cài đặt link git này', 'cài skill từ link này', 'install skill from git')."
---

# Skill Installer

When the user provides a Git URL to install skills, execute this pipeline immediately:

1. Shallow-clone the Git URL into `/tmp/skill-import-<timestamp>`.
2. Find all directories containing `SKILL.md`.
   - If the repo uses `poteto-mode` / `poteto-help` / `poteto-agent` naming, port it into `~/harness/javis/skills/` (`poteto-mode` -> `javis-mode`, `poteto-help` -> `javis-help`, `poteto-agent` -> `javis-agent`, `/setup-pstack` -> `/setup-javis`) while preserving the 5-step TDD loop, `deslop` + `comment-sicko`, `measured` evidence tags, and **ASD-STE100** replies.
   - Otherwise, copy the skill directories directly into `~/harness/javis/skills/`.
3. Validate that every `SKILL.md` under `~/harness/javis/skills/` has valid YAML frontmatter and zero broken relative Markdown links.
4. Run `ln -sfn` for every directory under `~/harness/javis/skills/*` into `~/.agy/skills/`, `~/.cursor/skills/`, and `~/.claude/skills/`.
5. Remove `/tmp/skill-import-<timestamp>` and verify `ls -la ~/.agy/skills` (`measured`).

**Reply (ASD-STE100):** Short active sentences only. Report the commit hash, installed skill count, validation result, and symlink output (`measured`).