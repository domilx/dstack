# T3 project workflow

A personal agent skill for running GitHub work in T3 Code. Install it once per T3 environment to use it from any project on that environment.

From this checkout, copy the skill to each provider you use. The commands assume the destination skill does not already exist. To update an installed copy, pull this repo and replace that copy with the new version.

```sh
mkdir -p ~/.agents/skills ~/.claude/skills
cp -R skills/t3-project-workflow ~/.agents/skills/
cp -R skills/t3-project-workflow ~/.claude/skills/
```

Start a fresh T3 session and select `t3-project-workflow` from the skill picker. Try “Use this skill to set up the workflow for this project.” To apply it to a single task, ask “Use this skill to take this issue through review and PR.”

The optional operations guide covers project-specific audit schedules, health checks, and chat alerts. Installation alone adds the skill to the provider.
