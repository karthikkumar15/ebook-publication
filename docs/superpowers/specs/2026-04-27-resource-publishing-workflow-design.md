# Reusable Resource Publishing Workflow Design

## Goal

Create a workflow-first monorepo that any Codex user can import and reuse to publish resource libraries such as ebooks and case studies without inheriting any client-specific branding, deployment settings, webhook URLs, local paths, or personal identifiers.

The repo should support two setup modes:

- create a new resource-enabled site from a generic starter template
- adapt an existing website repo in place

The same workflow should guide first-run setup, ingest source assets, generate deterministic metadata and public assets, validate the result, and optionally create a git repo and deploy when credentials are available.

## Success Criteria

- No hardcoded client names, personal names, domains, webhook URLs, local machine paths, or deployment IDs remain in the reusable repo.
- A new user can import the workflow into Codex and be prompted for all required setup inputs on first run.
- The workflow supports both `new-site` and `existing-site` modes from the same codebase.
- Secrets are never committed and are always supplied through local environment variables or secret prompts.
- Ebook and case-study publishing remain script-driven, traceable, and testable.
- AI-assisted ebook extraction is optional and gated by human review before publishable content is written.
- Deployment is adapter-based so the system can grow beyond a single provider while shipping Vercel support first.

## Non-Goals

- Shipping multiple full website templates in v1.
- Supporting every deployment provider in v1.
- Fully autonomous publishing without review gates.
- Building a generic CMS or hosted SaaS product.

## Primary Users

### Solo operator

Someone with PDFs, thumbnails, and a website who wants Codex to set up a reusable publishing flow with minimal manual wiring.

### Agency or services team

A team that wants to reuse the same workflow across multiple client sites while keeping client-specific data out of the shared repo.

### Existing site owner

Someone who already has a website and wants the workflow to add ebooks and case studies without replacing the rest of the stack.

## Top-Level Repo Shape

```text
resource-publishing-workflow/
├── plugins/
│   └── resource-publishing-workflow/
│       ├── .codex-plugin/plugin.json
│       ├── skills/
│       ├── scripts/
│       ├── assets/
│       └── references/
├── templates/
│   └── starter-site/
├── scripts/
│   ├── setup/
│   ├── ingest/
│   ├── generate/
│   ├── verify/
│   └── deploy/
├── examples/
│   ├── sample-config/
│   ├── sample-ebooks/
│   ├── sample-case-studies/
│   └── sample-thumbnails/
├── config/
│   ├── project.config.example.json
│   └── adapters.example.json
├── docs/
│   ├── import-and-setup.md
│   ├── starter-site.md
│   ├── existing-site-mode.md
│   └── extension-guides/
├── .env.example
├── README.md
└── package.json
```

## Architecture

The monorepo has two cooperating layers:

1. A Codex-importable plugin that owns workflow orchestration.
2. A generic starter implementation that provides reusable app patterns, generators, tests, and routes.

The plugin is the entry point. It determines whether setup has already happened, prompts for missing inputs, chooses the project mode, and then delegates to scripts and templates. The starter site exists as a reference implementation and scaffold source, not as the only supported target.

## Core Design Principles

### Configuration over hardcoding

Anything that can vary per user or project must come from setup answers, config files, or environment variables.

### Deterministic generation

Generated assets and metadata must be reproducible from source inputs plus stored configuration.

### Human-reviewed AI

When AI extraction is enabled, the workflow may propose titles, topics, and summaries, but it must stop for review before writing final publishable source data.

### Adapter boundaries

Deployment, lead capture, scaffolding, and integration logic should be provider-specific behind stable interfaces.

### Portable by default

The repo must remain safe to publish publicly, clone, fork, or import into another Codex environment without leaking project history or credentials.

## First-Run Setup Experience

On first run, the plugin checks for a project config file. If it does not exist, the workflow launches an intake sequence and persists the answers in normalized config files.

### Intake sections

1. Project mode
- `new-site`
- `existing-site`

2. Brand and site basics
- website name
- production URL
- logo and brand assets
- primary color system
- enabled resource types: ebooks, case studies, or both

3. Content sources
- ebook PDF folder
- optional thumbnail folder
- optional portrait/reference folder
- sample screenshots or design references
- whether AI extraction is enabled

4. Publishing behavior
- route patterns
- lead-form fields
- webhook or CRM destination
- download behavior
- SEO defaults

5. Git and deployment
- target repo path or request to create a new repo
- git remote details
- deployment provider
- optional provider-specific identifiers
- whether external actions should be automated

6. Secrets
- API keys
- webhook secrets
- deploy tokens
- other provider credentials

### Setup persistence

Non-secret values are written to:

- `config/project.config.json`
- `config/adapters.json`

Secrets are handled through:

- local `.env`
- generated `.env.example`
- provider-specific secret prompts where supported

No real secrets are written into tracked source files.

## Workflow Branches

### New-site mode

The workflow scaffolds a new site from `templates/starter-site`, applies the configured branding and routes, installs the publishing modules, and prepares the repo for content ingestion and deployment.

### Existing-site mode

The workflow inspects the target repo, identifies routing and data-extension points, and applies only the modules needed for resource publishing. This mode should prefer additive integration and avoid rewriting unrelated parts of the user’s site.

## Plugin Responsibilities

The plugin should own:

- first-run detection
- intake questions
- config validation
- dispatch to scaffold, ingest, generate, verify, and deploy stages
- review gates before AI acceptance or external actions
- helpful recovery instructions when a stage fails

The plugin should not own:

- project-specific content
- hardcoded provider credentials
- baked-in brand assets

## Starter Site Responsibilities

The starter site should provide:

- generic resources listing page
- ebook detail page
- case-study detail page
- typed content models
- deterministic asset generation hooks
- validation tests
- environment-driven lead form handling
- generic SEO metadata and JSON-LD patterns

All template copy, branding, images, domains, and payload destinations must be placeholder-only.

## Content Model Strategy

### Ebooks

Each ebook entry should support:

- slug
- title
- subtitle
- topics covered
- executive summary
- page count
- source PDF path
- public PDF path
- thumbnail/cover source metadata
- generated cover path
- generated OG image path
- related content references
- traceability metadata

### Case studies

Each case study entry should support:

- slug
- title
- category
- summary
- layout metadata
- portrait/reference asset identifiers
- icon set identifiers
- generated thumbnail path
- generated OG path
- traceability metadata

The exact runtime types can differ per implementation, but the reusable workflow should keep the pattern of typed source content plus generated `meta.json` beside public assets.

## AI-Assisted Extraction Design

AI extraction is optional and configurable per project.

### Extraction flow

1. Read source PDFs and candidate thumbnails.
2. Extract candidate title, page count, and raw text.
3. If AI extraction is enabled, propose:
- cleaned title
- 4 to 5 topics covered
- executive summary
4. Present proposed metadata for human review.
5. Only after approval, write the final typed source entry.

### Guardrails

- AI output must never silently overwrite approved content.
- Regeneration should preserve human-edited source content unless explicitly refreshed.
- The workflow should record whether a field originated from AI suggestion, manual entry, or imported metadata.

## Adapter System

The repo should define stable internal interfaces for provider-specific work.

### Scaffold adapters

- `new-site`
- `existing-site`

### Lead adapters

- generic webhook
- future CRM adapters

### Deploy adapters

- Vercel in v1
- future providers added later without changing core workflow shape

### Optional storage adapters

- local/public assets in v1
- future external file storage support if large binaries need off-repo hosting

Each adapter should accept normalized config and return structured results so the plugin can handle success, retry, and failure consistently.

## Verification Flow

Every publish cycle should support:

1. generation
2. focused validation tests
3. build verification
4. optional browser verification
5. confirmation gate before push or deploy

Minimum v1 verification requirements:

- source metadata schema validation
- generated asset existence checks
- route/render checks
- starter-site build success

## Security And Privacy Rules

- No personal identifying information in examples, templates, manifests, or docs.
- No secrets in git-tracked files.
- No provider-specific IDs committed as defaults.
- Sample assets must be safe to publish publicly.
- Generated config examples must use placeholders only.
- External actions such as repo creation, push, or deploy must require explicit confirmation.

## Repo Portability Rules

A user should be able to:

1. clone the repo and import the plugin into Codex, or
2. export the plugin/workflow into another Codex environment,

without editing source files by hand before first use.

That means:

- the plugin manifest must remain generic
- setup must be able to run from a blank state
- examples must be optional, not assumed inputs
- the starter template must not depend on any local machine path or private account

## Recommended Initial Implementation Sequence

1. Scaffold the workflow plugin and generic marketplace-ready metadata.
2. Create the normalized config schema and `.env.example`.
3. Extract the current reusable generator patterns into generic scripts.
4. Build the starter-site template with placeholder branding and routes.
5. Add the first-run setup flow and adapter interfaces.
6. Implement Vercel deploy adapter and generic webhook lead adapter.
7. Add sample inputs and docs.
8. Add verification coverage for setup, generation, and starter-site rendering.

## Risks And Mitigations

### Existing-site integration can be highly variable

Mitigation: keep existing-site mode additive, inspect-first, and conservative. Prefer a guided patch flow over aggressive automated rewrites.

### AI extraction can create low-quality or overconfident content

Mitigation: require human review before acceptance and keep provenance metadata.

### Large PDFs can make repo hosting unwieldy

Mitigation: keep storage pluggable, allow off-repo hosting later, and document Git LFS or alternate storage strategies.

### Provider lock-in can creep back in

Mitigation: enforce adapter boundaries and keep provider values out of shared defaults.

## Open Implementation Constraints

These are resolved enough to proceed into planning:

- primary deliverable: workflow-first monorepo
- project mode support: new site and existing site
- deployment model: adapter-based, ship Vercel first
- automation depth: full bootstrap when credentials are available, with confirmation gates
- AI extraction: optional, with review required when used

## Design Summary

This workflow should become a public-safe monorepo that packages:

- a Codex-importable publishing plugin
- a generic starter site
- reusable ingestion and generation scripts
- adapter-based verification and deployment

The setup experience should collect project inputs on first run, persist normalized configuration, and then drive a repeatable content-publishing pipeline without relying on any legacy project-specific values.
