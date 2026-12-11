### Pause safely

**You own a clean stop. Leave a checkpoint a cold-start agent can resume from.** This playbook runs on explicit pause requests only. On "keep going", "going to bed, keep going", or "do not stop", do not pause.

1. Stop at a safe boundary. Complete the current atomic unit or revert it cleanly. Start nothing new, and terminate any nested `javis-agent` workers.
2. Take zero irreversible actions while pausing. Do not open a PR and do not push unless a remote branch already exists for this task.
3. Persist uncommitted work on disk. Stage and commit local edits as one clear `wip:` commit on the current branch so nothing is lost. If the working tree fails tests or build checks, state that in one line inside the commit body (`measured`).
4. Write the resume note outside the context window at `/tmp/<slug>-resume.md`. Record the goal, active step, verified progress, current tree state, next ordered actions, key file paths, and active gotchas. If a **show-me-your-work** trail file already exists, reference its path instead of duplicating rows.

**Reply (ASD-STE100):** Short active sentences only. Report the exact loop position, what is saved on disk versus held in context (file paths only, no diff dumps), the `wip:` commit SHA and working tree status (`measured`), and the first action upon resume. State plainly that this is a checkpoint pause, not a final report.