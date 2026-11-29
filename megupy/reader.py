import json
from pathlib import Path


def load_request(path: Path):
    config = json.loads(path.read_text(encoding="utf-8"))

    return {
        "headers": config.get("headers", {}),
        "params": config.get("params", {}),
        "json": config.get("body"),
    }
