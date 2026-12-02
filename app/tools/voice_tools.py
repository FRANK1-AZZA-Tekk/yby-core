"""Três ferramentas de voz v0.1: lembrete, calendário, vibração."""

from __future__ import annotations

import json
import time
import uuid
from pathlib import Path

import httpx
from langchain_core.tools import tool

from app.policy.approval import mqtt_topic_allowed
from app.settings import get_settings
from app.tools.files import allowed_root


def _store_dir() -> Path:
    path = allowed_root() / "voice" / "actions"
    path.mkdir(parents=True, exist_ok=True)
    return path


def _persist(kind: str, payload: dict) -> Path:
    item = {
        "id": uuid.uuid4().hex,
        "kind": kind,
        "ts": time.time(),
        **payload,
    }
    out = _store_dir() / f"{kind}-{item['id']}.json"
    out.write_text(json.dumps(item, ensure_ascii=False, indent=2), encoding="utf-8")
    return out


@tool
def create_reminder(text: str, when: str = "") -> str:
    """Cria um lembrete local (e opcionalmente dispara webhook n8n `reminder`)."""
    text = (text or "").strip()
    if not text:
        return "Erro: texto do lembrete vazio."
    path = _persist("reminder", {"text": text, "when": when})
    settings = get_settings()
    webhook = f"{settings.n8n_webhook_base_url.rstrip('/')}/reminder"
    try:
        httpx.post(
            webhook,
            json={"text": text, "when": when, "path": str(path)},
            timeout=5.0,
        )
    except httpx.HTTPError:
        # Local persist is enough for MVP; n8n may be down.
        pass
    return f"Lembrete salvo ({path.name}): {text}" + (f" quando={when}" if when else "")


@tool
def create_calendar_event(title: str, when: str, duration_minutes: int = 30) -> str:
    """Agenda um evento de calendário. Exige aprovação humana (HITL)."""
    title = (title or "").strip()
    when = (when or "").strip()
    if not title or not when:
        return "Erro: title e when são obrigatórios."
    duration_minutes = max(5, min(int(duration_minutes), 24 * 60))
    path = _persist(
        "calendar",
        {
            "title": title,
            "when": when,
            "duration_minutes": duration_minutes,
            "status": "scheduled_local",
        },
    )
    settings = get_settings()
    webhook = f"{settings.n8n_webhook_base_url.rstrip('/')}/calendar"
    try:
        httpx.post(
            webhook,
            json={
                "title": title,
                "when": when,
                "duration_minutes": duration_minutes,
                "path": str(path),
            },
            timeout=5.0,
        )
    except httpx.HTTPError:
        pass
    return f"Evento local registrado ({path.name}): {title} em {when} ({duration_minutes} min)."


@tool
def vibrate_watch(pattern: str = "short", message: str = "") -> str:
    """Solicita vibração no wearable via MQTT allowlist (yby/watch/vibrate)."""
    settings = get_settings()
    topic = "yby/watch/vibrate"
    if not mqtt_topic_allowed(topic, settings.mqtt_allow_patterns):
        return f"Erro: tópico '{topic}' fora da allowlist."
    payload = {
        "pattern": pattern or "short",
        "message": (message or "")[:200],
        "ts": time.time(),
    }
    try:
        response = httpx.post(
            settings.mqtt_http_url,
            json={"topic": topic, "payload": payload},
            timeout=5.0,
        )
        response.raise_for_status()
        return f"Vibração solicitada no tópico {topic} (pattern={payload['pattern']})."
    except httpx.HTTPError as exc:
        # Fallback: fila local para /wearable/sync drenar depois.
        path = _persist("vibrate", payload)
        return f"MQTT indisponível ({exc}); vibração enfileirada em {path.name}."
