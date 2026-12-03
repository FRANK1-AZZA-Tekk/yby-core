---
name: yby-wearable-thin-client
description: Tratar ESP32/YBY Watch como cliente fino — áudio/UI/transporte; cérebro no PC.
version: 0.1.1
auto_approve: false
---

# Wearable = cliente fino

## Quando usar

Firmware, BLE, LVGL, MQTT no relógio, wake word, energia.

## Regras

1. Sem LLM pesado no device.
2. Áudio só após ativação explícita; sem gravação contínua por padrão.
3. Processamento STT/LLM/TTS/memória no YBY Core (PC).
4. MCP/tools sensíveis exigem confirmação (docs OS / engineering standards).

## Segurança

- **Nunca auto-aprova.**
- **Permitido:** aconselhar arquitetura/energia/BLE; ler specs.
- **Proibido:** `platformio_build`/flash sem humano; `publish_mqtt` sem HITL;
  shell; browser; acessar voz bruta/credenciais; alterar Compose.
- **HITL:** qualquer build/flash, tópico MQTT novo, mudança de permissões.
- Ver [_COMMON_SECURITY.md](../_COMMON_SECURITY.md).

Ref: ADR 0006, `docs/yby-os-architecture-v0.2.md`.
