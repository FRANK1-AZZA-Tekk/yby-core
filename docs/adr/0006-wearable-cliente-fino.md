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
- Transmite ao YBY Core no PC
- Processamento pesado (STT, LLM, TTS, memória, automações) fica no servidor local

## Consequências

- Firmware permanece enxuto.
- Privacidade: sem gravação contínua por padrão.
- Detalhes de hardware ficam em `docs/roadmap.md` e, na Fase 6, `docs/wearable.md`.
