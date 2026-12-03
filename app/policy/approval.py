"""Approval gate — política de risco em código (não só prompt)."""

from __future__ import annotations

import fnmatch
import uuid
from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class ActionRisk(str, Enum):
    LOW = "low"
    HIGH = "high"
    CRITICAL = "critical"


RISK_TABLE: dict[str, ActionRisk] = {
    "read_yby_file": ActionRisk.LOW,
    "search_yby_memory": ActionRisk.LOW,
    "search_yby_knowledge": ActionRisk.LOW,
    "web_search": ActionRisk.LOW,
    "create_reminder": ActionRisk.LOW,
    "vibrate_watch": ActionRisk.LOW,
    "create_calendar_event": ActionRisk.HIGH,
    "write_yby_file": ActionRisk.HIGH,
    "platformio_build": ActionRisk.CRITICAL,
    "publish_mqtt": ActionRisk.CRITICAL,
    "trigger_n8n": ActionRisk.CRITICAL,
}


@dataclass
class PendingAction:
    id: str
    tool: str
    args: dict[str, Any]
    risk: ActionRisk
    reason: str
    tool_call_id: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "tool": self.tool,
            "args": self.args,
            "risk": self.risk.value,
            "reason": self.reason,
            "tool_call_id": self.tool_call_id,
        }


def classify_tool_risk(tool_name: str) -> ActionRisk:
    return RISK_TABLE.get(tool_name, ActionRisk.HIGH)


def requires_approval(risk: ActionRisk) -> bool:
    return risk in {ActionRisk.HIGH, ActionRisk.CRITICAL}


def _mqtt_pattern_to_fnmatch(pattern: str) -> str:
    """Converte wildcards MQTT (+, #) para glob estilo fnmatch."""
    parts: list[str] = []
    for part in pattern.split("/"):
        if part == "#":
            parts.append("*")
        elif part == "+":
            parts.append("*")
        else:
            parts.append(part.replace("*", "[*]").replace("?", "[?]"))
    # '#' no final MQTT casa o resto da árvore — usar '*' já cobre multi-segmento no fnmatch.
    return "/".join(parts)


def mqtt_topic_allowed(topic: str, patterns: list[str]) -> bool:
    if not patterns:
        return False
    return any(fnmatch.fnmatch(topic, _mqtt_pattern_to_fnmatch(p)) for p in patterns)


def partition_tool_calls(
    tool_calls: list[dict[str, Any]],
    *,
    approved_ids: set[str] | None = None,
) -> tuple[list[dict[str, Any]], list[PendingAction]]:
    """Separa tool_calls seguros/aprovados dos que precisam de HITL."""
    approved_ids = approved_ids or set()
    auto: list[dict[str, Any]] = []
    pending: list[PendingAction] = []

    for call in tool_calls:
        name = call.get("name") or ""
        args = call.get("args") or {}
        call_id = call.get("id")
        risk = classify_tool_risk(name)

        if not requires_approval(risk) or (call_id and call_id in approved_ids):
            auto.append(call)
            continue

        pending.append(
            PendingAction(
                id=str(uuid.uuid4()),
                tool=name,
                args=args if isinstance(args, dict) else {"raw": args},
                risk=risk,
                reason=f"Ferramenta '{name}' exige aprovação humana ({risk.value}).",
                tool_call_id=call_id,
            )
        )

    return auto, pending
