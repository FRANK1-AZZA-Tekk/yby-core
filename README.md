# YBY Core

Assistente pessoal de IA **local-first**, modular e privado.
A Fase 1 entrega o **cérebro em Docker Compose** no seu PC ou mini-PC.

Princípio: **Function over Form**.

## Ecossistema YBY

SEED executa local; Core orquestra stack/HITL; Watch é cliente fino;
YBY documenta o produto; o resto é arquivo.

| Tipo | Fonte canônica |
|---|---|
| Visão / roadmap macro | YBY |
| ADRs de fronteira (produto) | YBY/docs/adr/ |
| ADRs de stack / Compose / Mem0 | yby-core/docs/adr/ |
| Runtime / skills / voz / safety | yby-seed |
| Orquestração / HITL / integração | yby-core |
| Firmware | yby-watch |
| Benchmarks | yby-seed-local |
| Histórico | docs/historical/ do dono |
| Decisões runtime D1–D15 | yby-seed/DECISIONS.md |

### Repositórios

| Repo | Papel |
|---|---|
| [YBY](https://github.com/FRANK1-AZZA-Tekk/YBY) | Produto / ADRs de fronteira |
| **yby-core** (este) | **Compose canônico** + orch/HITL |
| [yby-seed](https://github.com/FRANK1-AZZA-Tekk/yby-seed) | CLI `ask`, safety, vault, voz local, **hub Watch** (contratos MQTT) |
| [yby-watch](https://github.com/FRANK1-AZZA-Tekk/yby-watch) | Firmware (cliente fino) |
| [yby-seed-local](https://github.com/FRANK1-AZZA-Tekk/yby-seed-local) | Benchmarks (Compose local deprecated) |

ADRs de **stack** neste repo: [0001](docs/adr/0001-mem0-nao-e-rag.md)–[0011](docs/adr/0011-a2a-a2ui-nao-migrar.md) (índice em [docs/adr/README.md](docs/adr/README.md)). ADRs de **produto/fronteira**: [YBY/docs/adr](https://github.com/FRANK1-AZZA-Tekk/YBY/tree/main/docs/adr) — números iguais **não** são o mesmo documento.

Compose SoT: [docs/compose-canonico.md](docs/compose-canonico.md). O `ask` do SEED **não** depende deste Compose hoje. Hub Watch = **yby-seed** ([WATCH_CONTRACTS](https://github.com/FRANK1-AZZA-Tekk/yby-seed/blob/main/docs/WATCH_CONTRACTS.md)); `app/wearable` aqui é orch experimental (ADR 0006 adendo).


## O que sobe na Fase 1

| Serviço | Função | URL local |
|---|---|---|
| Ollama | LLMs locais | http://127.0.0.1:11434 |
| Open WebUI | Chat principal | http://127.0.0.1:3000 |
| SearXNG | Busca privada | http://127.0.0.1:8080 |
| Vane | Pesquisa com citações | http://127.0.0.1:3001 |
| Open Notebook | Base de conhecimento / RAG | http://127.0.0.1:8502 |
| Mem0 | Memória pessoal (não é RAG) | http://127.0.0.1:8888 |
| n8n | Automações (mãos do YBY) | http://127.0.0.1:5678 |

Apoio oficial: **Qdrant** (Mem0) e **SurrealDB** (Open Notebook).

> **Aviso:** não exponha essas portas diretamente à internet. Use só localhost/LAN
> confiável. Acesso remoto seguro fica para a Fase 7 (VPN).

## Início rápido

```bash
./scripts/install.sh
./scripts/start.sh
./scripts/healthcheck.sh
# Esperado: 10 ok (com Vane) ou 9 ok + 1 skip (modo privado)
```

Baixe os modelos:

```bash
docker compose exec ollama ollama pull qwen2.5:3b-instruct-q4_K_M
docker compose exec ollama ollama pull nomic-embed-text
```

### Modo privado total

Sem pesquisa web, sem Vane, só modelos locais:

```bash
./scripts/start.sh --private
```

### Parar / atualizar / backup

```bash
./scripts/stop.sh
./scripts/update.sh
./scripts/backup.sh --stop-stack
```

## Decisões importantes

- [Mem0 ≠ RAG](docs/adr/0001-mem0-nao-e-rag.md)
- [Open Notebook = KB](docs/adr/0002-open-notebook-kb.md)
- [n8n = mãos](docs/adr/0003-n8n-como-maos.md)
- [Vane + SearXNG](docs/adr/0004-vane-searxng.md)
- [Modo privado total](docs/adr/0005-modo-privado-total.md)
- [Wearable cliente fino](docs/adr/0006-wearable-cliente-fino.md)
- [Nod, privacidade e limites](docs/adr/0008-nod-privacidade-e-limites-do-yby.md)
- [Jev opcional — decisões tipadas](docs/adr/0009-jev-camada-opcional-decisoes.md)
- [Harness YBY (agentes)](docs/adr/0010-yby-harness.md)

## Documentação

- [Compose canônico](docs/compose-canonico.md)
- [Arquitetura](docs/arquitetura.md)
- [Checklist de segurança](SECURITY.md)
- [Instalação](docs/instalacao.md)
- [Modelos](docs/modelos.md)
- [Segurança](docs/seguranca.md)
- [Backup](docs/backup.md)
- [Roadmap](docs/roadmap.md)
- [Harness YBY](docs/yby-harness.md)
- [Plano integração Jev (opcional)](docs/jev-integration-plan.md)
- Docs de produto (watch/voice): [docs/yby-product-brief-v0.1.md](docs/yby-product-brief-v0.1.md), [docs/yby-os-architecture-v0.2.md](docs/yby-os-architecture-v0.2.md), [docs/yby-voice-v0.1.md](docs/yby-voice-v0.1.md)

## Orquestrador LangGraph (`app/`)

API fina que fala com a stack Docker (Mem0, Qdrant, SearXNG, Open Notebook).
Não substitui o Open WebUI; serve HITL, voz (texto) e wearable.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
YBY_ROUTER_MODE=heuristic uvicorn app.main:app --host 127.0.0.1 --port 8000
pytest
```

Docs: [orquestrador.md](docs/orquestrador.md) · [memoria.md](docs/memoria.md) · [ADR 0007](docs/adr/0007-core-orquestrador-seed-runtime.md)

## n8n — importar workflows

Na Fase 1 a pasta `config/n8n/workflows/` está reservada.
Quando houver JSONs (Fase 4): Open WebUI não se aplica — abra o n8n →
**Import from File** → selecione o JSON. Credenciais só na UI.

## Orquestrador FastAPI (`app/`)

O código LangGraph/FastAPI existente permanece para evolução futura.
Não faz parte do Compose da Fase 1. Para experimentá-lo:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # se ainda não existir stack .env, use o exemplo legado com cuidado
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

## GPU NVIDIA (opcional)

```bash
cp docker-compose.override.yml.example docker-compose.override.yml
./scripts/start.sh
```

## Licença e contribuição

Projeto em evolução gradual. Prefira mudanças pequenas, testáveis e documentadas
com ADR quando a decisão for estrutural.
