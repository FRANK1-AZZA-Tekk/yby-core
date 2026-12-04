"""Contrato MQTT Watch: tópicos core ⊆ SoT seed (WATCH_CONTRACTS)."""

from __future__ import annotations

from app.policy.approval import mqtt_topic_allowed
from app.watch_topics import (
    CANONICAL_WATCH_TOPICS,
    TOPIC_AUDIO_STATE,
    TOPIC_TWATCH_CMD,
    TOPIC_TWATCH_TELEMETRY,
    TOPIC_TWATCH_VOICE,
    TOPIC_WATCH_VIBRATE_LEGACY,
)


def test_canonical_topics_match_seed_watch_contracts():
    assert TOPIC_AUDIO_STATE == "yby/audio/state"
    assert TOPIC_TWATCH_CMD == "yby/nodes/twatch/cmd"
    assert TOPIC_TWATCH_TELEMETRY == "yby/nodes/twatch/telemetry"
    assert TOPIC_TWATCH_VOICE == "yby/nodes/twatch/voice"
    assert CANONICAL_WATCH_TOPICS == frozenset(
        {
            TOPIC_AUDIO_STATE,
            TOPIC_TWATCH_CMD,
            TOPIC_TWATCH_TELEMETRY,
            TOPIC_TWATCH_VOICE,
        }
    )


def test_canonical_topics_pass_default_allowlist():
    patterns = ["yby/#"]
    for topic in CANONICAL_WATCH_TOPICS:
        assert mqtt_topic_allowed(topic, patterns), topic


def test_legacy_vibrate_alias_documented():
    assert TOPIC_WATCH_VIBRATE_LEGACY == "yby/watch/vibrate"
    assert mqtt_topic_allowed(TOPIC_WATCH_VIBRATE_LEGACY, ["yby/#"])


def test_vibrate_watch_publishes_canonical_topic(monkeypatch):
    posts: list[dict] = []

    class _Resp:
        def raise_for_status(self) -> None:
            return None

    def fake_post(url, json=None, timeout=5.0):  # noqa: A002
        posts.append({"url": url, "json": json, "timeout": timeout})
        return _Resp()

    monkeypatch.setattr("app.tools.voice_tools.httpx.post", fake_post)
    from app.tools.voice_tools import vibrate_watch

    result = vibrate_watch.invoke({"pattern": "short", "message": "ping"})
    assert "yby/nodes/twatch/cmd" in result
    assert posts, "esperava ao menos um POST MQTT"
    assert posts[0]["json"]["topic"] == TOPIC_TWATCH_CMD
    payload = posts[0]["json"]["payload"]
    assert payload["command"] == "haptic_pulse"
    assert payload["accent_color"] == "#FFFFFF"
    # Dual-publish legado
    assert any(p["json"]["topic"] == TOPIC_WATCH_VIBRATE_LEGACY for p in posts)
