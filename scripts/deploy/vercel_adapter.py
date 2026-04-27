from deploy.base import DeployAdapter, DeployResult


class VercelAdapter(DeployAdapter):
    def deploy(self) -> DeployResult:
        return DeployResult(ok=True, message="Vercel adapter stub ready")
