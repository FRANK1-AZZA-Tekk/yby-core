# Harness YBY (yby-core)

Scaffold documental para agentes de desenvolvimento. **Function over Form.**

- Plano completo: [docs/yby-harness.md](../docs/yby-harness.md)
- ADR: [docs/adr/0010-yby-harness.md](../docs/adr/0010-yby-harness.md)
- Pre-flight: [PREFLIGHT.md](PREFLIGHT.md)

## Regras

1. Skills **não** concedem permissão.
2. HITL e safety ficam em código (SEED / políticas core).
3. Telemetria default off.
4. Modo privado: sem browser agent e sem cloud no caminho padrão.
5. Não instalar marketplaces Anthropic neste repositório.
6. Use `settings.example.json` como referência — não commite secrets.

## Layout

- `skills/` — procedimentos YBY
- `agents/` — papéis de revisão/implementação
- `hooks/` — contratos (sem hooks instalados nesta fase)
- `commands/` — atalhos de fluxo
