# Orquestrador FastAPI / LangGraph (`app/`)

Versão do app: **0.4.0**. Princípio: Function over Form. Ver [ADR 0007](adr/0007-core-orquestrador-seed-runtime.md).

## Endpoints

| Método | Path | Função |
|---|---|---|
| GET | `/health` | liveness |
| POST | `/chat` | turno síncrono + `thread_id` |
| POST | `/chat/stream` | SSE (tokens, tools, `approval_required`) |
| POST | `/approvals/{thread_id}` | resume HITL |
| POST | `/voice/turn` | transcript ASR → resposta (+ texto TTS) |
| POST | `/wearable/notify` | fila de notificações |
| POST | `/wearable/confirm` | confirmation sheet → approve/deny |
| POST | `/wearable/sync` | estado LINKED/OFFLINE + drain |

Auth opcional: `YBY_REQUIRE_AUTH=true` + header `X-API-Token` / Bearer.

## Grafo

```text
START → route → agent ⇄ gate_tools → tools → agent → finalize → END
                      └ interrupt (HITL) ─┘
```

- `route`: `RouteDecision` (LLM local ou heurística `YBY_ROUTER_MODE=heuristic`)
- `gate_tools`: write / pio / MQTT / n8n exigem aprovação
- checkpointer: `MemorySaver` (trocar por Postgres depois)

## Ports

- `app/ports/memory.py` → Mem0
- `app/ports/knowledge.py` → Open Notebook / Qdrant knowledge
- `app/ports/search.py` → SearXNG

## Voz (3 tools)

- `create_reminder` — local + webhook n8n opcional (low)
- `create_calendar_event` — HITL high
- `vibrate_watch` — MQTT canônico `yby/nodes/twatch/cmd` (`haptic_pulse`); alias legado `yby/watch/vibrate` só em dual-publish transitório (SoT: seed WATCH_CONTRACTS)

Audit append-only: `~/yby/logs/audit.jsonl` ou `YBY_AUDIT_LOG_PATH`.

## Subir só o orquestrador

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# stack Docker (opcional): ./scripts/start.sh
YBY_ROUTER_MODE=heuristic uvicorn app.main:app --host 127.0.0.1 --port 8000
pytest
```
