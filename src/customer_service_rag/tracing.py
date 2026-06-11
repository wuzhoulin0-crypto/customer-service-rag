from __future__ import annotations

import json
import time
import uuid
from pathlib import Path
from typing import Any
from .config import settings


def new_trace_id() -> str:
    return time.strftime("%Y%m%d_%H%M%S_") + uuid.uuid4().hex[:8]


def save_trace(trace: dict[str, Any]) -> Path:
    out = settings.output_dir / "traces"
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{trace.get('trace_id','trace')}.json"
    path.write_text(json.dumps(trace, ensure_ascii=False, indent=2), encoding="utf-8")
    return path
