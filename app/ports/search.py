"""SearchPort — busca web privada via SearXNG (não cloud)."""

from __future__ import annotations

from dataclasses import dataclass

import httpx

from app.settings import Settings, get_settings


@dataclass
class SearchHit:
    title: str
    url: str
    snippet: str


class SearchPort:
    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or get_settings()

    def search(self, query: str, *, limit: int = 5) -> list[SearchHit]:
        if self.settings.yby_private_mode:
            return []

        url = f"{self.settings.searxng_url.rstrip('/')}/search"
        params = {"q": query, "format": "json"}
        with httpx.Client(timeout=20.0) as client:
            response = client.get(url, params=params)
            response.raise_for_status()
            data = response.json()

        hits: list[SearchHit] = []
        for item in data.get("results", [])[:limit]:
            hits.append(
                SearchHit(
                    title=str(item.get("title") or ""),
                    url=str(item.get("url") or ""),
                    snippet=str(item.get("content") or item.get("snippet") or "")[:1000],
                )
            )
        return hits


def get_search_port() -> SearchPort:
    return SearchPort()
