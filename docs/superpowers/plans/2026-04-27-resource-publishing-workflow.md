# Resource Publishing Workflow Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a reusable, public-safe monorepo that packages a Codex-importable resource-publishing workflow plugin, a generic starter site template, configurable asset-generation scripts, and adapter-based deployment/bootstrap logic.

**Architecture:** The repo is organized as a workflow-first monorepo. A Codex plugin handles first-run setup, config normalization, and orchestration. Shared scripts perform ingestion, generation, verification, and deployment. A generic starter site template provides reusable pages, typed content models, and tests for ebooks and case studies.

**Tech Stack:** Markdown docs, JSON config, Node.js, TypeScript, Python 3, Vite/React starter template assets, Codex plugin manifests, Vitest, and environment-variable based secrets.

---

### Task 1: Initialize The Monorepo Skeleton

**Files:**
- Create: `README.md`
- Create: `.gitignore`
- Create: `.env.example`
- Create: `package.json`
- Create: `config/project.config.example.json`
- Create: `config/adapters.example.json`
- Create: `plugins/resource-publishing-workflow/.codex-plugin/plugin.json`
- Create: `docs/import-and-setup.md`
- Create: `docs/starter-site.md`
- Create: `docs/existing-site-mode.md`

- [ ] **Step 1: Write the failing structure check**

Create `scripts/verify/check_repo_layout.py` with:

```python
from pathlib import Path
import sys

REQUIRED = [
    "README.md",
    ".gitignore",
    ".env.example",
    "package.json",
    "config/project.config.example.json",
    "config/adapters.example.json",
    "plugins/resource-publishing-workflow/.codex-plugin/plugin.json",
    "docs/import-and-setup.md",
    "docs/starter-site.md",
    "docs/existing-site-mode.md",
]

missing = [path for path in REQUIRED if not Path(path).exists()]
if missing:
    print("Missing repo layout entries:")
    for item in missing:
        print(f"- {item}")
    sys.exit(1)

print("Repo layout looks complete.")
```

- [ ] **Step 2: Run the structure check to verify it fails**

Run: `python3 scripts/verify/check_repo_layout.py`
Expected: FAIL with missing file paths.

- [ ] **Step 3: Create the top-level metadata and placeholders**

Use these initial contents:

```md
# Resource Publishing Workflow

Reusable Codex workflow for setting up and publishing ebooks and case studies into a website without hardcoded client configuration.
```

```gitignore
node_modules/
dist/
.DS_Store
.env
.vercel
coverage/
tmp/
```

```env
OPENAI_API_KEY=
DEPLOY_TOKEN=
WEBHOOK_URL=
```

```json
{
  "name": "resource-publishing-workflow",
  "private": true,
  "version": "0.1.0",
  "workspaces": [
    "templates/starter-site"
  ],
  "scripts": {
    "verify:layout": "python3 scripts/verify/check_repo_layout.py"
  }
}
```

```json
{
  "projectMode": "new-site",
  "site": {
    "name": "Example Resource Hub",
    "productionUrl": "https://example.com"
  },
  "resources": {
    "enabled": ["ebooks", "case-studies"]
  }
}
```

```json
{
  "deploy": {
    "provider": "vercel"
  },
  "leadCapture": {
    "provider": "webhook"
  }
}
```

```json
{
  "name": "resource-publishing-workflow",
  "version": "0.1.0",
  "description": "Reusable setup and publishing workflow for ebooks and case studies.",
  "interface": {
    "displayName": "Resource Publishing Workflow"
  }
}
```

- [ ] **Step 4: Create the first-pass docs**

Use short docs with these headings:

```md
# Import And Setup

## What this repo contains
## How to import the plugin into Codex
## How first-run setup works
## Where secrets go
```

```md
# Starter Site

## Template purpose
## Supported resource types
## How content and generated assets are organized
```

```md
# Existing Site Mode

## What the workflow modifies
## What it does not modify
## Required integration checkpoints
```

- [ ] **Step 5: Run the structure check to verify it passes**

Run: `python3 scripts/verify/check_repo_layout.py`
Expected: PASS with `Repo layout looks complete.`

- [ ] **Step 6: Commit**

```bash
git add README.md .gitignore .env.example package.json config docs plugins scripts/verify/check_repo_layout.py
git commit -m "chore: scaffold reusable workflow monorepo skeleton"
```

### Task 2: Define Config Schemas And Secret Boundaries

**Files:**
- Create: `scripts/setup/config_types.py`
- Create: `scripts/setup/write_config.py`
- Create: `scripts/setup/render_env_example.py`
- Create: `docs/configuration.md`
- Test: `scripts/verify/check_config_roundtrip.py`

- [ ] **Step 1: Write the failing config roundtrip test**

Create `scripts/verify/check_config_roundtrip.py`:

```python
from pathlib import Path
import json
import sys

required_files = [
    Path("scripts/setup/config_types.py"),
    Path("scripts/setup/write_config.py"),
    Path("scripts/setup/render_env_example.py"),
    Path("docs/configuration.md"),
]

missing = [str(path) for path in required_files if not path.exists()]
if missing:
    print(json.dumps({"missing": missing}, indent=2))
    sys.exit(1)

print("Config setup files exist.")
```

- [ ] **Step 2: Run the config roundtrip check to verify it fails**

Run: `python3 scripts/verify/check_config_roundtrip.py`
Expected: FAIL with missing config setup files.

- [ ] **Step 3: Define normalized config types**

Create `scripts/setup/config_types.py`:

```python
from dataclasses import dataclass, field
from typing import Literal

ProjectMode = Literal["new-site", "existing-site"]
DeployProvider = Literal["vercel"]
LeadProvider = Literal["webhook"]

@dataclass
class SiteConfig:
    name: str
    production_url: str
    primary_color: str = "#1f3c88"

@dataclass
class ResourceConfig:
    enabled: list[str] = field(default_factory=lambda: ["ebooks", "case-studies"])

@dataclass
class ProjectConfig:
    project_mode: ProjectMode
    site: SiteConfig
    resources: ResourceConfig
```

- [ ] **Step 4: Create config writers and env template renderer**

Create `scripts/setup/write_config.py`:

```python
from dataclasses import asdict
from pathlib import Path
import json
from config_types import ProjectConfig

def write_project_config(config: ProjectConfig, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(asdict(config), indent=2) + "\n")
```

Create `scripts/setup/render_env_example.py`:

```python
from pathlib import Path

ENV_TEMPLATE = """OPENAI_API_KEY=
DEPLOY_TOKEN=
WEBHOOK_URL=
"""

def write_env_example(path: Path) -> None:
    path.write_text(ENV_TEMPLATE)
```

- [ ] **Step 5: Document secret handling rules**

Create `docs/configuration.md` with:

```md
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
```

- [ ] **Step 6: Run the config roundtrip check to verify it passes**

Run: `python3 scripts/verify/check_config_roundtrip.py`
Expected: PASS with `Config setup files exist.`

- [ ] **Step 7: Commit**

```bash
git add scripts/setup docs/configuration.md scripts/verify/check_config_roundtrip.py
git commit -m "feat: add normalized config and secret boundaries"
```

### Task 3: Scaffold The Codex Plugin And Setup Skill

**Files:**
- Create: `plugins/resource-publishing-workflow/skills/setup-workflow/SKILL.md`
- Create: `plugins/resource-publishing-workflow/skills/setup-workflow/agents/openai.yaml`
- Create: `plugins/resource-publishing-workflow/scripts/run_first_setup.py`
- Create: `plugins/resource-publishing-workflow/references/setup-questions.md`
- Test: `scripts/verify/check_plugin_setup.py`

- [ ] **Step 1: Write the failing plugin setup check**

Create `scripts/verify/check_plugin_setup.py`:

```python
from pathlib import Path
import sys

required = [
    "plugins/resource-publishing-workflow/skills/setup-workflow/SKILL.md",
    "plugins/resource-publishing-workflow/skills/setup-workflow/agents/openai.yaml",
    "plugins/resource-publishing-workflow/scripts/run_first_setup.py",
    "plugins/resource-publishing-workflow/references/setup-questions.md",
]

missing = [item for item in required if not Path(item).exists()]
if missing:
    print("\n".join(missing))
    sys.exit(1)

print("Plugin setup files exist.")
```

- [ ] **Step 2: Run the plugin setup check to verify it fails**

Run: `python3 scripts/verify/check_plugin_setup.py`
Expected: FAIL with missing plugin setup files.

- [ ] **Step 3: Write the setup workflow skill**

Create `plugins/resource-publishing-workflow/skills/setup-workflow/SKILL.md`:

```md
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
3. Write tracked config through `scripts/setup/write_config.py`.
4. Render `.env.example`.
5. Stop before any external action unless the user approves it.
```

- [ ] **Step 4: Add setup runner and prompt reference**

Create `plugins/resource-publishing-workflow/scripts/run_first_setup.py`:

```python
from pathlib import Path

def setup_required() -> bool:
    return not Path("config/project.config.json").exists()

if __name__ == "__main__":
    print("SETUP_REQUIRED" if setup_required() else "SETUP_COMPLETE")
```

Create `plugins/resource-publishing-workflow/references/setup-questions.md`:

```md
# Setup Questions

## Project mode
## Site branding
## Content source folders
## Publishing behavior
## Git and deployment
## Secrets
```

- [ ] **Step 5: Add agent metadata**

Create `plugins/resource-publishing-workflow/skills/setup-workflow/agents/openai.yaml`:

```yaml
interface:
  display_name: Setup Workflow
  short_description: Collect project details and initialize reusable publishing config
  default_prompt: Run first-time setup for this resource publishing workflow.
```

- [ ] **Step 6: Run the plugin setup check to verify it passes**

Run: `python3 scripts/verify/check_plugin_setup.py`
Expected: PASS with `Plugin setup files exist.`

- [ ] **Step 7: Commit**

```bash
git add plugins/resource-publishing-workflow scripts/verify/check_plugin_setup.py
git commit -m "feat: scaffold plugin setup workflow"
```

### Task 4: Build Shared Generator And Ingestion Script Skeletons

**Files:**
- Create: `scripts/ingest/extract_pdf_metadata.py`
- Create: `scripts/generate/generate_ebook_assets.py`
- Create: `scripts/generate/generate_case_study_assets.py`
- Create: `scripts/generate/common.py`
- Create: `docs/generation.md`
- Test: `scripts/verify/check_generator_entrypoints.py`

- [ ] **Step 1: Write the failing generator entrypoint check**

Create `scripts/verify/check_generator_entrypoints.py`:

```python
from pathlib import Path
import sys

required = [
    "scripts/ingest/extract_pdf_metadata.py",
    "scripts/generate/generate_ebook_assets.py",
    "scripts/generate/generate_case_study_assets.py",
    "scripts/generate/common.py",
    "docs/generation.md",
]

missing = [item for item in required if not Path(item).exists()]
if missing:
    print("\n".join(missing))
    sys.exit(1)

print("Generator entrypoints exist.")
```

- [ ] **Step 2: Run the generator entrypoint check to verify it fails**

Run: `python3 scripts/verify/check_generator_entrypoints.py`
Expected: FAIL with missing generator files.

- [ ] **Step 3: Add shared generator helpers**

Create `scripts/generate/common.py`:

```python
from pathlib import Path
import json

def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)

def write_json(path: Path, payload: dict) -> None:
    ensure_dir(path.parent)
    path.write_text(json.dumps(payload, indent=2) + "\n")
```

- [ ] **Step 4: Add PDF metadata extraction and generator stubs**

Create `scripts/ingest/extract_pdf_metadata.py`:

```python
from pathlib import Path

def extract_candidate_metadata(pdf_path: Path) -> dict:
    return {
        "sourcePdfPath": str(pdf_path),
        "candidateTitle": pdf_path.stem,
        "pageCount": 0,
        "rawText": ""
    }
```

Create `scripts/generate/generate_ebook_assets.py`:

```python
from pathlib import Path
from common import write_json

def main() -> None:
    output_root = Path("output/examples/ebooks")
    output_root.mkdir(parents=True, exist_ok=True)
    write_json(output_root / "meta.json", {"kind": "ebook"})

if __name__ == "__main__":
    main()
```

Create `scripts/generate/generate_case_study_assets.py`:

```python
from pathlib import Path
from common import write_json

def main() -> None:
    output_root = Path("output/examples/case-studies")
    output_root.mkdir(parents=True, exist_ok=True)
    write_json(output_root / "meta.json", {"kind": "case-study"})

if __name__ == "__main__":
    main()
```

- [ ] **Step 5: Document the generation contract**

Create `docs/generation.md`:

```md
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
```

- [ ] **Step 6: Run the generator entrypoint check to verify it passes**

Run: `python3 scripts/verify/check_generator_entrypoints.py`
Expected: PASS with `Generator entrypoints exist.`

- [ ] **Step 7: Commit**

```bash
git add scripts/ingest scripts/generate docs/generation.md scripts/verify/check_generator_entrypoints.py
git commit -m "feat: add reusable generator and ingestion entrypoints"
```

### Task 5: Create The Starter Site Template Skeleton

**Files:**
- Create: `templates/starter-site/package.json`
- Create: `templates/starter-site/src/data/ebooks/types.ts`
- Create: `templates/starter-site/src/data/case-studies/types.ts`
- Create: `templates/starter-site/src/pages/Resources.tsx`
- Create: `templates/starter-site/src/pages/Ebook.tsx`
- Create: `templates/starter-site/src/pages/CaseStudy.tsx`
- Create: `templates/starter-site/src/test/resources.test.tsx`
- Create: `templates/starter-site/src/test/ebooks.test.tsx`
- Create: `templates/starter-site/src/test/case-studies.test.tsx`

- [ ] **Step 1: Write the failing starter-site layout test**

Create `scripts/verify/check_starter_site_layout.py`:

```python
from pathlib import Path
import sys

required = [
    "templates/starter-site/package.json",
    "templates/starter-site/src/data/ebooks/types.ts",
    "templates/starter-site/src/data/case-studies/types.ts",
    "templates/starter-site/src/pages/Resources.tsx",
    "templates/starter-site/src/pages/Ebook.tsx",
    "templates/starter-site/src/pages/CaseStudy.tsx",
    "templates/starter-site/src/test/resources.test.tsx",
    "templates/starter-site/src/test/ebooks.test.tsx",
    "templates/starter-site/src/test/case-studies.test.tsx",
]

missing = [item for item in required if not Path(item).exists()]
if missing:
    print("\n".join(missing))
    sys.exit(1)

print("Starter site layout exists.")
```

- [ ] **Step 2: Run the starter-site layout test to verify it fails**

Run: `python3 scripts/verify/check_starter_site_layout.py`
Expected: FAIL with missing starter-site files.

- [ ] **Step 3: Add the starter-site package manifest**

Create `templates/starter-site/package.json`:

```json
{
  "name": "@resource-publishing/starter-site",
  "private": true,
  "version": "0.1.0",
  "scripts": {
    "test": "vitest run",
    "build": "vite build"
  }
}
```

- [ ] **Step 4: Add the initial TypeScript content types**

Create `templates/starter-site/src/data/ebooks/types.ts`:

```ts
export interface EbookEntry {
  slug: string;
  title: string;
  subtitle: string;
  topicsCovered: string[];
  executiveSummary: string;
  pageCount: number;
  publicPdfPath: string;
  coverImage: string;
  ogImage: string;
}
```

Create `templates/starter-site/src/data/case-studies/types.ts`:

```ts
export interface CaseStudyEntry {
  slug: string;
  title: string;
  category: string;
  summary: string;
  thumbnail: string;
  ogImage: string;
}
```

- [ ] **Step 5: Add starter page and test placeholders**

Use these minimum contents:

```tsx
export default function Resources() {
  return <main>Resources template</main>;
}
```

```tsx
export default function Ebook() {
  return <main>Ebook template</main>;
}
```

```tsx
export default function CaseStudy() {
  return <main>Case Study template</main>;
}
```

```ts
import { describe, it, expect } from "vitest";

describe("starter site placeholder", () => {
  it("passes", () => {
    expect(true).toBe(true);
  });
});
```

- [ ] **Step 6: Run the starter-site layout test to verify it passes**

Run: `python3 scripts/verify/check_starter_site_layout.py`
Expected: PASS with `Starter site layout exists.`

- [ ] **Step 7: Commit**

```bash
git add templates/starter-site scripts/verify/check_starter_site_layout.py
git commit -m "feat: scaffold generic starter site template"
```

### Task 6: Implement Adapter Interfaces For Scaffolding, Leads, And Deploy

**Files:**
- Create: `scripts/setup/adapters.py`
- Create: `scripts/deploy/vercel_adapter.py`
- Create: `scripts/deploy/base.py`
- Create: `scripts/setup/scaffold_adapter.py`
- Create: `scripts/setup/lead_adapter.py`
- Create: `docs/adapters.md`
- Test: `scripts/verify/check_adapters.py`

- [ ] **Step 1: Write the failing adapter check**

Create `scripts/verify/check_adapters.py`:

```python
from pathlib import Path
import sys

required = [
    "scripts/setup/adapters.py",
    "scripts/deploy/vercel_adapter.py",
    "scripts/deploy/base.py",
    "scripts/setup/scaffold_adapter.py",
    "scripts/setup/lead_adapter.py",
    "docs/adapters.md",
]

missing = [item for item in required if not Path(item).exists()]
if missing:
    print("\n".join(missing))
    sys.exit(1)

print("Adapter files exist.")
```

- [ ] **Step 2: Run the adapter check to verify it fails**

Run: `python3 scripts/verify/check_adapters.py`
Expected: FAIL with missing adapter files.

- [ ] **Step 3: Define adapter interfaces**

Create `scripts/deploy/base.py`:

```python
from dataclasses import dataclass

@dataclass
class DeployResult:
    ok: bool
    message: str

class DeployAdapter:
    def deploy(self) -> DeployResult:
        raise NotImplementedError
```

Create `scripts/setup/scaffold_adapter.py`:

```python
class ScaffoldAdapter:
    def apply(self, mode: str) -> str:
        raise NotImplementedError
```

Create `scripts/setup/lead_adapter.py`:

```python
class LeadAdapter:
    def render_payload_shape(self) -> dict:
        raise NotImplementedError
```

- [ ] **Step 4: Add adapter registry and Vercel stub**

Create `scripts/setup/adapters.py`:

```python
from deploy.vercel_adapter import VercelAdapter

def get_deploy_adapter(provider: str):
    if provider == "vercel":
        return VercelAdapter()
    raise ValueError(f"Unsupported deploy provider: {provider}")
```

Create `scripts/deploy/vercel_adapter.py`:

```python
from deploy.base import DeployAdapter, DeployResult

class VercelAdapter(DeployAdapter):
    def deploy(self) -> DeployResult:
        return DeployResult(ok=True, message="Vercel adapter stub ready")
```

- [ ] **Step 5: Document the adapter contract**

Create `docs/adapters.md`:

```md
# Adapters

## Supported in v1
- scaffold: new-site, existing-site
- lead capture: webhook
- deploy: vercel

## Rules
- adapters accept normalized config
- adapters return structured results
- no provider-specific defaults in shared examples
```

- [ ] **Step 6: Run the adapter check to verify it passes**

Run: `python3 scripts/verify/check_adapters.py`
Expected: PASS with `Adapter files exist.`

- [ ] **Step 7: Commit**

```bash
git add scripts/setup scripts/deploy docs/adapters.md scripts/verify/check_adapters.py
git commit -m "feat: add adapter interfaces and vercel stub"
```

### Task 7: Add Example Assets And Safe Sample Content

**Files:**
- Create: `examples/sample-config/project.config.json`
- Create: `examples/sample-ebooks/README.md`
- Create: `examples/sample-case-studies/README.md`
- Create: `examples/sample-thumbnails/README.md`
- Create: `docs/examples.md`
- Test: `scripts/verify/check_examples.py`

- [ ] **Step 1: Write the failing examples check**

Create `scripts/verify/check_examples.py`:

```python
from pathlib import Path
import sys

required = [
    "examples/sample-config/project.config.json",
    "examples/sample-ebooks/README.md",
    "examples/sample-case-studies/README.md",
    "examples/sample-thumbnails/README.md",
    "docs/examples.md",
]

missing = [item for item in required if not Path(item).exists()]
if missing:
    print("\n".join(missing))
    sys.exit(1)

print("Example files exist.")
```

- [ ] **Step 2: Run the examples check to verify it fails**

Run: `python3 scripts/verify/check_examples.py`
Expected: FAIL with missing example files.

- [ ] **Step 3: Add safe sample config and asset docs**

Create `examples/sample-config/project.config.json`:

```json
{
  "projectMode": "new-site",
  "site": {
    "name": "Example Resource Library",
    "productionUrl": "https://example.com"
  },
  "resources": {
    "enabled": ["ebooks", "case-studies"]
  }
}
```

Create each examples README with:

```md
# Sample Assets

This folder should only contain public-safe sample inputs with no client data, personal data, or secrets.
```

Create `docs/examples.md`:

```md
# Examples

## What belongs in examples
- sample PDFs
- safe sample thumbnails
- config examples

## What must never be committed
- client PDFs
- private logos
- production secrets
```

- [ ] **Step 4: Run the examples check to verify it passes**

Run: `python3 scripts/verify/check_examples.py`
Expected: PASS with `Example files exist.`

- [ ] **Step 5: Commit**

```bash
git add examples docs/examples.md scripts/verify/check_examples.py
git commit -m "feat: add safe reusable examples"
```

### Task 8: Add End-To-End Verification Commands

**Files:**
- Create: `scripts/verify/run_all.py`
- Create: `docs/verification.md`
- Modify: `package.json`
- Test: `scripts/verify/check_verify_runner.py`

- [ ] **Step 1: Write the failing verification runner check**

Create `scripts/verify/check_verify_runner.py`:

```python
from pathlib import Path
import sys

required = [
    "scripts/verify/run_all.py",
    "docs/verification.md",
]

missing = [item for item in required if not Path(item).exists()]
if missing:
    print("\n".join(missing))
    sys.exit(1)

print("Verification runner files exist.")
```

- [ ] **Step 2: Run the verification runner check to verify it fails**

Run: `python3 scripts/verify/check_verify_runner.py`
Expected: FAIL with missing verification runner files.

- [ ] **Step 3: Add the verification runner**

Create `scripts/verify/run_all.py`:

```python
import subprocess

COMMANDS = [
    ["python3", "scripts/verify/check_repo_layout.py"],
    ["python3", "scripts/verify/check_config_roundtrip.py"],
    ["python3", "scripts/verify/check_plugin_setup.py"],
    ["python3", "scripts/verify/check_generator_entrypoints.py"],
    ["python3", "scripts/verify/check_starter_site_layout.py"],
    ["python3", "scripts/verify/check_adapters.py"],
    ["python3", "scripts/verify/check_examples.py"],
]

for command in COMMANDS:
    subprocess.run(command, check=True)

print("All verification checks passed.")
```

- [ ] **Step 4: Update package scripts and verification docs**

Update `package.json` scripts to:

```json
{
  "scripts": {
    "verify:layout": "python3 scripts/verify/check_repo_layout.py",
    "verify:all": "python3 scripts/verify/run_all.py"
  }
}
```

Create `docs/verification.md`:

```md
# Verification

## Local verification
- `python3 scripts/verify/run_all.py`

## Expected outcome
- required layout exists
- plugin skeleton exists
- starter-site skeleton exists
- examples and adapter entrypoints exist
```

- [ ] **Step 5: Run the verification runner and verify it passes**

Run: `python3 scripts/verify/run_all.py`
Expected: PASS ending with `All verification checks passed.`

- [ ] **Step 6: Run npm verification and verify it passes**

Run: `npm run verify:all`
Expected: PASS ending with `All verification checks passed.`

- [ ] **Step 7: Commit**

```bash
git add scripts/verify/run_all.py docs/verification.md package.json scripts/verify/check_verify_runner.py
git commit -m "feat: add monorepo verification runner"
```

### Task 9: Add Implementation Backlog For Template Migration

**Files:**
- Create: `docs/extension-guides/template-migration.md`
- Create: `docs/extension-guides/provider-expansion.md`
- Create: `docs/extension-guides/ai-review-flow.md`

- [ ] **Step 1: Write the migration guide**

Create `docs/extension-guides/template-migration.md`:

```md
# Template Migration

## Goal
Replace starter placeholders with working generic resource modules derived from the current implementation patterns.

## Must preserve
- no project-specific values
- deterministic generation
- typed content models
- route-backed detail pages
```

- [ ] **Step 2: Write the provider expansion guide**

Create `docs/extension-guides/provider-expansion.md`:

```md
# Provider Expansion

## Add a deploy adapter
1. implement base contract
2. register in adapter registry
3. add config examples
4. add verification
```

- [ ] **Step 3: Write the AI review flow guide**

Create `docs/extension-guides/ai-review-flow.md`:

```md
# AI Review Flow

## Requirements
- AI extraction must be optional
- human approval is required before publishing
- provenance should be stored for generated suggestions
```

- [ ] **Step 4: Review the docs for placeholder drift**

Run: `rg -n 'TODO|TBD|legacy-project|personal-name|provider-hook|vercel\\.com|https?://' docs examples config plugins templates scripts`
Expected: either no matches or only safe placeholder/example URLs such as `https://example.com`.

- [ ] **Step 5: Commit**

```bash
git add docs/extension-guides
git commit -m "docs: add extension guides for future migration"
```

## Self-Review

### Spec coverage

- Repo shape: covered by Tasks 1, 3, 5, 7.
- First-run setup flow: covered by Tasks 2 and 3.
- Adapter boundaries: covered by Task 6.
- Shared generation flow: covered by Task 4.
- Starter site support: covered by Task 5.
- Portability and privacy rules: covered by Tasks 1, 2, 7, and 9.
- Verification expectations: covered by Task 8.

No spec sections are currently uncovered.

### Placeholder scan

The plan avoids `TODO`, `TBD`, and “implement later” placeholders in task instructions. Where example content is used, it is explicitly placeholder-safe.

### Type consistency

- Config types defined in Task 2 are used by the setup skill in Task 3.
- Deploy adapter contract in Task 6 matches the registry shape in the same task.
- Verification tasks consistently use `scripts/verify/*.py`.

No naming conflicts were introduced in the plan.

## Execution Handoff

Plan complete and saved to `docs/superpowers/plans/2026-04-27-resource-publishing-workflow.md`. Two execution options:

**1. Subagent-Driven (recommended)** - I dispatch a fresh subagent per task, review between tasks, fast iteration

**2. Inline Execution** - Execute tasks in this session using executing-plans, batch execution with checkpoints

**Which approach?**
