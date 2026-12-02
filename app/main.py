from __future__ import annotations

import json
import uuid
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import RedirectResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from langgraph.types import Command
from pydantic import BaseModel, Field

from app.auth import require_api_token
from app.graph import yby_graph
from app.policy.audit import append_audit
from app.voice.routes import router as voice_router
from app.wearable.routes import router as wearable_router

load_dotenv()

app = FastAPI(title="YBY Core", version="0.4.0")

BASE_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = BASE_DIR / "static"

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
app.include_router(voice_router)
app.include_router(wearable_router)


class ChatRequest(BaseModel):
    message: str
    project_path: str = "projects/yby-seed"
    thread_id: str | None = None
    allow_cloud: bool = False


class ChatResponse(BaseModel):
    answer: str
    task_type: str
    needs_approval: bool
    thread_id: str
    pending_actions: list[dict[str, Any]] = Field(default_factory=list)
    route_reason: str = ""


class ApprovalRequest(BaseModel):
    approve: list[str] = Field(default_factory=list)
    deny: list[str] = Field(default_factory=list)
    actor: str = "api"


def _initial_state(request: ChatRequest, thread_id: str) -> dict[str, Any]:
    return {
        "messages": [{"role": "user", "content": request.message}],
        "task_type": "chat",
        "project_path": request.project_path,
        "needs_approval": False,
        "pending_actions": [],
        "approved_action_ids": [],
        "allow_cloud": request.allow_cloud,
        "result": "",
        "thread_id": thread_id,
    }


def _extract_interrupts(result: dict[str, Any]) -> list[dict[str, Any]]:
    pending: list[dict[str, Any]] = list(result.get("pending_actions") or [])
    interrupts = result.get("__interrupt__")
    if interrupts:
        for item in interrupts:
            value = getattr(item, "value", item)
            if isinstance(value, dict):
                pending.extend(value.get("pending_actions") or [])
                if not pending and value:
                    pending.append(value)
    return pending


@app.get("/")
async def root():
    return RedirectResponse(url="/static/index.html")


@app.get("/health")
async def health():
    return {"status": "ok", "service": "yby-core", "version": "0.4.0"}


@app.post("/chat", response_model=ChatResponse, dependencies=[Depends(require_api_token)])
async def chat(request: ChatRequest):
    thread_id = request.thread_id or f"chat-{uuid.uuid4().hex[:12]}"
    config = {"configurable": {"thread_id": thread_id}}
    try:
        final_state = await yby_graph.ainvoke(_initial_state(request, thread_id), config=config)
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    pending = _extract_interrupts(final_state)
    needs = bool(final_state.get("needs_approval")) or bool(pending)
    return ChatResponse(
        answer=str(final_state.get("result") or ""),
        task_type=str(final_state.get("task_type") or "chat"),
        needs_approval=needs,
        thread_id=thread_id,
        pending_actions=pending,
        route_reason=str(final_state.get("route_reason") or ""),
    )


@app.post("/approvals/{thread_id}", dependencies=[Depends(require_api_token)])
async def approvals(thread_id: str, body: ApprovalRequest):
    config = {"configurable": {"thread_id": thread_id}}
    payload = {
        "approve": body.approve,
        "deny": body.deny,
        "actor": body.actor,
    }
    append_audit("api_approval_resume", thread_id=thread_id, payload=payload)
    try:
        final_state = await yby_graph.ainvoke(Command(resume=payload), config=config)
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=409, detail=str(exc)) from exc

    pending = _extract_interrupts(final_state)
    return {
        "thread_id": thread_id,
        "answer": final_state.get("result"),
        "task_type": final_state.get("task_type"),
        "needs_approval": bool(final_state.get("needs_approval")) or bool(pending),
        "pending_actions": pending,
    }


@app.post("/chat/stream", dependencies=[Depends(require_api_token)])
async def chat_stream(request: ChatRequest):
    thread_id = request.thread_id or f"stream-{uuid.uuid4().hex[:12]}"
    config = {"configurable": {"thread_id": thread_id}}
    initial_state = _initial_state(request, thread_id)

    async def event_generator():
        yield sse_event(
            "start",
            {
                "message": request.message,
                "project_path": request.project_path,
                "thread_id": thread_id,
            },
        )

        final_answer = ""
        try:
            async for event in yby_graph.astream_events(
                initial_state,
                version="v2",
                config=config,
            ):
                event_type = event.get("event")

                if event_type == "on_tool_start":
                    yield sse_event(
                        "tool_start",
                        {
                            "tool": event["name"],
                            "run_id": event["run_id"],
                            "input": _redact_tool_payload(event["data"].get("input", {})),
                        },
                    )
                elif event_type == "on_tool_end":
                    output = event["data"].get("output", "")
                    if hasattr(output, "content"):
                        output = output.content
                    yield sse_event(
                        "tool_end",
                        {
                            "tool": event["name"],
                            "run_id": event["run_id"],
                            "output": str(output)[:2000],
                        },
                    )
                elif event_type == "on_chat_model_stream":
                    chunk = event["data"]["chunk"]
                    content = getattr(chunk, "content", "")
                    if isinstance(content, list):
                        content = "".join(
                            part.get("text", "")
                            for part in content
                            if isinstance(part, dict)
                        )
                    if not content:
                        continue
                    final_answer += content
                    yield sse_event(
                        "token",
                        {
                            "node": event.get("metadata", {}).get("langgraph_node", "unknown"),
                            "content": content,
                        },
                    )

            # Snapshot do estado para approval / result canônico
            snapshot = await yby_graph.aget_state(config)
            values = snapshot.values if snapshot else {}
            pending = list(values.get("pending_actions") or [])
            if snapshot and snapshot.tasks:
                for task in snapshot.tasks:
                    interrupts = getattr(task, "interrupts", None) or ()
                    for item in interrupts:
                        value = getattr(item, "value", None)
                        if isinstance(value, dict):
                            pending.extend(value.get("pending_actions") or [])
                            yield sse_event("approval_required", value)

            answer = str(values.get("result") or final_answer)
            yield sse_event(
                "done",
                {
                    "answer": answer,
                    "thread_id": thread_id,
                    "task_type": values.get("task_type"),
                    "needs_approval": bool(pending),
                    "pending_actions": pending,
                },
            )
        except Exception as error:  # noqa: BLE001
            yield sse_event("error", {"message": str(error), "thread_id": thread_id})

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )


def _redact_tool_payload(data: Any) -> Any:
    if not isinstance(data, dict):
        return data
    redacted = dict(data)
    if "content" in redacted and isinstance(redacted["content"], str):
        if len(redacted["content"]) > 500:
            redacted["content"] = redacted["content"][:500] + "…"
    return redacted


def sse_event(event: str, data: dict) -> str:
    return (
        f"event: {event}\n"
        f"data: {json.dumps(data, ensure_ascii=False, default=str)}\n\n"
    )
