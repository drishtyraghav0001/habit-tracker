"""JSON persistence helpers for habit tracker data."""

import json
from pathlib import Path


def load_data(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))
