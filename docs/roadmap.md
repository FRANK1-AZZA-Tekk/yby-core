# Roadmap — YBY Core

## Fase 1 — Base Docker (esta entrega)

- Compose com Ollama, Open WebUI, SearXNG, Vane, Open Notebook, Mem0, n8n
- Scripts, healthchecks, backup, ADRs, modo privado total

## Fase 2 — Memória

- Documentar fluxo completo em `docs/memoria.md`
- Evitar duplicação Open WebUI / Mem0 / Open Notebook
- Gateway só se Mem0 não bastar

## Fase 3 — Pesquisa e RAG

- Classificação de intenção
- Personas YBY em `config/open-webui/personas/`
- Roteamento: Notebook vs Vane vs Mem0 vs n8n

## Fase 3.25 — Harness de agentes (dev)

- Planejamento: [ADR 0008](adr/0008-yby-harness.md) e [yby-harness.md](yby-harness.md)
- Scaffold `.claude/` (skills/agents/hooks/commands) **sem** instalar plugins
- Skills nunca auto-aprovam; privado sem browser agent; telemetria off
- Evals de prompt locais em `docs/evals/` (fases H2+)

## Fase 4 — Automações

- Workflows n8n exportáveis (lembrete, ideia, reunião, backup, health…)
- Cloud (Gmail/Calendar) só com autorização explícita

## Fase 5 — Voz local

- STT / TTS locais
- Integração inicial com Open WebUI
- Política de voz em `docs/seguranca.md`

## Fase 6 — Wearable (referência)

- ESP32 como **cliente fino** (áudio, UI, transporte)
- Doc `docs/wearable.md`
- Processamento no YBY Core

## Fase 7 — Segurança e acesso remoto

- Rede local reforçada
- VPN (ex.: Tailscale) opcional
- Sem exposição direta de serviços à internet pública

## Princípios permanentes

1. Function over Form
2. Mem0 ≠ RAG
3. n8n = mãos
4. Wearable = cliente fino
5. Modo privado total disponível
6. Toda decisão relevante vira ADR
7. Skills nunca concedem permissão automática
8. Telemetria default off; privado sem browser agent
