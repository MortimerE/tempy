"""GPU launch config renderer (stub for test compatibility)."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def render_config(src_cfg: Any, *, preset: str = "", output_job_id: str = "") -> str:
    """Return config text, reading from file if given a Path."""
    if isinstance(src_cfg, Path):
        return src_cfg.read_text(encoding="utf-8")
    if isinstance(src_cfg, str):
        return src_cfg
    return json.dumps(src_cfg, indent=2)
