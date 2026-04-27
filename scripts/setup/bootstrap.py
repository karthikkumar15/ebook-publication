from pathlib import Path

from config_types import ProjectConfig, ResourceConfig, SiteConfig
from render_env_example import write_env_example
from write_config import write_json_file, write_project_config


def ask(prompt: str, default: str = "") -> str:
    suffix = f" [{default}]" if default else ""
    value = input(f"{prompt}{suffix}: ").strip()
    return value or default


def ask_yes_no(prompt: str, default: bool = True) -> bool:
    default_label = "y" if default else "n"
    value = ask(prompt, default_label).lower()
    return value in {"y", "yes"}


def collect_enabled_resources() -> list[str]:
    include_ebooks = ask_yes_no("Enable ebooks?", True)
    include_case_studies = ask_yes_no("Enable case studies?", True)

    enabled: list[str] = []
    if include_ebooks:
        enabled.append("ebooks")
    if include_case_studies:
        enabled.append("case-studies")

    return enabled or ["ebooks"]


def collect_project_config() -> ProjectConfig:
    project_mode = ask("Project mode", "new-site")
    site_name = ask("Website name", "Example Resource Hub")
    production_url = ask("Production URL", "https://example.com")
    primary_color = ask("Primary brand color", "#1f3c88")

    return ProjectConfig(
        project_mode=project_mode,  # type: ignore[arg-type]
        site=SiteConfig(
            name=site_name,
            production_url=production_url,
            primary_color=primary_color,
        ),
        resources=ResourceConfig(enabled=collect_enabled_resources()),
    )


def collect_project_metadata() -> dict:
    return {
        "contentSources": {
            "ebookPdfFolder": ask("Ebook PDF folder", "./content/ebooks"),
            "thumbnailFolder": ask("Thumbnail folder", "./content/thumbnails"),
            "portraitFolder": ask("Portrait/reference folder", "./content/portraits"),
            "designReferenceFolder": ask(
                "Design reference folder",
                "./content/design-references",
            ),
        },
        "publishing": {
            "ebookRoutePattern": ask("Ebook route pattern", "/resources/ebooks/:slug"),
            "caseStudyRoutePattern": ask(
                "Case study route pattern",
                "/resources/case-studies/:slug",
            ),
            "downloadBehavior": ask("Download behavior", "open-immediately"),
            "aiExtractionEnabled": ask_yes_no("Enable AI-assisted extraction?", True),
        },
        "git": {
            "targetRepoPath": ask("Target repo path", "."),
            "createNewRepo": ask_yes_no("Create a new git repo automatically?", False),
        },
    }


def collect_adapter_config() -> dict:
    deploy_provider = ask("Deploy provider", "vercel")
    deploy_destination = ask("Deploy destination", "production")
    lead_provider = ask("Lead capture provider", "webhook")

    return {
        "deploy": {
            "provider": deploy_provider,
            "destination": deploy_destination,
        },
        "leadCapture": {
            "provider": lead_provider,
            "formFields": [
                "fullName",
                "workEmail",
                "phoneNumber",
                "company",
            ],
        },
    }


def main() -> None:
    root = Path.cwd()
    project_config = collect_project_config()
    project_metadata = collect_project_metadata()
    adapter_config = collect_adapter_config()

    write_project_config(project_config, root / "config/project.config.json")
    write_json_file(project_metadata, root / "config/project.meta.json")
    write_json_file(adapter_config, root / "config/adapters.json")
    write_env_example(root / ".env.example")

    print("Wrote config/project.config.json")
    print("Wrote config/project.meta.json")
    print("Wrote config/adapters.json")
    print("Refreshed .env.example")


if __name__ == "__main__":
    main()
