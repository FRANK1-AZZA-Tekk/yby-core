#!/usr/bin/env bash
# YBY Core — sobe a stack
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

log() { printf '[yby-start] %s\n' "$*"; }
err() { printf '[yby-start] ERRO: %s\n' "$*" >&2; exit 1; }

PRIVATE=false
EXTRA_ARGS=()

for arg in "$@"; do
  case "$arg" in
    --private) PRIVATE=true ;;
    *) EXTRA_ARGS+=("$arg") ;;
  esac
done

[[ -f .env ]] || err "Arquivo .env não encontrado. Execute ./scripts/install.sh primeiro."

# shellcheck disable=SC1091
set -a
# shellcheck disable=SC1090
source .env
set +a

if [[ "$PRIVATE" == true || "${YBY_PRIVATE_MODE:-false}" == "true" ]]; then
  log "Modo privado total: sem Vane, sem web search, só modelos locais."
  export YBY_PRIVATE_MODE=true
  export ENABLE_WEB_SEARCH=false
  export WEB_SEARCH_ENGINE=""
  # Sem --profile research → Vane (profiles: [research]) não sobe.
  docker compose --env-file .env up -d "${EXTRA_ARGS[@]}"
else
  log "Modo padrão: inclui perfil research (Vane)."
  export YBY_PRIVATE_MODE=false
  export ENABLE_WEB_SEARCH="${ENABLE_WEB_SEARCH:-true}"
  docker compose --env-file .env --profile research up -d "${EXTRA_ARGS[@]}"
fi

log "Stack solicitada. Aguarde healthchecks (~1–2 min) e rode: ./scripts/healthcheck.sh"
log "Open WebUI:     http://127.0.0.1:${OPEN_WEBUI_PORT:-3000}"
if [[ "$PRIVATE" != true && "${YBY_PRIVATE_MODE:-false}" != "true" ]]; then
  log "Vane:           http://127.0.0.1:${VANE_PORT:-3001}"
fi
log "Open Notebook:  http://127.0.0.1:${OPEN_NOTEBOOK_UI_PORT:-8502}"
log "n8n:            http://127.0.0.1:${N8N_HOST_PORT:-5678}"
log "Mem0 API:       http://127.0.0.1:${MEM0_HOST_PORT:-8888}/docs"
log "SearXNG:        http://127.0.0.1:${SEARXNG_HOST_PORT:-8080}"
log "Ollama:         http://127.0.0.1:${OLLAMA_HOST_PORT:-11434}"
