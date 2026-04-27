# Generation

## Inputs

- typed source data
- source asset folders
- normalized config

## Outputs

- public assets
- `meta.json`
- optional AI review artifacts

## Rules

- deterministic file paths
- no fuzzy runtime matching
- no secret dependencies for local generation
- example generators should be runnable against `examples/sample-config/content.manifest.json`
