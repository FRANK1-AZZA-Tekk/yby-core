# Mem0 — memória pessoal do YBY

Este serviço é um **shim REST local** sobre a biblioteca oficial `mem0ai`,
configurado para **Ollama + Qdrant** (sem OpenAI).

## Papel

- Guardar preferências, fatos, projetos e decisões
- **Não** indexar PDFs nem documentação técnica (use Open Notebook)

## API

- Docs: http://127.0.0.1:8888/docs
- Health: `GET /health`
- Auth: `MEM0_API_KEY` obrigatório + header `X-API-Key: <MEM0_API_KEY do .env>`

Se a coleção Qdrant for incompatível (dims/embedder), o serviço retorna **409**
e **não** apaga dados. Migração explícita:

```bash
./scripts/migrate-memory.sh
```

Exemplos:

```bash
curl -X POST http://127.0.0.1:8888/memories \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $MEM0_API_KEY" \
  -d '{"data":"Eu prefiro respostas em português.","user_id":"yby-user"}'

curl -X POST http://127.0.0.1:8888/search \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $MEM0_API_KEY" \
  -d '{"query":"idioma preferido","user_id":"yby-user"}'
```

## Por que não a stack oficial completa?

A stack oficial Mem0 server + dashboard + Postgres assume OpenAI por padrão e
é mais pesada. Para a Fase 1 local-first usamos a biblioteca OSS com a mesma
ideia de API (`/memories`, `/search`). Ver ADR 0001.
