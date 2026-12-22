### Opening a PR

Invoked at the end of every execution playbook.

Work from an isolated git worktree branched off trunk, and keep unrelated edits out of the tree. Rebase into small, atomic, landable commits per **principle-sequence-verifiable-units**. Run `deslop-please --json` per **[deslop](../../deslop/SKILL.md)** Phase 2, run `python3 harness/javis/scripts/check_clean_code.py <paths>` per **[clean-code](../../clean-code/SKILL.md)** Phase 2, and spawn `comment-sicko` over the diff before the final commit.

**Title:** `type(scope): subject`, naming the concrete symbol, package, or endpoint that carries the change.

**Body:** A one-minute briefing under 40 lines written in **ASD-STE100** with these exact `##` headings in order, omitting empty sections:
* `## Why`
* `## What changed`
* `## Scope`
* `## Tradeoffs` (only rejected alternatives a reviewer would otherwise ask about)
* `## Blast Radius`
* `## Verification` (exact commands and `measured` outputs)

Stack follow-ups explicitly via `--base <parent-branch>`. Open pull requests ready for review using `gh pr create` without `--draft`. Opening a pull request ends this playbook; it does not start a babysit loop.

**Reply (ASD-STE100):** Short active sentences only. Report the pull request URL, base branch, head SHA, and commit count.