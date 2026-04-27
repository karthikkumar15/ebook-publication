# Configuration

## Tracked config

- `config/project.config.json`
- `config/adapters.json`

## Untracked secrets

- `.env`
- provider dashboards or local secret stores

## Rules

- Never commit real secrets
- Keep provider IDs out of examples
- Regenerate `.env.example` from setup scripts
