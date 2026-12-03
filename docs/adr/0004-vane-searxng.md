# ADR 0004 — Vane + SearXNG para pesquisa com citações

**Escopo:** stack/infraestrutura (yby-core)

- Status: Aceito
- Data: 2026-12-02
- Fase: 1

## Contexto

Pesquisa web privada com respostas citadas é um pilar do YBY.
Vane (ex-Perplexica) e SearXNG são a combinação documentada pelo projeto Vane.

## Decisão

- **SearXNG** como metabusca privada (`formats: html, json`).
- **Vane slim** apontando para SearXNG externo e Ollama local.
- Open WebUI também usa SearXNG para web search embutido.

## Consequências

- Sem JSON no SearXNG, Open WebUI/Vane falham com 403.
- Vane fica no perfil Compose `research` e é omitido no modo privado.
