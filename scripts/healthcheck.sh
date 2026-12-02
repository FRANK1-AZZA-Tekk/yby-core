#!/usr/bin/env bash
# YBY Core — verifica saúde dos serviços locais
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

if [[ -f .env ]]; then
  # shellcheck disable=SC1091
  set -a
  # shellcheck disable=SC1090
  source .env
  set +a
fi

OPEN_WEBUI_PORT="${OPEN_WEBUI_PORT:-3000}"
VANE_PORT="${VANE_PORT:-3001}"
OPEN_NOTEBOOK_UI_PORT="${OPEN_NOTEBOOK_UI_PORT:-8502}"
N8N_HOST_PORT="${N8N_HOST_PORT:-5678}"
SEARXNG_HOST_PORT="${SEARXNG_HOST_PORT:-8080}"
OLLAMA_HOST_PORT="${OLLAMA_HOST_PORT:-11434}"
MEM0_HOST_PORT="${MEM0_HOST_PORT:-8888}"
QDRANT_HOST_PORT="${QDRANT_HOST_PORT:-6333}"
SURREAL_HOST_PORT="${SURREAL_HOST_PORT:-8000}"

PASS=0
FAIL=0
SKIP=0

check() {
  local name="$1"
  local url="$2"
  local required="${3:-yes}"

  if curl -fsS --max-time 8 "$url" >/dev/null 2>&1; then
    printf 'OK   %s (%s)\n' "$name" "$url"
    PASS=$((PASS + 1))
  else
    if [[ "$required" == "no" ]]; then
      printf 'SKIP %s (%s) — opcional / modo privado\n' "$name" "$url"
      SKIP=$((SKIP + 1))
    else
      printf 'FAIL %s (%s)\n' "$name" "$url"
      FAIL=$((FAIL + 1))
    fi
  fi
}

printf '=== YBY Core healthcheck ===\n'

check "Ollama" "http://127.0.0.1:${OLLAMA_HOST_PORT}/api/tags"
check "Open WebUI" "http://127.0.0.1:${OPEN_WEBUI_PORT}/health"
check "SearXNG" "http://127.0.0.1:${SEARXNG_HOST_PORT}/"
check "SearXNG JSON" "http://127.0.0.1:${SEARXNG_HOST_PORT}/search?q=yby&format=json"
check "Qdrant" "http://127.0.0.1:${QDRANT_HOST_PORT}/readyz"
check "Mem0" "http://127.0.0.1:${MEM0_HOST_PORT}/health"
check "n8n" "http://127.0.0.1:${N8N_HOST_PORT}/healthz"
check "Open Notebook UI" "http://127.0.0.1:${OPEN_NOTEBOOK_UI_PORT}/"
check "SurrealDB" "http://127.0.0.1:${SURREAL_HOST_PORT}/health"

# Vane só no perfil research
if docker ps --format '{{.Names}}' 2>/dev/null | grep -qx 'yby-vane'; then
  check "Vane" "http://127.0.0.1:${VANE_PORT}/"
else
  check "Vane" "http://127.0.0.1:${VANE_PORT}/" "no"
fi

printf '\nResumo: %s ok, %s falha, %s skip\n' "$PASS" "$FAIL" "$SKIP"

if [[ "$FAIL" -gt 0 ]]; then
  exit 1
fi
exit 0
