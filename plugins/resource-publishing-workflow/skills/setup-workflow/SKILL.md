---
name: setup-workflow
description: Run first-time setup for the reusable resource publishing workflow, collect project configuration, and write normalized local config without storing secrets in tracked files.
---

# Setup Workflow

## Use this skill when

- the project has no config
- a user wants to re-run onboarding
- deploy and lead adapters need fresh settings

## Workflow

1. Check whether `config/project.config.json` exists.
2. Ask for project mode, site details, content source folders, publishing preferences, deploy target, and secrets.
3. Use `plugins/resource-publishing-workflow/references/setup-questions.md` to make sure the intake covers routing, content sources, deployment, git, and secret names.
4. Write tracked config through `scripts/setup/write_config.py` or the CLI bootstrap at `scripts/setup/bootstrap.py`.
5. Render `.env.example`.
6. Stop before any external action unless the user approves it.
