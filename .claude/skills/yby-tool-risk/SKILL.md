---
name: yby-tool-risk
description: Classificar risco das tools do orquestrador yby-core e exigir controles adequados.
version: 0.1.1
auto_approve: false
---

# Risco de ferramentas (`app/tools`)

## Definition of Done

- Matriz de risco citada; skill **não** invoca tools de efeito.
- `auto_approve` permanece `false`.
- Evidência: classificação alinhada a `app/policy` / HITL.

| Tool | Risco | Controle |
|---|---|---|
| `read_yby_file` | Médio (PII) | Allowlist `~/yby`; não reenviar a cloud |
| `write_yby_file` | Alto / HIGH | HITL; path check — **skill não executa** |
| `platformio_build` | Médio–Alto | Path + HITL humano para flash |
| `publish_mqtt` | Alto / HIGH | HITL; payload mínimo — **skill não executa** |
| `search_yby_memory` | Alto (pessoal) | Só local; nunca Jev; skill não exfiltra |

## Segurança

- **Nunca auto-aprova.**
- **Permitido:** documentar matriz de risco; sugerir deny/HITL.
- **Proibido para esta skill:** invocar write, MQTT, pio, shell; aprovar ações;
  acessar Mem0/credenciais; browser; mudar Compose.
- **HITL:** write, MQTT, shell, flash, cloud, delete.
- Ver [_COMMON_SECURITY.md](../_COMMON_SECURITY.md).

Inspiração (não cópia): hold-before-risk. Hold real = SEED/core, não plugin IDE.
