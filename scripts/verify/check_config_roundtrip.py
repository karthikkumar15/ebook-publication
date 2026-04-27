from pathlib import Path
import json
import sys

required_files = [
    Path("scripts/setup/config_types.py"),
    Path("scripts/setup/bootstrap.py"),
    Path("scripts/setup/write_config.py"),
    Path("scripts/setup/render_env_example.py"),
    Path("docs/configuration.md"),
]

missing = [str(path) for path in required_files if not path.exists()]
if missing:
    print(json.dumps({"missing": missing}, indent=2))
    sys.exit(1)

print("Config setup files exist.")
