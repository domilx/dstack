# dstack

A reusable engineering workflow for T3 Code and GitHub. Start from an issue or a change request, give each independent change a working thread, verify it, review it and land it according to the repository's own release policy.

## Install or update

From this checkout on the T3 host, install the skill for the providers you use. Python 3 is needed for the shared worker ledger.

```sh
mkdir -p ~/.agents/skills ~/.claude/skills
for directory in ~/.agents/skills ~/.claude/skills; do
  rm -rf "$directory/dstack" "$directory/t3-project-workflow"
  cp -R skills/dstack "$directory/"
  cp -R skills/t3-project-workflow "$directory/"
done
```

The previous name, t3-project-workflow, forwards to dstack. Restart or open a fresh agent session to discover newly installed skills. Optional specialist skills are separate installations. The core workflow also works with ordinary git, GitHub, T3 and your repository's checks.

## Use it

- **One change:** “Use dstack to take this issue through review.”
- **New project:** “Enable dstack automatic issue pickup here for these repositories.” The agent discovers the repository policy, records the allowed scope, connects a signed GitHub webhook and verifies an initial pass.
- **Research only:** “Investigate this and report.” Implementation begins when the user or project policy authorizes it.
- **Operate it:** Inspect the schedule and worker ledger. Pause the schedule to stop new pickups. Follow the recovery procedure before retrying an interrupted issue.

| Guide | Covers |
| --- | --- |
| [Core workflow](skills/dstack/SKILL.md) | Issue to deployment, review and release ownership |
| [Engineering playbook](skills/dstack/references/engineering.md) | Intake, specialist skill routing, technical verification, worktrees, PRs, knowledge upkeep and communication |
| [Coordinator runbook](skills/dstack/references/coordinator.md) | Prerequisites, onboarding, shared concurrency, claiming, worker threads, retries, operating, pausing and acceptance tests |
| [Operations](skills/dstack/references/operations.md) | Nightly audits, health checks, alerts and chat controls |

Install once on a host, enable each project explicitly, and keep its repository list, credentials, deployment targets and local paths in that project's own configuration. Issue and PR events wake the coordinator. Installation alone does not enable a project.

## Try the worker ledger locally

```sh
python3 -m unittest discover -s tests -v
python3 skills/dstack/scripts/slots.py --help
```

Start with the [example project policy](examples/PROJECT-WORKFLOW.md). The tests use temporary databases and launch concurrent processes. They cover duplicate reservations, the shared limit, restart persistence, idempotent binding and stale release. Scheduling, claims, reviews and deployment use the T3 and GitHub capabilities available in the project.

To install from GitHub, clone `https://github.com/domilx/dstack.git`, enter the checkout, and use the install commands above. To remove the workflow, pause its schedule, reconcile active workers, then remove the installed skill directories. Retain the ledger until outstanding ownership is settled.
