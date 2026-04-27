from pathlib import Path

ENV_TEMPLATE = """LLM_API_KEY=
DEPLOY_TOKEN=
LEAD_CAPTURE_SECRET=
"""


def write_env_example(path: Path) -> None:
    path.write_text(ENV_TEMPLATE)
