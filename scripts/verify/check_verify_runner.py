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
