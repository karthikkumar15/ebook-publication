from deploy.vercel_adapter import VercelAdapter


def get_deploy_adapter(provider: str):
    if provider == "vercel":
        return VercelAdapter()
    raise ValueError(f"Unsupported deploy provider: {provider}")
