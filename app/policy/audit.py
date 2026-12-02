"""Audit log append-only para ações sensíveis e decisões HITL."""

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any

from app.settings import get_settings


def audit_log_path() -> Path:
    settings = get_settings()
    configured = (settings.yby_audit_log_path or "").strip()
    if configured:
        return Path(configured).expanduser().resolve()
    return Path.home() / "yby" / "logs" / "audit.jsonl"


def append_audit(event: str, **payload: Any) -> None:
    record = {
        "ts": time.time(),
        "event": event,
        **payload,
    }
    path = audit_log_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False, default=str) + "\n")
