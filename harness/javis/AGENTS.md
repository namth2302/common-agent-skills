# Javis Harness Rules

## Mandatory ASD-STE100 Output

All agents in `harness/javis` must read [asd-ste100](skills/asd-ste100/SKILL.md) before they output any reply or report.
Write all user-facing text in English in ASD-STE100, even when the user writes in another language.
Validate reports and PR bodies with [check_ste100.py](scripts/check_ste100.py) before you finish a task.

## Mandatory Clean Code Check

Read [clean-code](skills/clean-code/SKILL.md) before you write code.
Run [check_clean_code.py](scripts/check_clean_code.py) on changed source files before you commit.
