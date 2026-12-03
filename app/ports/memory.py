"""MemoryPort — memória pessoal via Mem0 HTTP (NÃO é RAG)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import httpx

from app.settings import Settings, get_settings


@dataclass
class MemoryHit:
    id: str
    memory: str
    score: float | None = None
    metadata: dict[str, Any] | None = None


class MemoryPort:
    """Cliente fino para o serviço Mem0 do Compose."""

    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or get_settings()

    def _headers(self) -> dict[str, str]:
        key = self.settings.mem0_api_key.strip()
        headers = {"Content-Type": "application/json"}
        if key:
            headers["X-API-Key"] = key
        return headers

    def search(self, query: str, *, user_id: str | None = None, limit: int = 5) -> list[MemoryHit]:
        uid = user_id or self.settings.mem0_user_id
        url = f"{self.settings.mem0_url.rstrip('/')}/search"
        payload = {"query": query, "user_id": uid, "limit": limit}
        with httpx.Client(timeout=15.0) as client:
            response = client.post(url, json=payload, headers=self._headers())
            response.raise_for_status()
            data = response.json()

        results = data if isinstance(data, list) else data.get("results", data.get("memories", []))
        hits: list[MemoryHit] = []
        for item in results or []:
            if isinstance(item, str):
                hits.append(MemoryHit(id="", memory=item))
                continue
            hits.append(
                MemoryHit(
                    id=str(item.get("id", "")),
                    memory=str(item.get("memory") or item.get("text") or item),
                    score=item.get("score"),
                    metadata=item.get("metadata"),
                )
            )
        return hits[:limit]

    def add(self, content: str, *, user_id: str | None = None, metadata: dict | None = None) -> str:
        uid = user_id or self.settings.mem0_user_id
        url = f"{self.settings.mem0_url.rstrip('/')}/memories"
        payload: dict[str, Any] = {
            "messages": [{"role": "user", "content": content}],
            "user_id": uid,
        }
        if metadata:
            payload["metadata"] = metadata
        with httpx.Client(timeout=30.0) as client:
            response = client.post(url, json=payload, headers=self._headers())
            response.raise_for_status()
        return "Memória pessoal registrada."


def get_memory_port() -> MemoryPort:
    return MemoryPort()
