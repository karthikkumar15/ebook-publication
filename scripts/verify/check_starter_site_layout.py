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
