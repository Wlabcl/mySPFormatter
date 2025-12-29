import json
import requests
from logger import log_methods, logger


@log_methods
class SPORestClient:
    def __init__(self, site_url, headers):
        self.site_url = site_url
        self.headers = headers

    def _merge(self, url, payload):
        r = requests.post(
            url,
            headers={**self.headers, "X-HTTP-Method": "MERGE"},
            json=payload
        )
        r.raise_for_status()

    def set_view_formatter(self, list_id, view_id, formatter):
        url = f"{self.site_url}/_api/web/lists(guid'{list_id}')/views(guid'{view_id}')"
        self._merge(url, {"CustomFormatter": json.dumps(formatter)})

    def set_column_formatter(self, list_id, field_id, formatter):
        url = f"{self.site_url}/_api/web/lists(guid'{list_id}')/fields(guid'{field_id}')"
        self._merge(url, {"CustomFormatter": json.dumps(formatter)})

    def set_form_formatter(self, list_id, ct_id, formatter):
        url = f"{self.site_url}/_api/web/lists(guid'{list_id}')/contenttypes('{ct_id}')"
        self._merge(url, {"FormFormatter": json.dumps(formatter)})

    def set_command_bar_formatter(self, list_id, formatter):
        url = f"{self.site_url}/_api/web/lists(guid'{list_id}')"
        self._merge(url, {"CommandBarFormatter": json.dumps(formatter)})
