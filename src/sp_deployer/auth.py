import msal
import requests
from .config import SPOConfig

class AuthClient:
    def __init__(self, cfg: SPOConfig):
        self.cfg = cfg
        self.app = msal.ConfidentialClientApplication(
            client_id=cfg.client_id,
            authority=f"{cfg.auth_url}/{cfg.tenant_id}",
            client_credential=cfg.client_secret,
        )

    def get_graph_token(self) -> str:
        result = self.app.acquire_token_for_client(
            scopes=[self.cfg.scope]
        )
        if "access_token" not in result:
            raise RuntimeError(result)
        return result["access_token"]

    def get_spo_headers(self) -> dict:
        token = self.get_graph_token()
        return {
            "Authorization": f"Bearer {token}",
            "Accept": "application/json;odata=verbose",
            "Content-Type": "application/json"
        }
