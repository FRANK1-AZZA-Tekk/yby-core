---
name: yby-prompt-eval
description: Avaliar prompts do orquestrador com fixtures locais redigidas e rubric — Ollama first.
version: 0.1.1
auto_approve: false
---

# Eval de prompts YBY

## Quando usar

Mudança em `SYSTEM_PROMPT`, router, classificação de intenção ou personas.

## Método

1. Separar **instruções** de **dados** (fixtures em `docs/evals/`).
2. Casos sem PII/saúde/voz/credenciais.
3. Rubric: idioma PT-BR, não inventar pinos/paths, respeitar privado, schema estável.
4. Rodar em Ollama local; cloud só com autorização explícita.
5. Registrar falhas sem colar conteúdo sensível.
6. Se a eval usar pesquisa: citar fontes; nunca no modo privado via browser.

## Segurança

- **Nunca auto-aprova.**
- **Permitido:** ler/escrever fixtures redigidas sob `docs/evals/` (com revisão);
  sugerir comandos Ollama locais.
- **Proibido:** fixtures com Mem0/PII; browser; write em `~/yby` de produção;
  MQTT/shell; enviar evals a cloud sem opt-in.
- **HITL:** qualquer envio de eval a serviço externo.
- Ver [_COMMON_SECURITY.md](../_COMMON_SECURITY.md) e `docs/evals/README.md`.
