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
