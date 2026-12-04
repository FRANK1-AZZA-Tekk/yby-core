# ADR 0006 — Wearable como cliente fino

**Escopo:** stack/infraestrutura (yby-core)

- Status: Aceito
- Data: 2026-12-02
- Fase: 1 (decisão) / 6 (implementação de referência)

## Contexto

O wearable YBY (ESP32) tem energia, CPU e memória limitadas.

## Decisão

Tratar o wearable como **cliente fino**:

- Captura áudio após ativação explícita
- Exibe estado / UI simples
- Transmite ao **PC Hub** (cérebro local)
- Processamento pesado (STT, LLM, TTS, memória, automações) fica no servidor local

### Adendo (2026-12-04) — hub vs orch

| Papel | Dono | Nota |
|---|---|---|
| Firmware / LVGL / BLE / energia | **yby-watch** | Sem LLM/DB/agent no device |
| Contratos hub-side MQTT/Pydantic (SoT) | **yby-seed** | [WATCH_CONTRACTS.md](https://github.com/FRANK1-AZZA-Tekk/yby-seed/blob/main/docs/WATCH_CONTRACTS.md) + D16 |
| Hub Watch (schemas, bridge futura, cockpit) | **yby-seed** | PC Hub = seed |
| `/wearable/*` + tools MQTT no LangGraph | **yby-core** `app/` | Orquestrador experimental — **não** substitui o hub seed |
| Tópicos canônicos | `yby/nodes/twatch/*`, `yby/audio/state` | Alias legado `yby/watch/*` só com ponte documentada |

## Consequências

- Firmware permanece enxuto.
- Privacidade: sem gravação contínua por padrão.
- Detalhes de hardware ficam em `docs/roadmap.md` e, na Fase 6, `docs/wearable.md`.
- Agents e PRs não devem tratar `app/wearable` como SoT de contrato Watch.
