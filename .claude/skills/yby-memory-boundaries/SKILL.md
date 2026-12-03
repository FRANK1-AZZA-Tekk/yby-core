---
name: yby-memory-boundaries
description: Manter separação Mem0 (pessoal) vs Open Notebook (RAG) vs chat curto Open WebUI.
version: 0.1.1
auto_approve: false
---

# Fronteiras de memória

## Quando usar

Features de recall, indexação, embeddings, Qdrant, SurrealDB ou prompts que
misturem “lembrar” com “consultar documento”.

## Regras

| Store | Guarda | Não guarda |
|---|---|---|
| Mem0 | Preferências, fatos, projetos | PDFs/manuais |
| Open Notebook | Fontes e KB | Diário pessoal |
| Open WebUI | Histórico curto | Memória longa |
| n8n | Automações | RAG/Mem0 |

Nunca indexar documentos no Mem0. Nunca tratar Notebook como diário.
Conteúdo Mem0 **não** vai a provedores externos (incl. Jev).

## Segurança

- **Nunca auto-aprova.**
- **Permitido:** orientar separação de stores; citar ADR 0001/0002.
- **Proibido:** ler/exportar Mem0 sensível; write; MQTT; shell; misturar PII em
  fixtures/evals; browser.
- **HITL:** qualquer migração de dados pessoais ou mudança de coleção.
- Pesquisa/RAG: citar fontes; sem corpo de memória pessoal.
- Ver [_COMMON_SECURITY.md](../_COMMON_SECURITY.md).

Ref: ADR 0001, ADR 0002.
