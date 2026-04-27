from dataclasses import dataclass, field
from typing import Literal

ProjectMode = Literal["new-site", "existing-site"]
DeployProvider = Literal["vercel"]
LeadProvider = Literal["webhook"]


@dataclass
class SiteConfig:
    name: str
    production_url: str
    primary_color: str = "#1f3c88"


@dataclass
class ResourceConfig:
    enabled: list[str] = field(default_factory=lambda: ["ebooks", "case-studies"])


@dataclass
class ProjectConfig:
    project_mode: ProjectMode
    site: SiteConfig
    resources: ResourceConfig
