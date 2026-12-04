# ADRs de stack — yby-core

Decisões de **infraestrutura / Compose / orquestração**. ADRs de **produto/fronteira** vivem em [YBY/docs/adr](https://github.com/FRANK1-AZZA-Tekk/YBY/tree/main/docs/adr).

**Escopo desta árvore:** stack/infraestrutura (yby-core).

## Índice cruzado

| Árvore | Repositório | Escopo |
|---|---|---|
| Produto / fronteira | [YBY/docs/adr/](https://github.com/FRANK1-AZZA-Tekk/YBY/tree/main/docs/adr) | Visão, produto, limites, decisões de negócio |
| Stack / infraestrutura | **yby-core/docs/adr/** (este) | Compose, Mem0, n8n, Jev, harness, orquestração |

### Regras

- Números iguais **não** são o mesmo documento — cite sempre o repositório (`YBY/docs/adr/000X-…` vs `yby-core/docs/adr/000X-…`).
- ADRs de produto ficam no YBY; ADRs de stack ficam aqui.
- Não mover ADRs entre árvores; não renumerar ADRs existentes.

## Índice (stack)

| ADR | Título | Status |
|---|---|---|
| [0001](0001-mem0-nao-e-rag.md) | Mem0 ≠ RAG | Aceito |
| [0002](0002-open-notebook-kb.md) | Open Notebook como KB | Aceito |
| [0003](0003-n8n-como-maos.md) | n8n como mãos | Aceito |
| [0004](0004-vane-searxng.md) | Vane + SearXNG | Aceito |
| [0005](0005-modo-privado-total.md) | Modo privado total | Aceito |
| [0006](0006-wearable-cliente-fino.md) | Wearable cliente fino | Aceito |
| [0007](0007-core-orquestrador-seed-runtime.md) | Fronteira Core orquestrador ↔ SEED runtime | Aceito |
| [0008](0008-nod-privacidade-e-limites-do-yby.md) | Nod como referência; privacidade/HITL/limites | Aceito |
| [0009](0009-jev-camada-opcional-decisoes.md) | Jev opcional (decisões tipadas) | Aceito |
| [0010](0010-yby-harness.md) | Harness YBY (agentes) | Aceito |
| [0011](0011-a2a-a2ui-nao-migrar.md) | Não migrar ADK/AX; A2A/A2UI estudo (cockpit) | Aceito |

Mapa Gemini/Google: [../integrations/GOOGLE-GEMINI-REPOS-MAP.md](../integrations/GOOGLE-GEMINI-REPOS-MAP.md).

## Colisões de numeração (produto ≠ stack)

| Nº | Produto (YBY) | Stack (yby-core) |
|---|---|---|
| 0001 | [Repositórios canônicos](https://github.com/FRANK1-AZZA-Tekk/YBY/blob/main/docs/adr/0001-repositorios-canonicos.md) | [Mem0 ≠ RAG](0001-mem0-nao-e-rag.md) |
| 0002 | [Fontes de verdade](https://github.com/FRANK1-AZZA-Tekk/YBY/blob/main/docs/adr/0002-fontes-de-verdade.md) | [Open Notebook KB](0002-open-notebook-kb.md) |
| 0003 | [Compose canônico (decisão de produto)](https://github.com/FRANK1-AZZA-Tekk/YBY/blob/main/docs/adr/0003-docker-compose-canonico.md) | [n8n como mãos](0003-n8n-como-maos.md) |
| 0004 | [Memória tripartite](https://github.com/FRANK1-AZZA-Tekk/YBY/blob/main/docs/adr/0004-memoria-tripartite.md) | [Vane + SearXNG](0004-vane-searxng.md) |
| 0005 | [Fronteira Core × SEED](https://github.com/FRANK1-AZZA-Tekk/YBY/blob/main/docs/adr/0005-fronteira-core-seed.md) | [Modo privado total](0005-modo-privado-total.md) |
| 0006 | [yby-watch canônico](https://github.com/FRANK1-AZZA-Tekk/YBY/blob/main/docs/adr/0006-yby-watch-canonico.md) | [Wearable cliente fino](0006-wearable-cliente-fino.md) |
| 0008 | [Telemetria default off](https://github.com/FRANK1-AZZA-Tekk/YBY/blob/main/docs/adr/0008-telemetria-default-off.md) | [Nod / privacidade / limites](0008-nod-privacidade-e-limites-do-yby.md) |
| 0009 | [Browser agent fora do privado](https://github.com/FRANK1-AZZA-Tekk/YBY/blob/main/docs/adr/0009-browser-agent-fora-privado.md) | [Jev opcional](0009-jev-camada-opcional-decisoes.md) |

Temas relacionados (sem colisão de número útil): YBY [0007 Nod](https://github.com/FRANK1-AZZA-Tekk/YBY/blob/main/docs/adr/0007-nod-referencia.md) ↔ Core 0008; Core 0010 só existe na árvore stack.

Colisão útil: produto YBY [0005 fronteira Core×SEED](https://github.com/FRANK1-AZZA-Tekk/YBY/blob/main/docs/adr/0005-fronteira-core-seed.md) ↔ stack [0007](0007-core-orquestrador-seed-runtime.md) (documentos distintos).

Data do índice cruzado: 2026-12-04.
