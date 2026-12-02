#!/usr/bin/env bash
# YBY Core — migração explícita da coleção Qdrant do Mem0
# Apaga a coleção incompatível SOMENTE após backup + confirmação tipada.
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

log() { printf '[yby-migrate-memory] %s\n' "$*"; }
err() { printf '[yby-migrate-memory] ERRO: %s\n' "$*" >&2; exit 1; }

if [[ -f .env ]]; then
  set -a
  # shellcheck disable=SC1091
  source .env
  set +a
fi

COLLECTION="${MEM0_COLLECTION_NAME:-yby_memories}"
QDRANT_HOST_PORT="${QDRANT_HOST_PORT:-6333}"
CONFIRM_PHRASE="APAGAR ${COLLECTION}"

log "Isto REMOVE a coleção Qdrant '${COLLECTION}' (memória pessoal)."
log "Use só ao trocar embedder/dims ou após incompatibilidade reportada pelo Mem0."
log ""
log "Passo 1/3 — backup recomendado com stack parada:"
log "  ./scripts/backup.sh --stop-stack"
log ""

if [[ "${1:-}" != "--yes" ]]; then
  printf 'Digite exactamente "%s" para continuar: ' "$CONFIRM_PHRASE"
  read -r typed
  if [[ "$typed" != "$CONFIRM_PHRASE" ]]; then
    err "Confirmação não conferiu — nada foi apagado."
  fi
else
  log "Flag --yes: pulando prompt interativo (ainda exige env YBY_MIGRATE_CONFIRM)."
  if [[ "${YBY_MIGRATE_CONFIRM:-}" != "$CONFIRM_PHRASE" ]]; then
    err "Defina YBY_MIGRATE_CONFIRM='${CONFIRM_PHRASE}' junto com --yes."
  fi
fi

if [[ "${YBY_SKIP_BACKUP:-0}" != "1" ]]; then
  log "Passo 2/3 — rodando backup..."
  ./scripts/backup.sh --stop-stack
else
  log "Passo 2/3 — YBY_SKIP_BACKUP=1: backup omitido (por sua conta e risco)."
fi

log "Aguardando Qdrant em http://127.0.0.1:${QDRANT_HOST_PORT}/readyz ..."
for _ in $(seq 1 30); do
  if curl -fsS --max-time 2 "http://127.0.0.1:${QDRANT_HOST_PORT}/readyz" >/dev/null 2>&1; then
    break
  fi
  sleep 2
done
curl -fsS --max-time 5 "http://127.0.0.1:${QDRANT_HOST_PORT}/readyz" >/dev/null \
  || err "Qdrant não respondeu. Suba a stack e tente de novo."

log "Passo 3/3 — apagando coleção '${COLLECTION}' em Qdrant..."
HTTP_CODE="$(
  curl -sS -o /tmp/yby-migrate-memory.out -w '%{http_code}' \
    -X DELETE "http://127.0.0.1:${QDRANT_HOST_PORT}/collections/${COLLECTION}" \
    || true
)"

if [[ "$HTTP_CODE" != "200" && "$HTTP_CODE" != "404" ]]; then
  cat /tmp/yby-migrate-memory.out 2>/dev/null || true
  err "Falha ao apagar coleção (HTTP ${HTTP_CODE}). Suba o Qdrant e tente de novo."
fi

log "Coleção removida (ou já inexistente). Reiniciando Mem0..."
docker compose --env-file .env up -d --build mem0
log "Pronto. Verifique: curl -fsS http://127.0.0.1:${MEM0_HOST_PORT:-8888}/health"
log "Memórias antigas nessa coleção NÃO são recuperáveis sem o tarball de backup."
