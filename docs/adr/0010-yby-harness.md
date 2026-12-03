# ADR 0010 — Harness YBY para desenvolvimento com agentes

**Escopo:** stack/infraestrutura (yby-core)

- Status: Proposto
- Data: 2026-12-03
- Fase: planejamento (scaffold documental; sem plugins instalados)
- Numeração: **0010** (0007 Core/SEED; 0008 Nod; 0009 Jev — PRs abertos)

## Contexto

O ecossistema YBY (produto, `yby-core`, `yby-seed`, wearable) precisa de
consistência quando humanos e agentes de código (Cursor, Claude Code, etc.)
alteram o sistema. Repositórios da Anthropic mostram padrões úteis
(skills, hooks, plugins, pre-flight, evals), mas são canônicos para o
ecossistema Claude — não para o YBY local-first.

Copiar configs, marketplaces ou plugins oficiais traria risco de:

- permissões implícitas e telemetria;
- browser/computer-use em modo privado;
- skills que “concedem” autoridade sem HITL;
- dependência de APIs cloud no caminho padrão.

Consistência obrigatória com ADR 0001, 0003, 0005, 0006, e com os ADRs
abertos 0007 (Core fino / SEED runtime), 0008 (Nod = referência; telemetria
off; HITL HIGH/CRITICAL), 0009 (Jev opcional).

## Decisão

1. Criar um **harness YBY próprio**, documentado e modular, inspirado em
   *ideias* (não em cópias) dos repos Anthropic.
2. Ancorar o harness em `yby-core` sob `.claude/` + `docs/yby-harness.md`,
   com espelhamento conceitual para Cursor (`AGENTS.md` / skills) sem
   instalar marketplaces.
3. Skills **nunca** concedem permissão automática (`auto_approve` proibido);
   HITL e `src/safety` (SEED) / políticas futuras (core) mandam.
4. Telemetria default off; modo privado sem browser agent.
5. Hooks nesta fase são **apenas designs**; sem execução, sem egress, sem
   auto-approve; desativação = não instalar / remover opt-in.
6. Nesta entrega: apenas docs + stubs markdown. Sem deps, sem Compose,
   sem runtime, sem merge, sem secrets.

Detalhe: [docs/yby-harness.md](../yby-harness.md).

## Consequências

- Agentes passam a ter um mapa estável de skills/hooks/commands YBY.
- SEED continua dono do runtime de skills executáveis; core orquestra.
- Evolução futura pode preencher stubs e adicionar hooks reais com
   aprovação explícita por fase (H4+).
