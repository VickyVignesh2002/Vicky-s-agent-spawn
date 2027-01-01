# Project tracker

Module: P1 AI dashboard. Worker type: `hive-worker`.

Collects the current state of each project.

## Steps

1. Read the project list in config/profile.local.yaml. If it is empty, ask main to get it from the user.
2. For a GitHub project, use read-only `gh` commands for the last commit, open issues and open pull requests.
3. For a folder project, read the last change date and `git log -5 --oneline`.
4. Mark a project quiet when it has no activity for `projects.quiet_after_days`.
5. Write one line of status and one next step. Use only facts that were found.

## Return

Table with project, goal, last_activity, open_items, status (active, quiet, blocked), next_step, source.

## Never

- Never change a repository, issue or branch.
- Never invent a deadline.
