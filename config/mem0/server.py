"""Minimal Mem0 REST API for YBY Core (local Ollama + Qdrant).

Exposes a small subset of the Mem0 OSS HTTP surface so other services can
store and recall personal memory. This is NOT a document RAG layer.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

CONFIG_PATH = Path(os.getenv("MEM0_CONFIG_PATH", "/app/config.json"))
API_KEY = os.getenv("MEM0_API_KEY", "").strip()
HISTORY_DB = os.getenv("MEM0_HISTORY_DB_PATH", "/app/history/history.db")

_memory = None
_memory_error: str | None = None

app = FastAPI(
    title="YBY Mem0",
    description="Memória pessoal local-first do YBY Core (não usar para RAG de documentos).",
    version="0.1.0",
)


def _load_config() -> dict[str, Any]:
    with CONFIG_PATH.open(encoding="utf-8") as handle:
        config = json.load(handle)

    llm_model = os.getenv("MEM0_LLM_MODEL")
    embed_model = os.getenv("MEM0_EMBEDDER_MODEL")
    ollama_url = os.getenv("OLLAMA_BASE_URL_INTERNAL", "http://ollama:11434")
    qdrant_host = os.getenv("QDRANT_HOST", "qdrant")
    qdrant_port = int(os.getenv("QDRANT_PORT", "6333"))
    collection = os.getenv("MEM0_COLLECTION_NAME", "yby_memories")
    dims = int(os.getenv("MEM0_EMBEDDING_DIMS", "768"))

    config.setdefault("llm", {}).setdefault("config", {})
    config.setdefault("embedder", {}).setdefault("config", {})
    config.setdefault("vector_store", {}).setdefault("config", {})

    if llm_model:
        config["llm"]["config"]["model"] = llm_model
    if embed_model:
        config["embedder"]["config"]["model"] = embed_model

    config["llm"]["config"]["ollama_base_url"] = ollama_url
    config["embedder"]["config"]["ollama_base_url"] = ollama_url
    config["embedder"]["config"]["embedding_dims"] = dims
    config["vector_store"]["config"]["host"] = qdrant_host
    config["vector_store"]["config"]["port"] = qdrant_port
    config["vector_store"]["config"]["collection_name"] = collection
    config["vector_store"]["config"]["embedding_model_dims"] = dims
    config["history_db_path"] = HISTORY_DB
    return config


def _collection_incompatibility_detail(exc: Exception, config: dict[str, Any]) -> str:
    vs = config.get("vector_store", {}).get("config", {})
    name = vs.get("collection_name", "yby_memories")
    dims = vs.get("embedding_model_dims", "?")
    return (
        f"Coleção Qdrant '{name}' já existe e é incompatível com a config atual "
        f"(dims={dims}). A exclusão automática foi desativada para não apagar "
        f"memória silenciosamente. Faça backup e rode ./scripts/migrate-memory.sh "
        f"com confirmação explícita. Detalhe original: {exc}"
    )


def get_memory():
    global _memory, _memory_error
    if _memory is not None:
        return _memory
    if not API_KEY:
        raise HTTPException(
            status_code=503,
            detail="MEM0_API_KEY vazio — defina a chave no .env e reinicie o serviço.",
        )
    config = _load_config()
    try:
        from mem0 import Memory

        _memory = Memory.from_config(config)
        _memory_error = None
        return _memory
    except Exception as exc:  # noqa: BLE001 - surface init errors via API
        _memory_error = str(exc)
        detail = _memory_error
        if "already exists" in _memory_error.lower():
            detail = _collection_incompatibility_detail(exc, config)
            raise HTTPException(status_code=409, detail=detail) from exc
        raise HTTPException(
            status_code=503,
            detail=f"Mem0 unavailable until Ollama/Qdrant are ready: {detail}",
        ) from exc


class Message(BaseModel):
    role: str
    content: str


class AddMemoryRequest(BaseModel):
    messages: list[Message] | None = None
    data: str | None = None
    user_id: str = Field(default="yby-user")
    agent_id: str | None = None
    run_id: str | None = None
    metadata: dict[str, Any] | None = None


class SearchMemoryRequest(BaseModel):
    query: str
    user_id: str = Field(default="yby-user")
    agent_id: str | None = None
    run_id: str | None = None
    limit: int = 5


def require_api_key(x_api_key: str | None = Header(default=None)) -> None:
    if not API_KEY:
        raise HTTPException(
            status_code=503,
            detail="MEM0_API_KEY vazio — autenticação obrigatória; defina a chave no .env.",
        )
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid or missing X-API-Key")


@app.get("/health")
def health() -> dict[str, Any]:
    status = "ok"
    detail = None
    try:
        get_memory()
    except HTTPException as exc:
        status = "degraded"
        detail = exc.detail
    return {"status": status, "service": "yby-mem0", "detail": detail}


@app.get("/")
def root() -> dict[str, str]:
    return {
        "service": "yby-mem0",
        "role": "personal-memory",
        "docs": "/docs",
        "note": "Use Open Notebook for document RAG, not this service.",
    }


@app.post("/memories", dependencies=[Depends(require_api_key)])
def add_memory(body: AddMemoryRequest) -> Any:
    memory = get_memory()
    kwargs: dict[str, Any] = {"user_id": body.user_id}
    if body.agent_id:
        kwargs["agent_id"] = body.agent_id
    if body.run_id:
        kwargs["run_id"] = body.run_id
    if body.metadata:
        kwargs["metadata"] = body.metadata

    if body.messages:
        payload = [message.model_dump() for message in body.messages]
        return memory.add(payload, **kwargs)
    if body.data:
        return memory.add(body.data, **kwargs)
    raise HTTPException(status_code=400, detail="Provide messages or data")


@app.post("/search", dependencies=[Depends(require_api_key)])
def search_memory(body: SearchMemoryRequest) -> Any:
    memory = get_memory()
    kwargs: dict[str, Any] = {"user_id": body.user_id, "limit": body.limit}
    if body.agent_id:
        kwargs["agent_id"] = body.agent_id
    if body.run_id:
        kwargs["run_id"] = body.run_id
    return memory.search(body.query, **kwargs)


@app.get("/memories", dependencies=[Depends(require_api_key)])
def list_memories(
    user_id: str = "yby-user",
    agent_id: str | None = None,
    run_id: str | None = None,
) -> Any:
    memory = get_memory()
    kwargs: dict[str, Any] = {"user_id": user_id}
    if agent_id:
        kwargs["agent_id"] = agent_id
    if run_id:
        kwargs["run_id"] = run_id
    return memory.get_all(**kwargs)


@app.delete("/memories/{memory_id}", dependencies=[Depends(require_api_key)])
def delete_memory(memory_id: str) -> Any:
    memory = get_memory()
    return memory.delete(memory_id=memory_id)


@app.delete("/memories", dependencies=[Depends(require_api_key)])
def delete_all_memories(user_id: str = "yby-user") -> Any:
    memory = get_memory()
    return memory.delete_all(user_id=user_id)
