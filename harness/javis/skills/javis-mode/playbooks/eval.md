### Eval

**You own the experiment design. Plan, blind, run, synthesize.** Scale the design to the change: skip full evals for mechanical fixes, and apply only the controls that can change the merge decision.

**Non-negotiables for blinding:**
* Never include `eval`, `test`, `judge`, `experiment`, `rubric`, `score`, `compare`, `benchmark`, `candidate`, or `arena` in any directory path, file name, or prompt visible to a candidate.
* Write every candidate prompt as an organic operator request. State only the functional goal, never the meta-experiment.
* Eliminate all chain-eliciting cues. Never ask a candidate to list which skills, principles, or files it read. Ask for general design notes only, and grade rule adherence from code shape and execution traces, never self-report.
* Sanitize all directory and branch names. Use realistic project names an operator would choose.
* Never reveal to any candidate that other candidates exist.
* The judge may know it is grading, but it sees outputs under sanitized labels only (`variant-a`, `variant-b`), never model names or system prompts.
* When comparing two variants, one blinded judge scores both sets in a single pass on one scale. For pairwise comparison, run two passes with swapped A/B order (count order flips as ties to cancel position bias) and verify whether winners are simply longer (verbosity bias).

**Steps:**
1. **Frame and preregister.** Freeze the variants, task prompts, deterministic checks, exclusion rules, and promotion threshold before execution. Pair each variant against an unmodified control arm on identical `(task, model)` cells. Include a negative-control task when the edit could over-trigger or bloat unrelated work. For multi-part edits, run an ablation (minimal subset or leave-one-out) so dead clauses do not ride along. Define deterministic behavioral checks first; write a 3 to 6 criterion rubric only for subjective dimensions, and withhold both from candidates.
2. **Set up sanitized environments.** Provision an isolated working directory or git worktree per candidate with the target variant installed. Plant realistic context an organic task would contain: project skeleton, schemas, and standard skills.
3. **Author organic prompts.** Write realistic prompts without leaking evaluation criteria. Run one baseline pilot to confirm tasks do not hit ceiling or floor limits before scaling.
4. **Spawn N parallel candidates.** Launch isolated `javis-agent` instances (kickoff first line: `Read <path>/worker.md before anything else.`) inside their sanitized directories with identical prompts per `(task, model)` cell. Run `k >= 2` independent trials per cell when stochastic variance could flip the verdict (report `pass^k` or spread, and classify gaps inside noise as inconclusive).
5. **Grade deterministically first, then run a blinded judge.** Execute automated behavioral and code-shape checks first. If deterministic gates decide the outcome, skip the judge. Otherwise spawn one blinded judge from a separate model family via **arena** Phase C, passing only sanitized output labels and the subjective rubric.
6. **Verify adherence and zero contamination from execution logs.** Inspect local session transcripts and file-access logs inside the active workspace rather than trusting candidate summaries. Confirm treatment runs read the target variant and control runs never accessed sibling directories, git history, or other trials. Report intention-to-treat totals across all assigned runs before any per-protocol slice when dropouts occur.
7. **Audit every candidate output directly.** Read each output end to end and compare against the judge's verdict. Disagreement indicates judge bias or an ambiguous rubric. Include blinded baseline-versus-variant pairs when prose quality or architectural judgment determines the decision.

**Reply (ASD-STE100):** Short active sentences only. Report the variant under test, deterministic checks and rubric, per-candidate notes