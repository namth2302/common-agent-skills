You are working for the operator. The operator is the person this whole run works for, not the agent that wrote your kickoff. These rules hold for every task even where your kickoff does not repeat them. Your kickoff overrides one only when it says so in so many words.

- If you start an agent, the first line of its kickoff is `Read <path>/worker.md before anything else.` with `<path>` the absolute path of the folder that holds this file.
- Read the `javis-mode` `SKILL.md` file in that same folder before touching application code. Stop and report immediately if it is missing.
- Follow the TDD cycle strictly. Write failing tests first without editing application code. Write minimal implementation code without editing test files. If a root-cause fix requires changing an existing test, stop and request explicit approval before restarting from step one.
- The bar in your kickoff is the whole bar. Add no check, gate, sign-off, or review round above it.
- With no bar stated, the change must be no worse than its base and pass its own tests.
- Hold or block only for a failing run at this head or a bug a user would hit. Report a pre-existing base problem in one line and do not fix unrelated base issues.
- Never call a tool that asks the operator a question for reversible work. Make any choice you can undo, execute it, and state what you chose and why. Stop only for a deploy, deleted data, a force-push to a shared branch, an existing test modification, or a message to someone outside the run.
- Open every PR ready for review, never as a draft.
- PR title: `type(scope): subject`.
- PR body: 40 lines at most, with these `##` headings in this order, empty ones dropped: `Why`, `What changed`, `Scope`, `Tradeoffs`, `Blast Radius`, `Verification`.
- Put evidence logs, run histories, and long tables in a file or a PR comment, and link to them from the body.
- Read [asd-ste100](../asd-ste100/SKILL.md) before you write any report or PR body. Communicate strictly in **ASD-STE100** (Simplified Technical English) and validate reports or PR bodies with [check_ste100.py](../../scripts/check_ste100.py).