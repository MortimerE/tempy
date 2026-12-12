"""Minimal YAML dump/load helpers for audit and config reading."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def dump_yaml_dict(d: dict[str, Any]) -> str:
    """Serialize a dict to a simple YAML-like string (JSON-compatible)."""
    return json.dumps(d, indent=2, sort_keys=True, ensure_ascii=False)


def load_yaml_dict(text: str) -> dict[str, Any]:
    """Load a dict from JSON-compatible YAML or simple key: value YAML."""
    stripped = text.strip()
    if not stripped:
        return {}
    if stripped.startswith("{"):
        return json.loads(stripped)
    result: dict[str, Any] = {}
    for line in stripped.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" in line:
            key, _, val = line.partition(":")
            key = key.strip()
            val = val.strip()
            if not val:
                result[key] = ""
                continue
            try:
                result[key] = json.loads(val)
            except (json.JSONDecodeError, ValueError):
                result[key] = val
    return result
