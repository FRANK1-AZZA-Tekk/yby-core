# ADR 0001 — Mem0 não é RAG

**Escopo:** stack/infraestrutura (yby-core)

- Status: Aceito
- Data: 2026-12-02
- Fase: 1

## Contexto

O YBY precisa lembrar preferências, fatos pessoais, projetos e decisões.
Também precisa consultar documentos (PDFs, notas técnicas, fontes).
Misturar os dois no mesmo store gera respostas confusas.

## Decisão

- **Mem0** guarda memória pessoal e contexto de longo prazo.
- **Open Notebook** (e RAG de documentos) guarda fontes e conhecimento técnico.
- Histórico recente de chat permanece no **Open WebUI**.
- Tarefas/automações ficam no **n8n**.

## Consequências

- Nunca indexar PDFs ou manuais no Mem0.
- Nunca usar Open Notebook como diário de preferências pessoais.
- Documentação e prompts devem reforçar essa separação.
