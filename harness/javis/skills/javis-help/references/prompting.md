# Word the prompt

A prompt states the intent and the check for done. The playbook supplies the execution steps, so a few plain sentences beat a long specification.

## Put in

* **The goal.** State what is broken or what behavior you want.
* **The done check.** State a predicate that passes or fails (`measured`). "Make it better" and a timer duration are not checks.
* **The proof to show.** Demand real command output, a live trace, the stored database row, or a before-and-after benchmark number.
* **What you already know.** Include an exact symptom, reproduction step, error log, or issue link to save search turns.
* **The real constraints.** Phrases like `"reproduce first"`, `"do not change any code yet"`, `"zero behavior change"`, and `"stop for review before proceeding"` alter execution directly.

## Leave out

* **The how.** Specify what to achieve and leave room for the agent to find the cleanest implementation.
* **A manual list of skills or steps.** Hand-written sequences drop or reorder mandatory playbook gates. Name a skill only to override a default choice.
* **Your theory of the root cause** until the agent restates the problem. An early guess narrows the search space prematurely.

## Load the context first

* For a noisy report, instruct the agent to restate the underlying problem in its own words in plain **ASD-STE100** before touching files. A misreading surfaces before any code exists.
* In a fresh session, run `/recall` on prior work for the topic so the new agent inherits settled context.
* Before changing unfamiliar code, run `/how` to trace mechanics and `/why` to trace history. An agent without a traced model patches the symptom at the first plausible line.
* Run `/teach` to test an architectural choice, such as `"convince me this fixes the root cause rather than masking the symptom"`. An argument is easier to audit than a summary.

## Design before the plan

* Never accept the first design. Request throwaway prototypes of two or three options in `/tmp/` and select from measured evidence.
* Let prototypes settle open technical questions. Never review an abstract plan adversarially, because reviewers invent hypothetical risks that never occur.
* For a shared package or internal API, request the usage example or interface contract first, then work backward to implementation. That contract becomes the target the agent verifies against.
* Request a multi-phase plan only after the design settles. Every step in the plan must end in a checkable gate.

## Follow up short

* `"do it"`, `"continue"`, and `"keep going until done"` are complete prompts once the session holds the task context.
* Start with `"new task"` whenever the topic changes. Otherwise `/javis-mode` treats the message as the next step of the active playbook.

## Before stepping away

* State `"i am stepping away"` or `"i am going to bed"` so the agent stops pausing for routine approvals.
* Express `done` as an executable predicate every iteration can verify, and feed that predicate to the autonomous loop.
* Request a fresh git worktree branched off a named base.
* Pre-answer routine gates, such as `"do not ask before committing reversible changes"`.
* Require a decision log (`decision.tsv` or **show-me-your-work** trail) on disk for later audit.
* Define a dead-end exit: `"if truly blocked after multiple pivots, stop and write up the exact blocker"`.

## Steer in one line

* **Restate the goal:** `"i said the goal is to reproduce the defect. i did not ask for a fix yet."`
* **Name the principle:** `"apply principle-prove-it-works. show me the real runtime output, not the build log."`
* Naming a principle works because the agent already loaded the rule. Its reply must name the exact decision that the principle changed.