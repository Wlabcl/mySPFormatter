import json
from pathlib import Path


def load_manifest(path: str) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def load_formatter(dist_dir: Path, file_name: str) -> dict:
    with open(dist_dir / file_name, encoding="utf-8") as f:
        return json.load(f)
