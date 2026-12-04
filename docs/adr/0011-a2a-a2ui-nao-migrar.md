# ADR 0011 — Não migrar orch para ADK/AX; A2A/A2UI só estudo (cockpit)

**Escopo:** stack/infraestrutura (yby-core)

- Status: Aceito
- Data: 2026-12-04
- Relacionados: 0006 (wearable fino), 0007 (Core↔SEED), 0010 (harness)

## Contexto

Os projetos Google **A2A**, **ADK (Python)**, **AX** e **A2UI** oferecem protocolo agent-to-agent, kit de agentes, runtime cluster e UI generativa JSON. O YBY já orquestra com **LangGraph + FastAPI** em `app/`, HITL em código, e o watch é cliente fino LVGL.

Migrar agora custaria reescrever tools/policy/checkpointer, aumentaria dependência cloud e conflitaria com offline-first (D12 / ADR 0005).

## Decisão

1. **Manter LangGraph** como SoT de orquestração no core. Não migrar para ADK nem AX no MVP.
2. **A2A:** estudar Agent Cards / opacidade / tasks como *inspiração* para documentar a API Core↔clientes. Sem SDK A2A no path de produção até ADR futuro + aceite.
3. **A2UI:** se um dia, apenas **cockpit web** com catálogo fechado YBY (panel, button, status-row → Base UI + tokens). **Proibido** no watch (sem React/LVGL A2UI).
4. **gemini-cli / google/skills GCP / Workspace:** fora do orquestrador offgrid.
5. Skills e docs podem citar esses repos; **sem copiar código** e sem install sem auditoria.

Mapa: [../integrations/GOOGLE-GEMINI-REPOS-MAP.md](../integrations/GOOGLE-GEMINI-REPOS-MAP.md).

## Consequências

- Clareza para agentes: não “trocar o motor” por moda Google.
- Espaço para capability card HTTP futuro sem amarrar ao protocolo A2A ainda.
- Watch permanece thin client (ADR 0006).
