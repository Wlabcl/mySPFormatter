import argparse
from pathlib import Path

from .auth import AuthClient
from .graph import GraphClient
from .spo_rest import SPORestClient
from .resolver import IdResolver
from .apply import apply_formatter
from .manifest import load_manifest
from .config import SPOConfig
from logger import log_methods, logger


@log_methods
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--plan", "--dry-run", action="store_true")
    args = parser.parse_args()

    cfg = SPOConfig()

    logger.debug(cfg)

    auth = AuthClient(cfg)

    token = auth.get_graph_token()
    graph = GraphClient(token, cfg.base_url)
    resolver = IdResolver(graph)
    spo = SPORestClient(cfg.site_url, auth.get_spo_headers())

    manifest = load_manifest("dist/manifest.json")
    dist = Path("dist")

    for target in manifest["targets"]:
        apply_formatter(
            target=target,
            site_cfg=manifest["site"],
            resolver=resolver,
            spo=spo,
            dist_dir=dist,
            dry_run=args.plan
        )

if __name__ == "__main__":
    main()
