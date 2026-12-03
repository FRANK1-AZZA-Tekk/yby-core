# ADR 0005 — Modo privado total

**Escopo:** stack/infraestrutura (yby-core)

- Status: Aceito
- Data: 2026-12-02
- Fase: 1

## Contexto

Notas de saúde, reuniões e dados pessoais não devem disparar pesquisa web
nem APIs em nuvem.

## Decisão

Oferecer **modo privado total**:

- `./scripts/start.sh --private` ou `YBY_PRIVATE_MODE=true`
- Desliga web search no Open WebUI
- Não sobe Vane (perfil `research`)
- Mantém apenas modelos/serviços locais (Ollama, Mem0, Open Notebook, n8n local)

## Consequências

- Menos superfície de vazamento.
- Sem resultados atualizados da web nesse modo (esperado).

Extensão de limites (browser agent, telemetria, Nod como referência apenas):
ver [ADR 0008](0008-nod-privacidade-e-limites-do-yby.md).
