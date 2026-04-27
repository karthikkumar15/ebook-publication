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
