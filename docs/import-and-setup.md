# Import And Setup

## What this repo contains

This repo packages a reusable Codex workflow plugin, a generic starter-site template, adapter-based setup scripts, and verification helpers for resource publishing.

## How to import the plugin into Codex

Open the repo in Codex and point plugin discovery at `plugins/resource-publishing-workflow/`.

## How first-run setup works

Run the setup workflow skill in Codex or the CLI bootstrap script:

```bash
python3 scripts/setup/bootstrap.py
```

Both flows are intended to collect project inputs and write normalized local config files.

## Where secrets go

Real secrets stay in a local `.env` or provider-managed secret store. Only `.env.example` is tracked.
