from __future__ import annotations

import json

import httpx
from langchain_core.tools import tool

from app.policy.approval import mqtt_topic_allowed
from app.settings import get_settings


@tool
def publish_mqtt(topic: str, payload: dict) -> str:
    """Publica uma mensagem JSON em um tópico MQTT do YBY (allowlist obrigatória)."""
    settings = get_settings()
    if not mqtt_topic_allowed(topic, settings.mqtt_allow_patterns):
        return (
            f"Erro: tópico '{topic}' fora da allowlist "
            f"{settings.mqtt_allow_patterns}."
        )
    encoded = json.dumps(payload, ensure_ascii=False)
    if len(encoded) > 8192:
        return "Erro: payload MQTT excede 8KB."

    response = httpx.post(
        settings.mqtt_http_url,
        json={"topic": topic, "payload": payload},
        timeout=10,
    )
    response.raise_for_status()
    return f"Mensagem publicada em {topic}."
