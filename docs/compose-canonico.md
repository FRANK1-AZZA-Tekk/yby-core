# Docker Compose canônico

**Este repositório (`yby-core`) é a única fonte de verdade do Docker Compose do ecossistema YBY.**

- Arquivo: [`docker-compose.yml`](../docker-compose.yml)
- Entrypoints: `./scripts/install.sh`, `./scripts/start.sh`, `./scripts/start.sh --private`
- Produto/ADRs: repositório [YBY](https://github.com/FRANK1-AZZA-Tekk/YBY)

## O que isso implica

1. **Não** trate Compose em `YBY`, `yby-seed-local`, `FRANK_ZER0` ou forks como oficiais.
2. Mudanças de portas/serviços/imagens acontecem **aqui**, com atualização de `docs/instalacao.md` e ADRs quando necessário.
3. Benchmarks e experimentos (ex.: yby-seed-local) podem ter Compose auxiliar, mas devem declarar **deprecated / não canônico** e apontar para este.

## Serviços (Fase 1)

Ver [README](../README.md) e [instalacao.md](instalacao.md). Portas apenas em `127.0.0.1`.

## Fronteira Core ↔ SEED

| Camada | Onde | Nota |
|---|---|---|
| Compose / Mem0 / RAG / n8n | **yby-core** | stack local |
| CLI `ask` / safety / vault / voz local | **yby-seed** | o `ask` **não** depende do Core hoje |
| Firmware | **yby-watch** | nunca sobe LLM/browser |
| Integração futura | API / processo / MQTT | sem absorver árvores (SEED D7) |

Runtime safety permanece no SEED. Policies/HITL de orquestração (PR #3) não substituem `src/safety`. Jev/Nod: docs/flags off até aceite explícito (PRs #4/#6).

## Relação com privacidade

- Modo privado: [ADR 0005](adr/0005-modo-privado-total.md)
- Nod / telemetria / browser agent: ADR 0008 (PR #4) — Nod **fora** deste Compose
