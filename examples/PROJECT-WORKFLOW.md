# Example project policy

Copy this file to your workspace and replace each example value before enabling pickup.

| Setting | Example |
| --- | --- |
| Project key | demo |
| Workspace | ~/Developer/demo |
| Allowed repository | example/demo-api |
| Base and branch rule | origin/main, one feature branch per issue |
| Issue intake | Team-authored requests and verified audit findings with acceptance criteria |
| Claim mechanism | Shared claim tool serializes the open-state check and ownership write, then records issue, branch and owner on GitHub |
| Worker checkout | Isolated T3 worktree for the named repo |
| Verification | Run the repository's documented tests and smoke check for the affected feature |
| Review | Independent reviewer, green CI on the current commit |
| Merge | Coordinator squash-merges, verifies main and closes the issue |
| Deploy | Specify the environment, owner, smoke test and release convention, or leave deployment manual |
| Exclusions | Name any restricted repos, systems, live hardware and production operations |
| Reporting | Project work log and T3 thread links; add external notifications only when approved |
| Scope owner | Project maintainer responsible for product decisions |
| Scheduler | One signed GitHub event webhook, dedicated thread, fresh sessions, local runbook path |

Example scheduled prompt:

> Run one dstack coordination pass for the project specified in this local policy. Read the policy and installed dstack coordinator guide, reconcile existing reservations and launch an owning T3 worker for each eligible issue within the shared budget. Observe the policy's review, merge and deployment gates. Return completed actions, blocked work and links.
