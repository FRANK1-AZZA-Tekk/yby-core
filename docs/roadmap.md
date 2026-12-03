# Roadmap — YBY Core

Princípio: **Function over Form**. Privacidade e limites do agente:
[ADR 0008](adr/0008-nod-privacidade-e-limites-do-yby.md).

## Fase 1 — Base Docker (entregue)

- Compose com Ollama, Open WebUI, SearXNG, Vane, Open Notebook, Mem0, n8n
- Scripts, healthchecks, backup, ADRs, modo privado total

## Pós-ADR 0008 — confiança local-first (Nod = referência apenas)

Nod **não** entra no Compose nem no modo privado. Browser agent **fora** do
privado. Telemetria **default off**.

### Fase A — Recibo de execução

- Audit JSONL com `proposed` / `approved` / `executed` / `failed` / `denied`
- Redação de PII (sem title/when, tokens, paths com home, webhook bruto)
- Testes automatizados do ciclo HITL para ações sensíveis (ex.: calendário)

### Fase B — Piloto de agenda simulada

- `CalendarPort` simulado
- Fixture JSON versionado
- Métricas de recall, precisão, conflito e latência
- Egress apenas loopback (Ollama local)

### Fase C — Hardening HITL

- Risk table em código
- Wearable confirm (`/wearable/confirm`)
- Allowlist MQTT
- Sandbox de arquivos e builds

### Fase D — Memória

- Testes Mem0 ≠ RAG ([ADR 0001](adr/0001-mem0-nao-e-rag.md))
- Skills ≠ permissão ([ADR 0008](adr/0008-nod-privacidade-e-limites-do-yby.md))
- Documentação de contratos (Mem0 / Open Notebook / checkpointer)

### Fase E — Firmware canônico

- Migrar código e specs para **`yby-watch`**
- Definir contrato BLE/MQTT com **yby-core**
- Manter wearable como cliente fino ([ADR 0006](adr/0006-wearable-cliente-fino.md))

### Fase F — Browser agent opcional

- Somente com **ADR separado**
- Somente **opt-in**
- **Fora** do modo privado
- Requer hardware, modelo (tools + contexto amplo) e isolamento adequados
- Nod permanece referência, não dependência do Compose

## Fase 2 — Memória (produto)

- Documentar fluxo completo em `docs/memoria.md`
- Evitar duplicação Open WebUI / Mem0 / Open Notebook
- Gateway só se Mem0 não bastar

## Fase 3 — Pesquisa e RAG

- Classificação de intenção
- Personas YBY em `config/open-webui/personas/`
- Roteamento: Notebook vs Vane vs Mem0 vs n8n

## Fase 3.25 — Harness de agentes (dev)

- Planejamento: [ADR 0010](adr/0010-yby-harness.md) e [yby-harness.md](yby-harness.md)
- Scaffold `.claude/` (skills/agents/hooks/commands) **sem** instalar plugins
- Skills nunca auto-aprovam; privado sem browser agent; telemetria off
- Evals de prompt locais em `docs/evals/` (fases H2+)

## Fase 3.5 — Camada de decisões tipadas (opcional)

- Planejamento: [ADR 0009](adr/0009-jev-camada-opcional-decisoes.md) e
  [plano Jev](jev-integration-plan.md)
- Fases P0–P7: docs → settings → facade → router → stub → shadow → opt-in → expansão
- `app/decisions/` com heurística + Ollama primeiro; Jev **desligado** por padrão
- Proibido em `YBY_PRIVATE_MODE=true`; sem Compose; sem PII; telemetria off
- Implementação de código só após aceite explícito das fases P1+


## Fase 4 — Automações

- Workflows n8n exportáveis (lembrete, ideia, reunião, backup, health…)
- Cloud (Gmail/Calendar) só com autorização explícita e **API estruturada**
  (nunca browser/scraping) — ver ADR 0008

## Fase 5 — Voz local

- STT / TTS locais
- Integração inicial com Open WebUI
- Política de voz em `docs/seguranca.md`

## Fase 6 — Wearable (referência)

- ESP32 como **cliente fino** (áudio, UI, transporte)
- Firmware canônico em **`yby-watch`**; Core só contrato
- Doc `docs/wearable.md`
- Processamento no YBY Core

## Fase 7 — Segurança e acesso remoto

- Rede local reforçada
- VPN (ex.: Tailscale) opcional
- Sem exposição direta de serviços à internet pública
- Telemetria continua default off (ADR 0008)

## Princípios permanentes

1. Function over Form
2. Mem0 ≠ RAG
3. n8n = mãos
4. Wearable = cliente fino (`yby-watch` canônico)
5. Modo privado total disponível (sem browser agent; sem telemetria default)
6. Toda decisão relevante vira ADR
7. Skills nunca concedem permissão automática
8. Telemetria default off; privado sem browser agent
9. Nod = referência apenas ([ADR 0008](adr/0008-nod-privacidade-e-limites-do-yby.md))
10. Jev (se existir) é opcional, nunca barreira única de segurança
