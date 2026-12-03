# ADR 0003 — n8n como mãos do YBY

**Escopo:** stack/infraestrutura (yby-core)

- Status: Aceito
- Data: 2026-12-02
- Fase: 1 (serviço) / 4 (workflows)

## Contexto

O modelo de linguagem classifica intenção, mas não deve ser o executor
direto de ações do mundo real (agenda, arquivos, notificações).

## Decisão

- O **LLM decide a intenção**.
- O **n8n executa ações** concretas e auditáveis.
- Workflows serão versionados como JSON em `config/n8n/workflows/` (Fase 4).
- Credenciais nunca entram no Git.

## Consequências

- Ações externas exigem confirmação humana quando irreversíveis (Fases futuras).
- Integrações cloud (Gmail/Calendar) só com autorização explícita.
