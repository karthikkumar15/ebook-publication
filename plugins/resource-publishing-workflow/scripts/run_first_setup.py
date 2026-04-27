from pathlib import Path
import json


QUESTION_GROUPS = {
    "projectMode": [
        "Should this workflow scaffold a new site or adapt an existing repo?",
    ],
    "site": [
        "What is the website name?",
        "What is the production URL?",
        "What brand color or design direction should the starter use?",
    ],
    "contentSources": [
        "Where are the ebook PDFs stored?",
        "Where are optional thumbnails stored?",
        "Where are optional portrait or reference images stored?",
        "Where are sample page screenshots or design references stored?",
    ],
    "publishing": [
        "Which resource types should be enabled: ebooks, case studies, or both?",
        "What route patterns should ebook and case-study detail pages use?",
        "Should downloads open immediately or after submit?",
        "Should AI-assisted extraction be enabled with human review?",
    ],
    "integration": [
        "What repo should this workflow target?",
        "Should git repo creation or push steps be automated?",
        "Which deployment provider should be used?",
        "Which lead capture destination should be used?",
    ],
    "secrets": [
        "Which local secret names should be populated for LLM, deploy, and lead capture credentials?",
    ],
}


def setup_required() -> bool:
    return not Path("config/project.config.json").exists()


def setup_payload() -> dict:
    return {
        "status": "SETUP_REQUIRED" if setup_required() else "SETUP_COMPLETE",
        "bootstrapCommand": "python3 scripts/setup/bootstrap.py",
        "questionGroups": QUESTION_GROUPS,
    }


if __name__ == "__main__":
    print(json.dumps(setup_payload(), indent=2))
