from pathlib import Path

ENV_TEMPLATE = """OPENAI_API_KEY=
DEPLOY_TOKEN=
WEBHOOK_URL=
"""


def write_env_example(path: Path) -> None:
    path.write_text(ENV_TEMPLATE)
