---
name: dstack
description: Set up autonomous GitHub issue pickup, coordinate project workers, or run an issue-to-PR workflow in a T3 Code project, including ownership, worktrees, CI, independent review, and agent-owned deployment releases. Use when asked to adopt this workflow, coordinate a PR queue, or run work under this workflow. Read the operations reference for requested nightly audits or alerts.
---

# dstack

Keep the default branch working. Give the user outcomes and decisions requiring their input. Own the issue, branch, review, PR, and release mechanics within project policy and current authorization.

## Adopt in a project

Read the project and repo instructions first. Identify the repos, default branches, local check commands and CI, existing claims, deploy targets, and who can merge or deploy. For a multi-repo project, keep shared rules at the project root and repo-specific commands next to the code. If asked to set it up, record these facts in the instruction files the project's agents actually load. Keep existing rules and ask only about unresolved product decisions or permissions that block the work. Verify checks and branch protection separately. Local hooks do not enforce GitHub-side merges.

Use GitHub issues for work and keep durable project facts in the project's existing documentation. Use an existing GitHub Project if configured. Create a board, change repo or account settings, or add integrations only when authorized.

## Run a task or PR queue

1. Check open issues, PRs, and worktrees for overlapping work. Use the project's claim mechanism or identify the owner and branch on the issue using the project's conventions. Respect existing claims. Open or use an issue with scope and acceptance criteria before editing.
2. Work on one branch per issue in its own worktree, based on the current default branch unless the work explicitly depends on another branch. Keep shared clones clean. Use the current T3 tools for delegation, isolated child work, and PR linking when applicable.
3. Run the relevant local checks and open a PR with the issue link, change summary, and results. Get independent review before landing under this workflow. Use a reviewer authorized by the active environment. Address blocking findings and revalidate changed code.
4. Prepare independent PRs concurrently only when delegation is authorized. One owner coordinates a queue. Land in dependency order, one at a time. Before merging each PR, bring it up to date and confirm the current head passed the required checks and review. Merge only where authorized. Treat a branch that deploys to production according to its explicit release policy.
5. After merge, verify the issue closed, remove the task's merged branch and safe-to-remove worktree, and update the project record. Preserve uncommitted or unpublished work. If handing back unfinished work, record the blocker and handle the claim under project rules.

## Record a deployment

When an authorized deployment succeeds and the target passes its smoke check, verify the full commit actually running. The deploying agent creates or verifies a release for that exact commit, using the project's naming convention or a tag such as `deployed-YYYY-MM-DD-<short-sha>`. If a tag exists, verify the commit before using it. Include the target and change or PR context. Keep independent targets distinguishable if they use the same repo. Agents maintain these records and use the previous known-good release for that target when an authorized rollback is needed. Account for migrations and other rollback prerequisites before acting.

When asked to set up recurring audits, health checks, or chat controls, read [operations.md](references/operations.md).

For personal engineering defaults, intake, skills and handoff, read [engineering.md](references/engineering.md). For project onboarding, automatic dispatch, recovery, validation and pause, read [coordinator.md](references/coordinator.md).
