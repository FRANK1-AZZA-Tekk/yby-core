# Memória — contratos do orquestrador

Complementa [ADR 0001](adr/0001-mem0-nao-e-rag.md) e [ADR 0007](adr/0007-core-orquestrador-seed-runtime.md).

## Três memórias distintas

| Tipo | Port / serviço | Tool no Core | Não misturar com |
|---|---|---|---|
| Histórico de chat | checkpointer LangGraph (`thread_id`) | — | Mem0 / RAG |
| Memória pessoal | `MemoryPort` → Mem0 (`:8888`) | `search_yby_memory` | PDFs / manuais |
| Conhecimento / RAG | `KnowledgePort` → Open Notebook / Qdrant knowledge | `search_yby_knowledge` | preferências pessoais |

## Fluxo

1. Cliente envia `thread_id` (ou o Core gera um).
2. Checkpointer persiste `messages` da sessão.
3. Tools de memória/conhecimento passam pelas ports HTTP — o grafo não importa SDKs Mem0.
4. Escrita em Mem0 (quando habilitada) usa `MemoryPort.add` com `user_id` explícito.

## Aceite (Fase app/ memória)

- `search_yby_memory` não usa vetor zero.
- Query vai para Mem0 `/search` com header `X-API-Key`.
- Histórico sobrevive entre `/chat` na mesma `thread_id`.
