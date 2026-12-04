"""Tópicos MQTT Watch alinhados ao SoT yby-seed WATCH_CONTRACTS (D16).

SoT: https://github.com/FRANK1-AZZA-Tekk/yby-seed/blob/main/docs/WATCH_CONTRACTS.md
"""

from __future__ import annotations

TOPIC_AUDIO_STATE = "yby/audio/state"
TOPIC_TWATCH_TELEMETRY = "yby/nodes/twatch/telemetry"
TOPIC_TWATCH_CMD = "yby/nodes/twatch/cmd"
TOPIC_TWATCH_VOICE = "yby/nodes/twatch/voice"

# Alias legado (dual-publish transitório). Não usar em código novo como destino único.
TOPIC_WATCH_VIBRATE_LEGACY = "yby/watch/vibrate"

CANONICAL_WATCH_TOPICS: frozenset[str] = frozenset(
    {
        TOPIC_AUDIO_STATE,
        TOPIC_TWATCH_TELEMETRY,
        TOPIC_TWATCH_CMD,
        TOPIC_TWATCH_VOICE,
    }
)
