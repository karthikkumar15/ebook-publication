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
