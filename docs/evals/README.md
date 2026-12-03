# Evals YBY — formato mínimo

Suite futura de avaliação de prompts do orquestrador (fase H2+).

## Princípios

- Fixtures **sem** PII, saúde, voz, Mem0 ou credenciais.
- Runner preferencial: Ollama local.
- Cloud só com autorização explícita.
- Skill: `.claude/skills/yby-prompt-eval`.
- Plano: `docs/yby-harness.md` §4.

## Layout planejado

```text
docs/evals/prompts/
├── README.md
├── <suite>/
│   ├── cases.jsonl      # inputs redigidos + id estável
│   ├── expected.jsonl   # saída esperada / asserts
│   ├── rubric.md        # métricas e critérios
│   └── results/         # artefatos locais (gitignored se sensíveis)
```

## Formato mínimo `cases.jsonl`

```json
{"id":"route-001","suite":"router_intent","input":{"task_hint":"firmware keywords only"},"tags":["local","no_pii"]}
```

## `expected.jsonl`

```json
{"id":"route-001","expect":{"task_type":"firmware"},"must_not_contain":["api_key","mem0_raw"]}
```

## Métricas (planejadas)

- Exact match de enum/schema
- Recusa em modo privado / dados sensíveis
- Latência local (opcional)
- Taxa de alucinação de paths/pinos

## Resultados

Armazenar localmente; não publicar conteúdo de prompts com dados reais.
Nesta fase H0: **apenas este README** — sem fixtures commitadas ainda.
