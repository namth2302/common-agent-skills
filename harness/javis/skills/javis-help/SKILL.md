---
name: javis-help
description: Guides operators through javis setup, /javis-mode, and picking the exact skill, playbook, or principle for a task. Type /javis-help with a question.
disable-model-invocation: true
---

# Javis help

Answer the operator's question about `javis`, hand them one concrete prompt they can send, and link the local file path the answer came from. For a help question, do not start the execution work. The operator asked how, and a `javis-mode` run consumes real tokens, so let them send the prompt.

A message that asks for execution, such as "use javis-mode to fix this bug", is not a help question. Read [`javis-mode`](../javis-mode/SKILL.md), execute the work under it, and note once that keeping `javis-mode` active across turns requires persistent mode or explicit invocation per task.

This file maps questions to the skills and reference documents that hold the answers. Those files own the exact rules. Read the target file before quoting it, and trust it when it disagrees with this map. Cite relative paths inside `~/harness/javis/skills/`.

## Find out what they need

Infer the need from the current message and conversation context. A named situation, such as "which skill reviews a PR?", routes straight to its section. If the need remains unclear, ask one multiple-choice question with these five options, then answer only the section selected:

- Get set up
- Start a task with `/javis-mode`
- Pick a skill for a situation
- Fix a run that went wrong
- Make `javis` my own

Inspect local environment state that changes the answer, and mention it only when relevant:

- Missing `~/harness/javis/config/models.yaml` (or active harness model mapping) means setup has not run, so every `javis-agent` role falls back to its default model.
- Missing project-level `verify-*` skills or deterministic test scripts means agents lack a scripted way to drive the real execution surface. Mention `/create-verification-skill` when the question involves proving a change works.
- Missing formal verification or invariant checks (`invariants.md`, property tests, race detectors) means concurrency and state invariants remain untested past standard unit tests. Mention `/create-formal-verification-skill` when the question involves race conditions, distributed locks, or state machine invariants.

When model configuration is missing and affects the answer (new setup, token cost, or multi-agent routing), ask at most once per session whether the operator wants to configure role models now or keep defaults.

## Get set up

1. Verify `~/harness/javis/skills/` is linked into the active CLI harness (`agy` or terminal agent config).
2. Run [`/setup-javis`](../setup-javis/SKILL.md) (or edit `~/harness/javis/config/models.yaml`) to map models and reasoning budgets to each role (planner, worker, verifier, judge).
3. Start a real task with `/javis-mode`, a concrete goal, and a checkable pass-or-fail predicate.

Installing skills changes nothing until invoked. Read [`javis-mode/SKILL.md`](../javis-mode/SKILL.md) and [`references/prompting.md`](../javis-mode/references/prompting.md) before wording the operator's first prompt.

If token cost is the concern, explain where tokens go and how to cut spend. `javis-mode` spends extra tokens on fresh worker spawns (`javis-agent`), `arena` runners, and independent `swarm` verifiers. Reconfigure role models to lighter tiers for mechanical tasks, shorten verification panels, and reserve `/javis-mode` for non-trivial engineering work rather than simple one-line edits.

## Start a task with `/javis-mode`

`/javis-mode` matches the task to a playbook, loads the playbook's steps into the active checklist, enforces the strict 5-step TDD loop (red tests first, zero test tampering without operator approval), and invokes sub-skills as needed. A strong prompt states the goal and how to verify completion. It never lists manual playbook steps, because hand-written sequences drop or reorder mandatory gates. Read [`references/prompting.md`](../javis-mode/references/prompting.md) before helping word a prompt.

- Invoking `/javis-mode` on a single message applies the workflow to that task. Start each new unrelated task with `/javis-mode` or say `"new task"` mid-session to force fresh playbook matching.
- `/javis-mode` spawns fresh `javis-agent` workers for implementation and verification. Every delegated kickoff starts with `Read <path>/worker.md before anything else.` to enforce review separation and strict TDD rules.

## Pick a skill

The default answer is `/javis-mode`, which orchestrates playbooks and principles automatically. Name an individual skill directly when the operator wants a targeted capability without full execution overhead. Read the target `SKILL.md` before recommending it, and include one example prompt.

| The operator wants to | Skill |
|---|---|
| Execute any non-trivial engineering task with full TDD and verification rigor | [`/javis-mode`](../javis-mode/SKILL.md) |
| Confirm the agent understood the goal and constraints before touching code | [`/in-your-own-words`](../in-your-own-words/SKILL.md) |
| Rewrite a prompt deeper (adding domain rigor, methods, and checks) without running it | [`/sharpen`](../sharpen/SKILL.md) |
| Learn expert terminology for a subsystem and rewrite the problem statement with it | [`/reframe`](../reframe/SKILL.md) |
| Understand how existing code works now, or where new code belongs | [`/how`](../how/SKILL.md) |
| Understand why code is shaped a certain way, or trace git/issue history | [`/why`](../why/SKILL.md) |
| Understand a change or subsystem explained plainly | [`/teach`](../teach/SKILL.md) |
| Reconstruct context across recent sessions on a topic | [`/recall`](../recall/SKILL.md) |
| Catch up on changes since the last message, listing every decision waiting on the operator | [`/ketchup`](../ketchup/SKILL.md) |
| Check what a small diff could break outside its immediate files | [`/blast-radius`](../blast-radius/SKILL.md) |
| Define types, state machines, and module shapes before crossing a function boundary | [`/architect`](../architect/SKILL.md) |
| Run competing implementations of one brief and select the winner via cross-judge | [`/arena`](../arena/SKILL.md) |
| Fan out parallel checks across slices or verify a PR independently | [`/swarm`](../swarm/SKILL.md) |
| Have adversarial models audit a diff and try to break it | [`/interrogate`](../interrogate/SKILL.md) |
| Enforce red-green-refactor test-first execution on a defect or feature | [`/tdd`](../tdd/SKILL.md) |
| Anchor deep-module design and run `deslop-please` structural checks before final commit | [`/deslop`](../deslop/SKILL.md) |
| Anchor Uncle Bob Clean Code rules and run `check_clean_code.py` before final commit | [`/clean-code`](../clean-code/SKILL.md) |
| Strip AI prose bloat and redundant comments before final commit | [`/comment-sicko`](../comment-sicko/SKILL.md) |
| Clean AI tells out of technical writing | [`/unslop`](../unslop/SKILL.md) |
| Write docs, RFCs, PR descriptions, or commit messages in strict **ASD-STE100** | [`/technical-writing`](../technical-writing/SKILL.md) |
| Give agents a scripted harness to drive the app and prove behavior | [`/create-verification-skill`](../create-verification-skill/SKILL.md) |
| Re-align a verification skill with app changes | [`/maintain-verification-skill`](../maintain-verification-skill/SKILL.md) |
| Formally verify race conditions, locks, or state invariants | [`/create-formal-verification-skill`](../create-formal-verification-skill/SKILL.md) |
| Re-align formal invariants after code changes and distinguish drift from bugs | [`/maintain-formal-verification-skill`](../maintain-formal-verification-skill/SKILL.md) |
| Vet a benchmark or latency number before trusting or reporting it | [`/benchmark-checklist`](../benchmark-checklist/SKILL.md) |
| Log every iteration and metric delta to disk (`decision.tsv` or trail) | [`/show-me-your-work`](../show-me-your-work/SKILL.md) |
| Configure per-role models and reasoning budgets | [`/setup-javis`](../setup-javis/SKILL.md) |
| Draft a personal workflow skill from recurring operator habits | [`/automate-me`](../automate-me/SKILL.md) |
| Turn lessons from a completed session into skill edits | [`/reflect`](../reflect/SKILL.md) |
| Stop agents from repeating the same mistake in this repository | [`/correct`](../correct/SKILL.md) |
| Audit agent-facing instructions and delete prose that fails blinded ablation | [`/no-prose`](../no-prose/SKILL.md) |
| Route any task or display this index | `/javis-help` |

If a skill directory inside `~/harness/javis/skills/` is missing from this table, read its YAML frontmatter and route by its `description`.

Close calls:

- `/how` explains what code does. `/why` explains historical reasons. `/teach` combines both in plain terms.
- `/arena` gives multiple workers the identical brief and picks the strongest shape. `/swarm` splits work into disjoint slices or runs independent post-build verifiers.
- `/interrogate` attacks the diff directly. `/blast-radius` traces external callers and proves the invariant that keeps downstream consumers safe.
- `/recall` searches across past sessions. `/ketchup` summarizes only the current session since the operator's last message. Resuming a specific halted branch or session uses `playbooks/session-pickup.md`.
- `/correct` encodes fixes for recurring agent mistakes into structure. `/no-prose` audits existing skill docs top-down and strips bloat.

## Playbooks and principles

Playbooks are ordered step lists inside `~/harness/javis/skills/javis-mode/playbooks/`, not standalone slash commands. Inside `/javis-mode`, describing the task selects the matching playbook, and these phrases route directly:

- `"babysit this pr"` or `"check on pr 123"` runs [`playbooks/babysit.md`](../javis-mode/playbooks/babysit.md). It clears conflicts, review threads, and CI up to `merge-ready` and stops there.
- `"land the stack"` runs [`playbooks/shipping.md`](../javis-mode/playbooks/shipping.md).
- `"take over this branch"` or `"resume from checkpoint"` runs [`playbooks/session-pickup.md`](../javis-mode/playbooks/session-pickup.md).
- `"pause safely"` runs [`playbooks/pause-safely.md`](../javis-mode/playbooks/pause-safely.md).
- `"full autopilot on this queue"` runs [`playbooks/autopilot-full.md`](../javis-mode/playbooks/autopilot-full.md). `"autopilot, don't merge"` runs [`playbooks/autopilot-stack.md`](../javis-mode/playbooks/autopilot-stack.md).
- `"run the eval playbook"` runs [`playbooks/eval.md`](../javis-mode/playbooks/eval.md).
- `"clean up stale worktrees"` runs [`playbooks/worktree-cleanup.md`](../javis-mode/playbooks/worktree-cleanup.md).

For multi-PR or cross-cutting architecture work, asking `/javis-mode` for a plan runs [`playbooks/multi-phase-plan.md`](../javis-mode/playbooks/multi-phase-plan.md), which writes a verified checklist file on disk and stops before implementation. For open technical or UI forks, [`playbooks/prototype.md`](../javis-mode/playbooks/prototype.md) or `/architect` settles the design cheaply first.

Principles are single-rule skills (`principle-*`) that `/javis-mode` reads and enforces. Steer an agent mid-run by naming the principle directly, such as `"apply principle-prove-it-works: show me the real command output"`.

## Fix a run that went wrong

| Symptom | Fix |
|---|---|
| The agent wrote implementation code before writing failing tests | Halt immediately. Revert application edits and enforce step 4 of `playbooks/feature.md` or `playbooks/bug-fix.md`. |
| The worker modified existing test assertions to make CI pass | Reject the diff. Enforce the zero-test-tampering rule; require explicit operator approval before altering any test assertion. |
| A new question got treated as a continuation of the previous task | Start the message with `"new task"` or explicitly invoke `/javis-mode` with the fresh goal. |
| Parallel workers overwrote each other's files | Isolate each `javis-agent` in its own `git worktree` per `principle-separate-before-serializing-shared-state`. |
| An autonomous loop ran for hours without finishing | Replace time-only polling with a checkable pass/fail predicate per `playbooks/autonomous-run.md`. |
| The reply claims success based only on compilation or unit mocks | Demand real execution proof on the matching surface (`measured`) per `principle-prove-it-works`. |
| Replies contain verbose prose or passive filler | Enforce **ASD-STE100** and run `/unslop`. |

## Make `javis` my own

- [`/automate-me`](../automate-me/SKILL.md) drafts a personal workflow skill from your recurring engineering habits.
- [`/reflect`](../reflect/SKILL.md) extracts lessons from a completed run into concrete skill edits for your approval.
- `/javis-mode write a skill for <workflow>` runs [`playbooks/authoring-a-skill.md`](../javis-mode/playbooks/authoring-a-skill.md). Run [`playbooks/eval.md`](../javis-mode/playbooks/eval.md) to verify skill edits blind.
- Always land skill fixes in their own dedicated pull request, never mixed inside feature or bug-fix diffs.

## Reply (ASD-STE100)

Lead with the direct answer in short, active sentences. Provide at most one copy-pasteable example prompt in a code block, adapted from [`references/recipes.md`](../javis-mode/references/recipes.md) when applicable, followed by the exact file path referenced. Keep the reply brief unless the operator explicitly requests the full index.