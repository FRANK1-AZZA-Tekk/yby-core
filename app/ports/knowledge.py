"""KnowledgePort — RAG / conhecimento (Open Notebook + Qdrant), distinto de Mem0."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import httpx

from app.settings import Settings, get_settings


@dataclass
class KnowledgeHit:
    text: str
    source: str
    score: float | None = None
    metadata: dict[str, Any] | None = None


class KnowledgePort:
    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or get_settings()

    def _embed(self, text: str) -> list[float]:
        """Gera embedding via Ollama — sem vetor zero."""
        url = f"{self.settings.ollama_base_url.rstrip('/')}/api/embeddings"
        payload = {"model": self.settings.ollama_embed_model, "prompt": text}
        with httpx.Client(timeout=60.0) as client:
            response = client.post(url, json=payload)
            response.raise_for_status()
            data = response.json()
        vector = data.get("embedding")
        if not isinstance(vector, list) or not vector:
            raise RuntimeError("Ollama não retornou embedding válido.")
        return [float(x) for x in vector]

    def search_qdrant(self, query: str, *, limit: int = 5) -> list[KnowledgeHit]:
        vector = self._embed(query)
        dims = self.settings.qdrant_embedding_dims
        if len(vector) != dims:
            # Aceita dimensão real do modelo; atualiza expectativa localmente.
            dims = len(vector)

        headers = {}
        if self.settings.qdrant_api_key:
            headers["api-key"] = self.settings.qdrant_api_key

        url = (
            f"{self.settings.qdrant_url.rstrip('/')}"
            f"/collections/{self.settings.qdrant_knowledge_collection}/points/search"
        )
        body = {
            "vector": vector,
            "limit": limit,
            "with_payload": True,
        }
        with httpx.Client(timeout=20.0) as client:
            response = client.post(url, json=body, headers=headers)
            response.raise_for_status()
            data = response.json()

        hits: list[KnowledgeHit] = []
        for point in data.get("result", []):
            payload = point.get("payload") or {}
            text = str(payload.get("text") or payload.get("content") or payload)
            hits.append(
                KnowledgeHit(
                    text=text[:4000],
                    source=str(payload.get("source") or "qdrant"),
                    score=point.get("score"),
                    metadata=payload,
                )
            )
        return hits

    def search_notebook(self, query: str, *, limit: int = 5) -> list[KnowledgeHit]:
        """Busca na API do Open Notebook quando disponível; falha suave."""
        base = self.settings.open_notebook_api_url.rstrip("/")
        url = f"{base}/api/search"
        try:
            with httpx.Client(timeout=15.0) as client:
                response = client.get(url, params={"q": query, "limit": limit})
                if response.status_code >= 400:
                    return []
                data = response.json()
        except httpx.HTTPError:
            return []

        items = data if isinstance(data, list) else data.get("results", data.get("items", []))
        hits: list[KnowledgeHit] = []
        for item in items or []:
            if isinstance(item, str):
                hits.append(KnowledgeHit(text=item, source="open-notebook"))
                continue
            hits.append(
                KnowledgeHit(
                    text=str(item.get("text") or item.get("content") or item)[:4000],
                    source=str(item.get("source") or "open-notebook"),
                    score=item.get("score"),
                    metadata=item if isinstance(item, dict) else None,
                )
            )
        return hits[:limit]

    def search(self, query: str, *, limit: int = 5) -> list[KnowledgeHit]:
        notebook_hits = self.search_notebook(query, limit=limit)
        if notebook_hits:
            return notebook_hits
        try:
            return self.search_qdrant(query, limit=limit)
        except Exception as exc:  # noqa: BLE001 - surface as empty with reason in tool layer
            return [
                KnowledgeHit(
                    text=f"Conhecimento indisponível: {exc}",
                    source="error",
                )
            ]


def get_knowledge_port() -> KnowledgePort:
    return KnowledgePort()
