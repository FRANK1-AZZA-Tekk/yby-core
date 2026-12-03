---
name: yby-core-orient
description: Orientar agentes no yby-core — Compose Fase 1 vs app/ orquestrador, ADRs, redes Docker, portas localhost.
version: 0.1.1
auto_approve: false
---

# YBY Core — orientação

## Quando usar

Antes de editar o repositório ou quando o caminho entre UI, memória e
orquestrador estiver ambíguo.

## Mapa rápido

1. **Compose (Fase 1):** Ollama, Open WebUI, SearXNG, Vane, Open Notebook,
   Mem0, n8n, Qdrant, SurrealDB — portas só `127.0.0.1`.
2. **`app/`:** FastAPI + LangGraph — **fora** do Compose; experimental.
3. **ADRs:** `docs/adr/` — Mem0 ≠ RAG, n8n = mãos, privado total, wearable fino.
4. **Harness:** `docs/yby-harness.md` e esta pasta `.claude/`.

## Segurança

- **Nunca auto-aprova** ações (`auto_approve: false`).
- **Permitido:** leitura de docs/código; sugerir `./scripts/healthcheck.sh`.
- **Proibido:** write/MQTT/pio/shell/browser; editar Compose sem ADR+humano;
  acessar Mem0/credenciais; aprovar HIGH/CRITICAL.
- **HITL:** qualquer mudança de rede, portas ou secrets → humano.
- Ver [_COMMON_SECURITY.md](../_COMMON_SECURITY.md).

## Regras

- Diff mínimo; Function over Form.
- Não expor portas; não commitar `.env`.
- Ler `docs/arquitetura.md` e `docs/seguranca.md` antes de mudanças de rede/dados.
