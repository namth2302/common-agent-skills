---
name: clean-code
description: Anchor Uncle Bob Clean Code design rules before you write code and run check_clean_code.py before you commit.
---

# Clean Code (Uncle Bob Design and Lint)

Use [check_clean_code.py](../../scripts/check_clean_code.py) to highlight Clean Code violations across these languages:

* Python (AST analysis)
* TypeScript and JavaScript
* Go
* Java and Kotlin
* Rust and C++

## Checked Uncle Bob Rules

`check_clean_code.py` checks these 8 Clean Code rules:

* `function-too-long` (Clean Code Ch. 3): A function exceeds 30 non-blank lines.
* `too-many-args` (Clean Code Ch. 3): A function takes 4 or more arguments.
* `flag-argument` (Clean Code Ch. 3): A parameter acts as a boolean flag.
* `deep-nesting` (Clean Code Ch. 3): A function nests control blocks past 3 levels.
* `non-descriptive-name` (Clean Code Ch. 2): A function or parameter uses a placeholder or single-letter name.
* `magic-number` (Clean Code Ch. 17, G25): Function logic uses an unnamed numeric literal.
* `swallowed-exception` (Clean Code Ch. 7): An exception block ignores errors or catches bare exceptions.
* `god-class` (Clean Code Ch. 10): A class exceeds 10 methods or 200 lines.

## Phase 1: Design Anchor (Before Code)

Check your function and class shape before you write logic:

1. Keep each function small and focused on one task.
2. Limit parameters to 3 or fewer per function.
3. Split boolean flag paths into separate functions or use a mode enum.
4. Keep block depth shallow with early returns.
5. Choose clear domain names for functions and parameters.
6. Bind numeric literals outside `{-1, 0, 1, 2}` to `UPPER_CASE` constants.
7. Handle or re-raise every caught error.
8. Keep each class cohesive with one clear responsibility.

## Phase 2: Final Check (Before Commit)

Run the linter on changed files or directories after tests pass:

```bash
python3 harness/javis/scripts/check_clean_code.py <paths>
```

Force ANSI highlights or emit JSON for automated tools:

```bash
python3 harness/javis/scripts/check_clean_code.py <paths> --color always
python3 harness/javis/scripts/check_clean_code.py <paths> --json
```

Handle exit codes as follows:

* `0`: No Clean Code violations exist. Proceed to commit.
* `1`: Violations exist in the report. Fix each highlighted line and re-run.
* `2`: Target path does not exist or holds no supported source files.

## Fix Rules

* For `function-too-long`, extract cohesive helper functions.
* For `too-many-args`, group related fields into a typed object or dataclass.
* For `flag-argument`, split into two functions or pass a clear mode string.
* For `deep-nesting`, invert conditions and return early.
* For `non-descriptive-name`, rename the symbol to state its domain role.
* For `magic-number`, move the literal to a named module constant.
* For `swallowed-exception`, catch specific error types and handle them.
* For `god-class`, split responsibilities into smaller classes.
