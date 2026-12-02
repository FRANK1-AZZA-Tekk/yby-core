#!/usr/bin/env bash
# YBY Core — para a stack (mantém volumes/dados)
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

log() { printf '[yby-stop] %s\n' "$*"; }

if [[ ! -f .env ]]; then
  log "Aviso: .env ausente; tentando docker compose down mesmo assim."
  docker compose --profile research down "$@"
  exit 0
fi

docker compose --env-file .env --profile research down "$@"
log "Stack parada. Dados em ./data foram preservados."
