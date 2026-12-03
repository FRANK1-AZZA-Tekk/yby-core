"""Wearable: notify / confirm / sync — Watch é cliente fino do Core."""

from __future__ import annotations

import time
import uuid
from typing import Any, Literal

from fastapi import APIRouter, Depends, HTTPException
from langgraph.types import Command
from pydantic import BaseModel, Field

from app.auth import require_api_token
from app.graph import yby_graph

router = APIRouter(
    prefix="/wearable",
    tags=["wearable"],
    dependencies=[Depends(require_api_token)],
)

# Fila em memória (MVP). Persistência vem com checkpointer + gateway.
_NOTIFY_QUEUE: list[dict[str, Any]] = []
_DEVICE_STATE: dict[str, Any] = {
    "link": "OFFLINE",
    "last_sync_ts": None,
    "device_id": None,
}


class NotifyRequest(BaseModel):
    title: str
    body: str
    level: Literal["info", "attention", "confirm"] = "info"
    thread_id: str | None = None
    meta: dict[str, Any] = Field(default_factory=dict)


class ConfirmRequest(BaseModel):
    thread_id: str
    decision: Literal["approve", "deny"]
    action_ids: list[str] = Field(default_factory=list)
    actor: str = "watch"


class SyncRequest(BaseModel):
    device_id: str
    link: Literal["LINKED", "OFFLINE", "AWAKE", "SLEEP"] = "LINKED"
    battery_pct: int | None = None
    pending_only: bool = True


@router.post("/notify")
async def notify(request: NotifyRequest) -> dict[str, Any]:
    item = {
        "id": uuid.uuid4().hex,
        "ts": time.time(),
        "title": request.title,
        "body": request.body,
        "level": request.level,
        "thread_id": request.thread_id,
        "meta": request.meta,
        "acked": False,
    }
    _NOTIFY_QUEUE.append(item)
    return {"ok": True, "notification": item}


@router.post("/confirm")
async def confirm(request: ConfirmRequest) -> dict[str, Any]:
    """Confirmation sheet do relógio → resume do interrupt LangGraph."""
    config = {"configurable": {"thread_id": request.thread_id}}
    payload = {
        "approve": request.action_ids if request.decision == "approve" else [],
        "deny": request.action_ids if request.decision == "deny" else [],
        "actor": request.actor,
    }
    try:
        result = await yby_graph.ainvoke(Command(resume=payload), config=config)
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=409, detail=f"Não foi possível confirmar: {exc}") from exc

    return {
        "ok": True,
        "thread_id": request.thread_id,
        "result": result.get("result"),
        "task_type": result.get("task_type"),
        "needs_approval": result.get("needs_approval", False),
    }


@router.post("/sync")
async def sync(request: SyncRequest) -> dict[str, Any]:
    _DEVICE_STATE.update(
        {
            "link": request.link,
            "last_sync_ts": time.time(),
            "device_id": request.device_id,
            "battery_pct": request.battery_pct,
        }
    )
    pending = [n for n in _NOTIFY_QUEUE if not n.get("acked")]
    if request.pending_only:
        for item in pending:
            item["acked"] = True
    return {
        "ok": True,
        "device": dict(_DEVICE_STATE),
        "notifications": pending,
        "policy": {
            "wearable_role": "thin_client",
            "llm_on_wrist": False,
            "ble_first": True,
        },
    }


@router.get("/state")
async def wearable_state() -> dict[str, Any]:
    return {"device": dict(_DEVICE_STATE), "queued": len([n for n in _NOTIFY_QUEUE if not n["acked"]])}
