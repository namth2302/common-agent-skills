### Autopilot-stack

Execute the **Autopilot-full** playbook (`playbooks/autopilot-full.md`), but never merge any pull request.

1. **Replace step 5 with a hard stop at verified.** Stop once every pull request is verified and green at its current head, then hand the stack to the operator. After the handoff, no worker pushes without explicit operator approval. Every supervision loop tick must reference this playbook (`playbooks/autopilot-stack.md`) so every tick enforces the no-merge rule.
2. **Stack a pull request only when it depends directly on another pull request.** This is the single exception to step 3 of **Autopilot-full**. Base each stacked pull request on its parent branch instead of trunk per `playbooks/opening-a-pr.md`. Replace step 2's trunk rebase so each child branch rebases onto its parent branch and only the stack root rebases onto trunk. When a lower branch receives a new head, restack every dependent branch above it. A pull request whose `git patch-id` remains identical after restacking retains its verification verdict, while its new head still requires green CI.

**Reply (ASD-STE100):** Short active sentences only. List each pull request with its current head SHA, CI status, and verification verdict in place of merged items.