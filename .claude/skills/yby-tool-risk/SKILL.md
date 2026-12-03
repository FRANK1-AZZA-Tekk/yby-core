---
name: yby-tool-risk
description: Classificar risco das tools do orquestrador yby-core e exigir controles adequados.
version: 0.1.0
---

# Risco de ferramentas (`app/tools`)

| Tool | Risco | Controle |
|---|---|---|
| `read_yby_file` | Médio (PII) | Allowlist `~/yby`; não reenviar a cloud |
| `write_yby_file` | Alto | HITL futuro; path check |
| `platformio_build` | Médio | Path + `platformio.ini` |
| `publish_mqtt` | Alto | HITL; payload mínimo |
| `search_yby_memory` | Alto (pessoal) | Só local; nunca Jev |

Inspiração (não cópia): hold-before-risk. Implementação de hold fica em
política/SEED — não em plugin de IDE.
