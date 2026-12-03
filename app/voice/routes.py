"""Voz: texto ASR → Core → texto TTS (sem áudio no Core nesta fase)."""

from __future__ import annotations

import uuid
from typing import Any

from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field

from app.auth import require_api_token
from app.graph import yby_graph

router = APIRouter(prefix="/voice", tags=["voice"], dependencies=[Depends(require_api_token)])


class VoiceTurnRequest(BaseModel):
    transcript: str = Field(..., min_length=1, description="Texto já convertido por ASR no gateway")
    thread_id: str | None = None
    project_path: str = "projects/yby-seed"
    allow_cloud: bool = False
    speak: bool = True


class VoiceTurnResponse(BaseModel):
    thread_id: str
    transcript: str
    answer: str
    task_type: str
    needs_approval: bool
    pending_actions: list[dict[str, Any]] = []
    tts_text: str | None = None
    policy: dict[str, Any]


@router.post("/turn", response_model=VoiceTurnResponse)
async def voice_turn(request: VoiceTurnRequest) -> VoiceTurnResponse:
    """Recebe transcript (ASR externo), roda o grafo, devolve texto para TTS no gateway."""
    thread_id = request.thread_id or f"voice-{uuid.uuid4().hex[:12]}"
    initial_state = {
        "messages": [{"role": "user", "content": request.transcript}],
        "task_type": "chat",
        "project_path": request.project_path,
        "needs_approval": False,
        "pending_actions": [],
        "approved_action_ids": [],
        "allow_cloud": request.allow_cloud,
        "result": "",
        "thread_id": thread_id,
    }
    config = {"configurable": {"thread_id": thread_id}}

    result = await yby_graph.ainvoke(initial_state, config=config)
    answer = str(result.get("result") or "")
    pending = list(result.get("pending_actions") or [])
    interrupted = bool(result.get("__interrupt__")) if isinstance(result, dict) else False
    # LangGraph expõe interrupt via tasks; ainvoke pode levantar ou retornar estado parcial.
    needs = bool(result.get("needs_approval")) or interrupted or bool(pending)

    return VoiceTurnResponse(
        thread_id=thread_id,
        transcript=request.transcript,
        answer=answer,
        task_type=str(result.get("task_type") or "chat"),
        needs_approval=needs,
        pending_actions=pending,
        tts_text=answer if request.speak and answer else None,
        policy={
            "audio_capture": "gateway_only",
            "wake_word": "on_device_later",
            "consent_required_for_voice_clone": True,
            "local_first": True,
        },
    )
