"""Roteamento de modelos e decisão de rota (JSON validado por Pydantic)."""

from __future__ import annotations

import json
import re
from typing import Any, Literal

from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field, ValidationError

from app.settings import Settings, get_settings
from app.state import RouteName


class RouteDecision(BaseModel):
    route: RouteName = "chat"
    sensitive: bool = False
    needs_tools: bool = False
    allow_cloud: bool = False
    reason: str = Field(default="", max_length=500)


_ROUTE_KEYWORDS: list[tuple[RouteName, tuple[str, ...]]] = [
    ("firmware", ("esp32", "firmware", "platformio", "pio run", "flash")),
    ("automation", ("n8n", "automat", "lembrete", "workflow", "mqtt")),
    ("research", ("pesquise", "pesquisa", "compare", "preço", "preco", "na web")),
    ("knowledge", ("documento", "manual", "pdf", "notebook", "rag", "fonte")),
    ("memory", ("memória", "memoria", "lembra", "preferência", "preferencia")),
]


def heuristic_route(text: str) -> RouteDecision:
    lowered = text.lower()
    for route, words in _ROUTE_KEYWORDS:
        if any(word in lowered for word in words):
            sensitive = route in {"memory", "firmware"} or any(
                s in lowered for s in ("senha", "secret", "token", "privado", "saúde", "saude")
            )
            return RouteDecision(
                route=route,
                sensitive=sensitive,
                needs_tools=route != "chat",
                allow_cloud=route == "research" and not sensitive,
                reason=f"heurística:{route}",
            )
    return RouteDecision(route="chat", reason="heurística:chat")


def _extract_json_object(text: str) -> dict[str, Any] | None:
    text = text.strip()
    if text.startswith("```"):
        text = re.sub(r"^```(?:json)?\s*", "", text)
        text = re.sub(r"\s*```$", "", text)
    try:
        data = json.loads(text)
        return data if isinstance(data, dict) else None
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if not match:
            return None
        try:
            data = json.loads(match.group(0))
            return data if isinstance(data, dict) else None
        except json.JSONDecodeError:
            return None


def llm_route(text: str, *, settings: Settings | None = None) -> RouteDecision:
    """Tenta classificar com LLM local; cai na heurística se falhar."""
    settings = settings or get_settings()
    fallback = heuristic_route(text)
    # Modo determinístico para testes / offline sem Ollama.
    import os

    if os.getenv("YBY_ROUTER_MODE", "llm").lower() == "heuristic":
        if settings.yby_private_mode or not settings.yby_allow_cloud:
            fallback.allow_cloud = False
        return fallback
    prompt = (
        "Classifique a mensagem do usuário. Responda SOMENTE JSON válido com as chaves:\n"
        'route (chat|memory|research|knowledge|firmware|automation), '
        "sensitive (bool), needs_tools (bool), allow_cloud (bool), reason (string curta).\n"
        "Regras: dados pessoais/saúde => sensitive=true e allow_cloud=false; "
        "firmware/memory => allow_cloud=false; research na web pode allow_cloud=true "
        "só se sensitive=false.\n"
        f"Mensagem: {text[:2000]}"
    )
    try:
        model = ChatOllama(
            model=settings.yby_local_model,
            base_url=settings.ollama_base_url,
            temperature=0,
            num_ctx=min(settings.yby_num_ctx, 2048),
        )
        raw = model.invoke(prompt)
        content = getattr(raw, "content", str(raw))
        if isinstance(content, list):
            content = "".join(
                part.get("text", "") for part in content if isinstance(part, dict)
            )
        data = _extract_json_object(str(content))
        if not data:
            return fallback
        decision = RouteDecision.model_validate(data)
        if decision.sensitive:
            decision.allow_cloud = False
        if decision.route in {"memory", "firmware", "automation"}:
            decision.allow_cloud = False
        if settings.yby_private_mode or not settings.yby_allow_cloud:
            decision.allow_cloud = False
        return decision
    except (ValidationError, Exception):
        return fallback


def get_model(
    task_type: str,
    *,
    sensitive: bool = False,
    allow_cloud: bool = False,
    settings: Settings | None = None,
):
    settings = settings or get_settings()
    local_model = ChatOllama(
        model=settings.yby_local_model,
        base_url=settings.ollama_base_url,
        temperature=0.2,
        num_ctx=settings.yby_num_ctx,
    )

    force_local = (
        sensitive
        or settings.yby_private_mode
        or not allow_cloud
        or not settings.yby_allow_cloud
        or not settings.openrouter_api_key
        or task_type in {"chat", "firmware", "memory", "knowledge", "automation"}
    )
    if force_local:
        return local_model

    # Único caminho cloud: research com opt-in explícito.
    if task_type == "research" and allow_cloud:
        return ChatOpenAI(
            model=settings.yby_cloud_model,
            api_key=settings.openrouter_api_key,
            base_url="https://openrouter.ai/api/v1",
            temperature=0.2,
        )

    return local_model
