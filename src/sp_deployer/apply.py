import json
from logger import log_methods, logger


@log_methods
def apply_formatter(
    target: dict,
    site_cfg: dict,
    resolver,
    spo,
    dist_dir,
    dry_run: bool = False
):
    formatter_path = dist_dir / target["file"]
    formatter = json.loads(formatter_path.read_text(encoding="utf-8"))

    site_id = resolver.site_id(site_cfg["hostname"], site_cfg["path"])
    list_id = resolver.list_id(site_id, target["list"])

    action = ""

    if target["type"] == "column":
        field_id = resolver.field_id(site_id, list_id, target["field"])
        action = f"Column formatter → {target['list']}.{target['field']}"

        if not dry_run:
            spo.set_column_formatter(list_id, field_id, formatter)

    elif target["type"] in {"view", "row", "tile", "calendar"}:
        view_id = resolver.view_id(site_id, list_id, target["view"])
        action = f"View formatter → {target['list']} / {target['view']}"

        if not dry_run:
            spo.set_view_formatter(list_id, view_id, formatter)

    elif target["type"] == "form":
        ct_id = resolver.content_type_id(site_id, list_id, target["contentType"])
        action = f"Form formatter → {target['list']} / {target['contentType']}"

        if not dry_run:
            spo.set_form_formatter(list_id, ct_id, formatter)

    elif target["type"] == "command-bar":
        action = f"Command bar → {target['list']}"

        if not dry_run:
            spo.set_command_bar_formatter(list_id, formatter)

    else:
        raise ValueError(f"Unsupported formatter type: {target['type']}")

    prefix = "[PLAN]" if dry_run else "[APPLY]"
    print(f"{prefix} {action}")
