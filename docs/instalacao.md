# Instalação — YBY Core

Guia para quem está começando. Você precisa apenas de um PC/mini-PC com
Docker e um pouco de espaço em disco para os modelos.

## Pré-requisitos

1. **Docker Engine** + **Compose v2** (`docker compose version`)
2. **8 GB de RAM** ou mais (16 GB recomendado com modelos locais)
3. Disco livre: ~10 GB para o modelo pequeno + embeddings
4. (Opcional) GPU NVIDIA + [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/install-guide.html)

## Passo a passo

```bash
git clone https://github.com/FRANK1-AZZA-Tekk/yby-core.git
cd yby-core
./scripts/install.sh
./scripts/start.sh
```

Abra http://127.0.0.1:3000 e crie o usuário admin do Open WebUI.

### Baixar modelos

```bash
docker compose exec ollama ollama pull qwen2.5:3b-instruct-q4_K_M
docker compose exec ollama ollama pull nomic-embed-text
```

Ou na instalação:

```bash
./scripts/install.sh --pull-models
```

### Open Notebook + Ollama

1. Abra http://127.0.0.1:8502
2. Conecte o provider **Ollama**
3. Base URL: `http://ollama:11434`
4. Adicione o modelo de chat e `nomic-embed-text` como embedding

### Vane + Ollama

1. Abra http://127.0.0.1:3001
2. No setup, configure Ollama em `http://ollama:11434`
3. SearXNG já vem apontado para `http://searxng:8080`

## Modo privado total

```bash
./scripts/stop.sh
./scripts/start.sh --private
```

## GPU

```bash
cp docker-compose.override.yml.example docker-compose.override.yml
./scripts/start.sh
```

## Problemas comuns

### SearXNG retorna 403 no Open WebUI

O arquivo `config/searxng/settings.yml` precisa listar `json` em `formats`.
Reinicie: `docker compose restart searxng`.

### Open WebUI não vê modelos

Confirme o Ollama: `curl http://127.0.0.1:11434/api/tags`  
Faça o pull dos modelos e reinicie o Open WebUI.

### Mem0 falha ao iniciar

Mem0 depende do Qdrant saudável, do modelo de embedding no Ollama e de
`MEM0_API_KEY` não vazio. Rode `./scripts/healthcheck.sh` e
`docker logs yby-mem0`.

Se o log/API falar em coleção Qdrant incompatível (`already exists`),
**não** apague dados à mão: use `./scripts/migrate-memory.sh` (backup +
confirmação tipada).

### Portas ocupadas

Altere as portas no `.env` (`OPEN_WEBUI_PORT`, `VANE_PORT`, etc.).

## Parar / atualizar / backup

```bash
./scripts/stop.sh
./scripts/update.sh
./scripts/backup.sh --stop-stack
```
