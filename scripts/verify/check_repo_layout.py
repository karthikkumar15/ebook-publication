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
