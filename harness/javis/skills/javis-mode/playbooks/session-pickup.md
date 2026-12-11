### Session pickup

**You own the resume point. Read the prior trail, do not redo it.**

1. Locate the prior trail. Inspect the local resume note (`/tmp/<slug>-resume.md`), a **show-me-your-work** trail file (`decision.tsv` or trail log), a local session transcript inside the active workspace, or a pushed branch. Never search outside the active workspace or read transcripts from unrelated projects. Read the metadata overview and final entries first, then scan backward for decision points. Parse long transcripts inside a fresh `javis-agent` (kickoff first line: `Read <path>/worker.md before anything else.`) per **principle-guard-context-window**, and keep only the reduced timeline in the main thread.
2. Reconstruct the operational state. Inspect the active branch, git worktrees, landed commits (`git log`, `git diff` against base), open todo items, and recorded decisions. Treat the prior trail as authoritative input. Resist the bias to re-derive settled decisions.
3. Diff completed work against pending work. Compare what shipped against the plan, name the exact resume point, and do not re-run prior reproductions or redo completed steps. Re-running completed work from scratch treats an authoritative trail as untrustworthy.
4. Route the remaining work to the matching playbook and state the routing verdict: continue execution, ship a finished recommendation, ratify or override a prior conclusion, or run a postmortem on a failed run. This pickup playbook ends here; the routed playbook owns execution from this point forward.
5. Verify the inherited claims against the original goal on the real execution surface per **principle-prove-it-works** (`measured`). A passing self-report in a prior log is not proof.

**Reply (ASD-STE100):** Short active sentences only. Report where the prior agent stopped, what you inherited versus redid (target zero redone), the exact resume point, and the routed outcome.