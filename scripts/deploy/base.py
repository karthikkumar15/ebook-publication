from dataclasses import dataclass


@dataclass
class DeployResult:
    ok: bool
    message: str


class DeployAdapter:
    def deploy(self) -> DeployResult:
        raise NotImplementedError
