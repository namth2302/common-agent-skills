# Prompts worth copying

Swap in real file paths, symbol names, and checkable predicates. Short declarative phrasing works best.

## Understand

* `/javis-mode read <thread-or-issue>. restate the underlying problem in your own words in plain ASD-STE100.`
* `/in-your-own-words <long or ambiguous operator requirement>`
* `/sharpen <the prompt you plan to send>`
* `/reframe <what you are building, in your own words>`
* `/javis-mode investigate why <symptom>. report what is proven, what data you inspected, and your ranked hypotheses. do not modify any code.`
* `use /how to trace <subsystem>. then use /why to find out why it regressed recently.`
* `/recall my work on <topic> from last week, then read <issue-or-file>.`
* `/teach me why you chose this shape over <alternative>. state the concrete tradeoffs.`
* `/javis-mode take over this branch. read the decision log, diff completed versus pending work, and resume. do not redo finished work.`

## Build

* Defect: `/javis-mode <symptom>. reproduce first, write a failing test, fix with minimal diff, and verify.`
* App defect: `/javis-mode reproduce this with /verify-<app>. if it reproduces on trunk, fix it under strict TDD and prove the fix on the live surface.`
* Cheap unit defect: `/javis-mode reproduce <bug> first. write a failing test before touching application code, fix it, and rerun.`
* Feature: `/javis-mode add <behavior>. write failing tests first. <current output> stays byte-identical. verify both.`
* Refactoring: `/javis-mode move <code> into one module with zero behavior change. pin current behavior with a test first and prove equivalence after.`
* Performance: `/javis-mode <operation> takes <duration> on <fixture>. profile it first, fix the measured bottleneck, and report before versus after.`

## Design and plan

* `/javis-mode prototype three options for <feature> in /tmp/. wire them behind a switcher for comparison.`
* `/javis-mode we need <feature>. run /architect first, and settle open questions with throwaway prototypes. stop for review before writing production code.`
* `/javis-mode write a usage example for <new package> first. then /teach me why it improves on the current package.`
* `ask /arena for competing implementations of <module-or-contract> and pick the winner via cross-judge.`
* `/javis-mode turn this design into a multi-phase plan. small verifiable PRs, each with unit, live, and perf checks.`
* `/javis-mode plan the migration of <library> to <target>. small verifiable PRs. output must match the original behavior identically.`

## Review and ship

* `/interrogate the entire branch skeptically. do not change any files. report only real defects, race conditions, or regressions.` Read the Dropped list too.
* `/no-prose <dir or repo>` audits agent-facing markdown, encodes enforceable rules in code or linters, and prunes dead prose via blinded ablation.
* `/create-formal-verification-skill prove <invariant> holds in <module>, even when <steps> interleave or retry.` After merges or refactors in that module: `/maintain-formal-verification-skill`.
* `/swarm check every package under <dir> against its test and lint gate. one worker per package. one consolidated report.`
* `/javis-mode open the pr. small ordered commits, measured evidence in the description.`
* `/javis-mode babysit this pr. drive it to merge-ready.` For status only: `/javis-mode check on pr <number>. report anything blocking.`
* `/javis-mode land the stack.`

## Away and back

* `/javis-mode i am stepping away. build <goal> in a fresh worktree off <base>. done means <checkable-predicate>. log every iteration in decision.tsv. do not ask before committing reversible changes. loop until done. if truly blocked after multiple pivots, stop and write up the exact blocker.`
* `/show-me-your-work catch me up on what ran overnight.` Read the Attention section first.
* `/ketchup` summarizes this session since your last message and lists every open decision waiting on you.
* `/javis-mode full autopilot on this queue. each PR is independent.`
* `/javis-mode autopilot these stacked changes, but stop at verified. do not merge.`
* `/reflect capture lessons from this run so the next run avoids repeating mistakes.` Approve only edits that change a future agent decision.