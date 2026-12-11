#!/usr/bin/env bash
set -euo pipefail

# Tự xác định thư mục gốc của repo chứa install.sh (không phụ thuộc đường dẫn cứng)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Tự tìm thư mục chứa các skill (hỗ trợ cả <repo>/skills/ lẫn <repo>/ trực tiếp)
if [ -d "$SCRIPT_DIR/skills" ]; then
  SKILLS_SRC="$SCRIPT_DIR/skills"
else
  SKILLS_SRC="$SCRIPT_DIR"
fi

TARGET_DIRS=(
  "$HOME/.agy/skills"
  "$HOME/.cursor/skills"
  "$HOME/.claude/skills"
)

echo "1. Validating SKILL.md frontmatter and relative Markdown links in $SKILLS_SRC..."
python3 - "$SKILLS_SRC" <<'PY'
import os, re, sys

root = sys.argv[1]
skill_files = []
md_files = []

for dirpath, _, filenames in os.walk(root):
    for f in filenames:
        if f.endswith(".md"):
            full = os.path.join(dirpath, f)
            md_files.append(full)
            if f == "SKILL.md":
                skill_files.append(full)

if not skill_files:
    print(f"ERROR: No SKILL.md found under {root}")
    sys.exit(1)

errors = []

for sf in skill_files:
    with open(sf, "r", encoding="utf-8") as fh:
        content = fh.read()
    if not content.startswith("---\n"):
        errors.append(f"Missing YAML frontmatter: {sf}")
        continue
    parts = content.split("---\n", 2)
    if len(parts) < 3 or "name:" not in parts[1] or "description:" not in parts[1]:
        errors.append(f"Invalid YAML frontmatter fields: {sf}")

link_re = re.compile(r'\[[^\]]+\]\(([^)]+)\)')
for mf in md_files:
    with open(mf, "r", encoding="utf-8") as fh:
        text = fh.read()
    for match in link_re.findall(text):
        if match.startswith(("http://", "https://", "#")):
            continue
        clean_path = match.split("#", 1)[0]
        if not clean_path:
            continue
        target = os.path.normpath(os.path.join(os.path.dirname(mf), clean_path))
        if not os.path.exists(target):
            errors.append(f"Broken link in {os.path.relpath(mf, root)} -> {match}")

print(f"Checked {len(skill_files)} skills ({len(md_files)} Markdown files).")
if errors:
    print("VALIDATION FAILED:")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)
print("VALIDATION PASSED: all frontmatters valid, zero broken links.")
PY

echo "2. Symlinking skills to local CLI harnesses..."
for target in "${TARGET_DIRS[@]}"; do
  mkdir -p "$target"
  # Dọn symlink chết nếu có
  find "$target" -maxdepth 1 -type l ! -exec test -e {} \; -delete

  linked_count=0
  for skill_dir in "$SKILLS_SRC"/*; do
    [ -d "$skill_dir" ] || continue
    [ -f "$skill_dir/SKILL.md" ] || continue
    skill_name="$(basename "$skill_dir")"
    ln -sfn "$skill_dir" "$target/$skill_name"
    linked_count=$((linked_count + 1))
  done
  echo "  $target -> linked $linked_count skills"
done

echo "3. Done."