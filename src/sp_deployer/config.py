from dataclasses import dataclass, asdict
import os

@dataclass
class SPOConfig:
    tenant_id: str = os.getenv("TENANT_ID")
    client_id: str = os.getenv("CLIENT_ID")
    client_secret: str = os.getenv("CLIENT_SECRET")

    site_url: str = os.getenv("SPO_SITE_URL")
    scope: str = "https://graph.microsoft.com/.default"

    auth_url: str = "https://login.microsoftonline.com"
    base_url: str = "https://graph.microsoft.com/v1.0"
