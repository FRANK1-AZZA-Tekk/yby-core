#!/usr/bin/env bash
# YBY Core — instalação inicial (Fase 1)
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

log() { printf '[yby-install] %s\n' "$*"; }
err() { printf '[yby-install] ERRO: %s\n' "$*" >&2; exit 1; }

need_cmd() {
  command -v "$1" >/dev/null 2>&1 || err "Comando obrigatório não encontrado: $1"
}

rand_hex() {
  local bytes="${1:-32}"
  if command -v openssl >/dev/null 2>&1; then
    openssl rand -hex "$bytes"
  else
    head -c "$bytes" /dev/urandom | xxd -p -c "$bytes"
  fi
}

rand_b64() {
  if command -v openssl >/dev/null 2>&1; then
    openssl rand -base64 48 | tr -d '\n'
  else
    head -c 48 /dev/urandom | base64 | tr -d '\n'
  fi
}

replace_env_value() {
  local key="$1"
  local value="$2"
  local file="$3"
  if grep -q "^${key}=" "$file"; then
    # Evita sed com caracteres especiais: reescreve a linha.
    local tmp
    tmp="$(mktemp)"
    awk -v k="$key" -v v="$value" 'BEGIN{FS=OFS="="} $1==k{$0=k"="v} {print}' "$file" >"$tmp"
    mv "$tmp" "$file"
  else
    printf '%s=%s\n' "$key" "$value" >>"$file"
  fi
}

log "Verificando pré-requisitos..."
need_cmd docker
docker compose version >/dev/null 2>&1 || err "Docker Compose v2 é obrigatório (docker compose)"

log "Criando diretórios de dados..."
mkdir -p \
  data/ollama \
  data/open-webui \
  data/open-notebook \
  data/surrealdb \
  data/n8n \
  data/mem0 \
  data/vane \
  data/qdrant \
  backups

if [[ ! -f .env ]]; then
  log "Criando .env a partir de .env.example..."
  cp .env.example .env

  log "Gerando segredos locais..."
  replace_env_value WEBUI_SECRET_KEY "$(rand_hex 32)" .env
  replace_env_value SEARXNG_SECRET "$(rand_hex 32)" .env
  replace_env_value OPEN_NOTEBOOK_ENCRYPTION_KEY "$(rand_hex 32)" .env
  replace_env_value SURREAL_PASSWORD "$(rand_hex 16)" .env
  replace_env_value MEM0_API_KEY "$(rand_b64)" .env
  replace_env_value N8N_ENCRYPTION_KEY "$(rand_hex 32)" .env
else
  log ".env já existe — segredos não foram sobrescritos."
fi

# SearXNG: o secret real fica só no .env (SEARXNG_SECRET).
# Não grave segredos em config/searxng/settings.yml (vai para o Git).

log "Validando docker compose..."
docker compose --env-file .env config >/dev/null

PULL_MODELS="${YBY_PULL_MODELS:-ask}"
MODEL="${OLLAMA_MODEL:-qwen2.5:3b-instruct-q4_K_M}"
EMBED="${OLLAMA_EMBED_MODEL:-nomic-embed-text}"

if [[ "${1:-}" == "--pull-models" ]]; then
  PULL_MODELS=yes
fi

log "Instalação concluída."
log "Próximos passos:"
log "  1. Revise o arquivo .env"
log "  2. Inicie: ./scripts/start.sh"
log "  3. (Opcional) Baixe modelos: docker compose exec ollama ollama pull ${MODEL}"
log "  4. Embedding: docker compose exec ollama ollama pull ${EMBED}"
log "  5. Saúde: ./scripts/healthcheck.sh"
log ""
log "Modo privado total: ./scripts/start.sh --private"
log "GPU NVIDIA: cp docker-compose.override.yml.example docker-compose.override.yml"

if [[ "$PULL_MODELS" == "yes" ]]; then
  log "Subindo só o Ollama para baixar modelos..."
  docker compose --env-file .env up -d ollama
  sleep 5
  docker compose exec ollama ollama pull "$MODEL"
  docker compose exec ollama ollama pull "$EMBED"
fi
