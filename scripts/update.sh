#!/usr/bin/env bash
# YBY Core — atualiza imagens e recria containers
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

log() { printf '[yby-update] %s\n' "$*"; }
err() { printf '[yby-update] ERRO: %s\n' "$*" >&2; exit 1; }

[[ -f .env ]] || err "Arquivo .env não encontrado. Execute ./scripts/install.sh primeiro."

# shellcheck disable=SC1091
set -a
# shellcheck disable=SC1090
source .env
set +a

PRIVATE=false
if [[ "${1:-}" == "--private" || "${YBY_PRIVATE_MODE:-false}" == "true" ]]; then
  PRIVATE=true
fi

log "Baixando imagens..."
if [[ "$PRIVATE" == true ]]; then
  docker compose --env-file .env pull
  log "Reconstruindo Mem0 local..."
  docker compose --env-file .env build mem0
  log "Recriando stack (modo privado)..."
  export ENABLE_WEB_SEARCH=false
  docker compose --env-file .env up -d
else
  docker compose --env-file .env --profile research pull
  log "Reconstruindo Mem0 local..."
  docker compose --env-file .env --profile research build mem0
  log "Recriando stack (com research/Vane)..."
  docker compose --env-file .env --profile research up -d
fi

log "Update concluído. Rode ./scripts/healthcheck.sh"
