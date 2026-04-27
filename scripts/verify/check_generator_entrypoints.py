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
