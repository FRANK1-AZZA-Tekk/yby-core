# Segurança — yby-core

Checklist alinhado à consolidação do ecossistema YBY.

## Obrigatório

- [ ] Nenhum `.env` real no git (só `.env.example` com placeholders)
- [ ] Portas do Compose só em `127.0.0.1` (não publicar na internet)
- [ ] Telemetria / egress: default off; modo `--private` sem Vane/web
- [ ] Mem0 / vault / voz: sem serviços externos sem opt-in
- [ ] Hume / Composio / Railway fora do caminho privado
- [ ] Skills Codex (telegram/twitter) **não** ligadas a este runtime
- [ ] Firmware (yby-watch) não sobe LLM/browser
- [ ] ADRs 0001–0006 / 0010 preservados; PRs #3/#4/#6 só após contratos claros

## Segredos

Chaves em `.env.example` são **nomes** (Mem0, n8n, WebUI, etc.). Valores reais só locais.
Revogar qualquer token commitado historicamente (Railway/Snyk em forks legados).

## Relação com SEED

Runtime safety (`src/safety`) permanece em [yby-seed](https://github.com/FRANK1-AZZA-Tekk/yby-seed).
Este repo: políticas/HITL de orquestração e stack Docker — não substituir a porta do SEED.
