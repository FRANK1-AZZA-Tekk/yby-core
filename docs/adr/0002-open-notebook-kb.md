# ADR 0002 — Open Notebook como base de conhecimento

**Escopo:** stack/infraestrutura (yby-core)

- Status: Aceito
- Data: 2026-12-02
- Fase: 1

## Contexto

O YBY precisa de uma base de conhecimento com fontes, notas, busca e
capacidade de podcasts/resumos a partir de documentos.

## Decisão

Usar **Open Notebook** (`lfnovo/open_notebook`) com **SurrealDB**, conforme
a documentação oficial do projeto, conectado ao **Ollama** local.

## Consequências

- SurrealDB é dependência obrigatória (não inventada).
- Provider Ollama é configurado na UI apontando para `http://ollama:11434`.
- Documentos pessoais sensíveis permanecem no host (`./data/open-notebook`).
