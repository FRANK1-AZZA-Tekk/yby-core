# Modelos — YBY Core

## Mínimo recomendado (Fase 1)

| Uso | Modelo Ollama | Observação |
|---|---|---|
| Chat geral | `qwen2.5:3b-instruct-q4_K_M` | Leve, adequado a 8–16 GB RAM |
| Embeddings | `nomic-embed-text` | Mem0 + Open Notebook |

## Como baixar

```bash
docker compose exec ollama ollama pull qwen2.5:3b-instruct-q4_K_M
docker compose exec ollama ollama pull nomic-embed-text
docker compose exec ollama ollama list
```

## Variáveis

No `.env`:

```text
OLLAMA_MODEL=qwen2.5:3b-instruct-q4_K_M
OLLAMA_EMBED_MODEL=nomic-embed-text
DEFAULT_MODELS=qwen2.5:3b-instruct-q4_K_M
MEM0_LLM_MODEL=qwen2.5:3b-instruct-q4_K_M
MEM0_EMBEDDER_MODEL=nomic-embed-text
MEM0_EMBEDDING_DIMS=768
```

`nomic-embed-text` produz vetores de **768** dimensões. Se trocar o embedder,
ajuste `MEM0_EMBEDDING_DIMS` e recrie a coleção com migração explícita
(backup + confirmação — o Mem0 **não** apaga a coleção sozinho):

```bash
./scripts/migrate-memory.sh
```

## Limites do Ollama no Compose

```text
OLLAMA_KEEP_ALIVE=10m
OLLAMA_MAX_LOADED_MODELS=1
OLLAMA_NUM_PARALLEL=1
OLLAMA_CONTEXT_LENGTH=4096
```

Esses valores evitam estourar RAM em mini-PCs.

## Evolução (fora da Fase 1)

- Coder / VL / Whisper / Piper entram em fases de voz e engenharia.
- Nunca dependa de nuvem no caminho padrão; cloud só com consentimento.
