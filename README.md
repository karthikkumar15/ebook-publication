# Resource Publishing Workflow

Reusable Codex workflow for setting up and publishing ebooks and case studies into a website without hardcoded client configuration.

## What this repo gives you

- a Codex-importable plugin under `plugins/resource-publishing-workflow/`
- a generic starter-site template under `templates/starter-site/`
- reusable setup, ingestion, generation, verification, and deploy script entrypoints
- safe config examples with no client-specific values

## First run

In Codex, use the `setup-workflow` skill from the plugin to walk through onboarding.

Outside Codex, you can bootstrap local config with:

```bash
python3 scripts/setup/bootstrap.py
```

That writes:

- `config/project.config.json`
- `config/project.meta.json`
- `config/adapters.json`
- refreshed `.env.example`

## Verification

Run:

```bash
npm run verify:all
```
