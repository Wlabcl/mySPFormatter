import requests
from logger import log_methods, logger


@log_methods
class GraphClient:
    def __init__(self, token: str, base_url: str):
        self.base = base_url
        self.headers = {
            "Authorization": f"Bearer {token}"
        }

    def get_site(self, hostname: str, path: str) -> dict:
        url = f"{self.base}/sites/{hostname}:{path}"
        r = requests.get(url, headers=self.headers)
        r.raise_for_status()
        return r.json()

    def get_list(self, site_id: str, list_name: str) -> dict:
        url = f"{self.base}/sites/{site_id}/lists"
        r = requests.get(url, headers=self.headers)
        r.raise_for_status()
        for lst in r.json()["value"]:
            if lst["displayName"] == list_name:
                return lst
        raise ValueError(f"List not found: {list_name}")

    def get_view(self, site_id: str, list_id: str, view_name: str) -> dict:
        url = f"{self.base}/sites/{site_id}/lists/{list_id}/views"
        r = requests.get(url, headers=self.headers)
        r.raise_for_status()
        for view in r.json()["value"]:
            if view["displayName"] == view_name:
                return view
        raise ValueError(f"View not found: {view_name}")

    def get_field(self, site_id: str, list_id: str, field_name: str) -> dict:
        url = f"{self.base}/sites/{site_id}/lists/{list_id}/columns"
        r = requests.get(url, headers=self.headers)
        r.raise_for_status()
        for field in r.json()["value"]:
            if field["name"] == field_name:
                return field
        raise ValueError(f"Field not found: {field_name}")

    def get_content_type(self, site_id: str, list_id: str, ct_name: str) -> dict:
        url = f"{self.base}/sites/{site_id}/lists/{list_id}/contentTypes"
        r = requests.get(url, headers=self.headers)
        r.raise_for_status()
        for ct in r.json()["value"]:
            if ct["name"] == ct_name:
                return ct
        raise ValueError(f"Content type not found: {ct_name}")
