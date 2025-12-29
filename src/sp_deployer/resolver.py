from logger import log_methods, logger


@log_methods
class IdResolver:
    def __init__(self, graph):
        self.graph = graph
        self.cache = {}

    def _key(self, *parts):
        return "|".join(parts)

    def site_id(self, hostname, path):
        key = self._key("site", hostname, path)
        if key not in self.cache:
            self.cache[key] = self.graph.get_site(hostname, path)["id"]
        return self.cache[key]

    def list_id(self, site_id, list_name):
        key = self._key("list", site_id, list_name)
        if key not in self.cache:
            self.cache[key] = self.graph.get_list(site_id, list_name)["id"]
        return self.cache[key]

    def view_id(self, site_id, list_id, view_name):
        key = self._key("view", list_id, view_name)
        if key not in self.cache:
            self.cache[key] = self.graph.get_view(site_id, list_id, view_name)["id"]
        return self.cache[key]

    def field_id(self, site_id, list_id, field_name):
        key = self._key("field", list_id, field_name)
        if key not in self.cache:
            self.cache[key] = self.graph.get_field(site_id, list_id, field_name)["id"]
        return self.cache[key]

    def content_type_id(self, site_id, list_id, ct_name):
        key = self._key("ct", list_id, ct_name)
        if key not in self.cache:
            self.cache[key] = self.graph.get_content_type(site_id, list_id, ct_name)["id"]
        return self.cache[key]
