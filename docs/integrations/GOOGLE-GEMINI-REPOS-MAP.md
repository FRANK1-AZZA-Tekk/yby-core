# Mapa Gemini/Google → yby-core (espelho)

**SoT detalhado:** [yby-seed `docs/integrations/GOOGLE-GEMINI-REPOS-MAP.md`](https://github.com/FRANK1-AZZA-Tekk/yby-seed/blob/main/docs/integrations/GOOGLE-GEMINI-REPOS-MAP.md).

## Decisões locais (core)

- Orquestração SoT = **LangGraph** em `app/graph.py` (não ADK, não AX).
- HITL em código; skills `auto_approve: false`.
- A2A/A2UI: estudo — ver [ADR 0011](../adr/0011-a2a-a2ui-nao-migrar.md).
- MCP browser / Workspace / Vertex: **não** no path do orquestrador offgrid.

## Top 3 (mesmo do seed)

1. agent-skills (metodologia)
2. chrome-devtools-mcp (dev cockpit; não runtime core)
3. elephant-goldfish-model (review fresco de ADRs/specs)
