# ADR 0007 — Core orquestrador fino; SEED = runtime local

- Status: Aceito
- Data: 2026-12-02
- Fase: app/ (pós Docker Fase 1)

## Contexto

Há tensão entre:

- Docs de OS / voz que apontam memória e safety para **YBY SEED**
- README do Core que apresenta o LangGraph em `app/` como orquestrador unificado
- Stack Docker da Fase 1 (Ollama, Mem0, Qdrant, Open Notebook, n8n, …) já versionada neste repo

Sem decisão explícita, memória e roteamento duplicam contratos entre repos.

## Decisão (opção A)

1. **YBY Core (`app/`)** é o **orquestrador HTTP fino**: classifica, aplica policy/HITL,
   chama ports e devolve resultado. Não embute SDKs pesados de RAG/safety.
2. **Serviços Docker** neste repo são o **cérebro local** (modelos, memória pessoal,
   KB, busca, automações). Core consome-os por URL (`MEM0_URL`, `QDRANT_URL`, …).
3. **YBY SEED** permanece o **runtime CLI / safety / RAG de projeto** no sibling
   `yby-seed`. Core não reimplementa o engine do SEED; integra via ports quando
   necessário.
4. Wearable e gateway são **clientes** do Core (APIs notify/confirm/sync), não o Mind.

## Consequências

- Ports tipadas em `app/ports/` — zero hardcode de Mem0/Open Notebook no grafo.
- Mem0 ≠ RAG (ADR 0001) permanece válido dentro do Core.
- Aprovação humana é código (`app/policy/`), não só prompt.
- SEED e Core não competem pelo mesmo grafo LangGraph.
