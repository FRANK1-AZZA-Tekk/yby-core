---
name: yby-prompt-eval
description: Avaliar prompts do orquestrador com fixtures locais redigidas e rubric — Ollama first.
version: 0.1.0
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

Placeholder: `docs/evals/README.md`.
