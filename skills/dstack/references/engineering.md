# Engineering playbook

## Choosing a workflow

The skills named below (Ponytail, tstack, Mstack, pstack, gstack, astack, Thermo-Nuclear) are separate, optional installations and one person's example routing. Without them, do the same job with your own tools; dstack itself needs none of them.

Choose the matching workflow automatically from the task. Read its instructions before acting. Project rules, explicit user scope, and current tool permissions govern all actions. A skill does not grant permission to delegate, publish, merge, deploy, contact people, or change infrastructure.

- **Coding and routine review:** Apply Ponytail to implementation. Use Ponytail Review for a normal change review. Check actual behavior, relevant callers, and important regressions before calling work done.
- **Project delivery:** Use dstack for work across issues, PR ownership, worktrees, merge order, and deployment records. For an authorized PR, use tstack file-pr for the writeup and babysit-pr for requested monitoring, following the harness's native PR tools and wait rules. Use the project's default branch and deployment policy. Use tstack council or sol-loop when an independent cross-model review is authorized and useful. Full-send and full-stop are convenience entry points for a single change and share the same authorization boundaries.
- **Engineering design and verification:** For substantial technical planning, investigation, or verification design, use the matching Mstack playbook and map its OpenCode examples to current tools. For shared interfaces, compatibility changes, or surprising downstream effects, use pstack blast-radius. Use pstack's behavior-testing and proof guidance for meaningful verification. Skip duplicate plans and review loops.
- **Product work:** Use gstack office-hours or the corresponding plan review for product discovery and gstack qa-only for an authorized report-only QA pass. Use astack dogfood for end-to-end journeys that the task authorizes exercising and fixing, and its specialist skills for launch readiness, discoverability, instrumentation, or hardening. Use established project design skills for visual implementation.
- **Structural review:** Use Thermo-Nuclear Code Quality Review for deep maintainability audits, especially when risky abstractions or repeated structural problems motivate the work. It replaces the ordinary maintainability pass for that scope. Preserve findings as review output unless changes are authorized.

Pick one primary skill for each job. Add a second only for a distinct need. Use the actual skill path when upstream labels a relevant specialist explicit-only. Scheduled audits, monitors, external services, and project-specific deploy rules remain project configuration.

## How work enters the queue

An audit files verified, deduplicated findings with evidence and acceptance criteria. A change-request thread finds or files the issue, records the desired observable result and dependencies, and either owns it or hands it to the dispatcher. Split work when units can be tested and reviewed independently. Keep closely coupled changes together. Record proposed alternatives as proposals until decided. Out-of-scope discoveries get linked follow-ups. A worker never needs the user to repeat an already authorized implementation request.

## Working agreements

- Keep one owner, branch, worktree and PR per independent change. Start from the current default branch. Check for existing claims, overlapping files, active threads and stacked changes first.
- Reproduce a defect or document an observable failure, make the smallest complete fix, check affected callers and replay the real behavior. Write focused regression tests where they distinguish the original failure. Keep physical verification separate from simulated evidence.
- Run repo CI locally and on GitHub. File a PR with the issue link, outcome, tests and limitations. Use the host's PR and issue linking and watch mechanisms. A separate reviewer evaluates the current head. On conflict or meaningful change, refresh checks and review.
- Land in dependency order, recheck the default branch, close the issue, remove merged branches and clean worktrees, preserve unpublished work. Deploy only under the specific project's policy. Verify the running commit, health and release record.
- Keep project facts in short dated topic documents with sources; use issues for work. Record what was checked, decisions, unresolved questions and inaccessible sources. Follow the project's index, history, mirror and authorship conventions.
- Keep external communications, production permissions and sensitive data inside their explicit authorization. Project briefs define exceptions such as read-only design repos, live website branches or hardware operations.
- On a Rex terminal, give the tab a short task title at startup and update it for a new task. Give progress and blockers in plain language. Bring the user outcomes and product decisions rather than branch mechanics.

## Nightly and manual work

A nightly sweep and the live dispatcher share ownership checks. The sweep checks the default branches, runs repo tests and housekeeping, files findings, and hands scoped work to the same queue. Use full coverage periodically and incremental checks from the last verified commit in between. Checkpoint partial coverage and actual delivery. Independent work can proceed concurrently; respect the same repo policies, capacity and release gates. See [operations](operations.md) for audits, failure notification, backup checks and chat controls.
