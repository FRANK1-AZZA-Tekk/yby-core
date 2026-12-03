# Arquitetura — YBY Core (Fase 1)

Princípio: **Function over Form**. Local-first, modular, privado.

## Visão geral

```text
Usuário (navegador na LAN / localhost)
        │
        ├─ Open WebUI        chat + histórico curto
        ├─ Vane              pesquisa com citações (perfil research)
        ├─ Open Notebook     base de conhecimento / RAG de docs
        └─ n8n               automações (mãos)
                │
        ┌───────┴────────┐
        │   yby-backend  │
        │ Ollama         │
        │ SearXNG        │
        │ Mem0 + Qdrant  │  ← memória pessoal (NÃO é RAG)
        │ SurrealDB      │  ← DB do Open Notebook
        └────────────────┘
```

O orquestrador FastAPI/LangGraph em `app/` **não** sobe no Compose da Fase 1.
Ele consome os serviços via ports HTTP (`MemoryPort`, `KnowledgePort`, `SearchPort`).
Detalhes: [orquestrador.md](orquestrador.md), [memoria.md](memoria.md), [ADR 0007](adr/0007-core-orquestrador-seed-runtime.md).

Camada futura de decisões tipadas (`app/decisions/`, Jev opcional): ver
[ADR 0009](adr/0009-jev-camada-opcional-decisoes.md) e
[jev-integration-plan.md](jev-integration-plan.md). Não altera o caminho
padrão nem o Compose.

## Separação de memórias

| Tipo | Onde | O que guarda |
|---|---|---|
| Curto prazo | Open WebUI | Conversa atual e histórico recente |
| Longo prazo pessoal | Mem0 (+ Qdrant) | Preferências, fatos, projetos, decisões |
| Conhecimento / RAG | Open Notebook (+ SurrealDB) | PDFs, páginas, notas técnicas, fontes |
| Operacional | n8n | Tarefas, lembretes, automações, eventos |

**Regra de ouro:** Mem0 ≠ Open Notebook. Ver [ADR 0001](adr/0001-mem0-nao-e-rag.md).

## Redes Docker

- `yby-frontend` — UIs
- `yby-backend` — Ollama, SearXNG, Mem0, Qdrant, SurrealDB
- Serviços de UI que precisam do núcleo entram nas duas redes

## Portas (somente 127.0.0.1)

| Serviço | URL local |
|---|---|
| Open WebUI | http://127.0.0.1:3000 |
| Vane | http://127.0.0.1:3001 |
| Open Notebook | http://127.0.0.1:8502 |
| Open Notebook API | http://127.0.0.1:5055 |
| n8n | http://127.0.0.1:5678 |
| SearXNG | http://127.0.0.1:8080 |
| Ollama | http://127.0.0.1:11434 |
| Mem0 API | http://127.0.0.1:8888 |
| Qdrant | http://127.0.0.1:6333 |
| SurrealDB | http://127.0.0.1:8000 |

## Modo privado total

Ver [ADR 0005](adr/0005-modo-privado-total.md), [seguranca.md](seguranca.md) e
[ADR 0008](adr/0008-nod-privacidade-e-limites-do-yby.md) (Nod como referência;
browser agent fora do privado; telemetria default off; fronteiras entre
YBY / core / seed / watch / n8n).

## Wearable

O ESP32 será cliente fino. Firmware canônico: [yby-watch](https://github.com/FRANK1-AZZA-Tekk/yby-watch). Ver [ADR 0006](adr/0006-wearable-cliente-fino.md).
O Core mantém apenas o contrato de integração; Nod é referência ([ADR 0008](adr/0008-nod-privacidade-e-limites-do-yby.md)).

## Ecossistema (fronteiras)

| Repo | Papel |
|---|---|
| [YBY](https://github.com/FRANK1-AZZA-Tekk/YBY) | Hub produto / ADRs de fronteira |
| **yby-core** (este) | Compose canônico + orch/HITL |
| [yby-seed](https://github.com/FRANK1-AZZA-Tekk/yby-seed) | CLI `ask`, safety, vault, voz |
| [yby-watch](https://github.com/FRANK1-AZZA-Tekk/yby-watch) | Firmware |
| [yby-seed-local](https://github.com/FRANK1-AZZA-Tekk/yby-seed-local) | Benches; Compose local deprecated |

Compose SoT: [compose-canonico.md](compose-canonico.md). SEED não absorve Core (D7). Integração futura por API/processo.

## Harness de agentes (dev)

Scaffold `.claude/` + [yby-harness.md](yby-harness.md) / [ADR 0010](adr/0010-yby-harness.md).
Não altera Compose nem o runtime `app/` por si só.
