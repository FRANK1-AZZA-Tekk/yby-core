#!/usr/bin/env bash
# YBY Core — backup dos dados persistentes
# Recomendado: ./scripts/backup.sh --stop-stack  (consistência com DBs ao vivo)
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

log() { printf '[yby-backup] %s\n' "$*"; }
err() { printf '[yby-backup] ERRO: %s\n' "$*" >&2; exit 1; }

STOP_STACK=0
RESTART_AFTER=0
ARGS=()
for arg in "$@"; do
  case "$arg" in
    --stop-stack) STOP_STACK=1 ;;
    --help|-h)
      cat <<'EOF'
Uso: ./scripts/backup.sh [--stop-stack]

  --stop-stack   Para a stack antes do tar e sobe de novo depois (recomendado).
                 Evita tarball inconsistente com SurrealDB/Qdrant/n8n ao vivo.

Sem flag: backup a quente (rápido; pode haver avisos do tar se arquivos mudarem).

Para incluir .env: YBY_BACKUP_INCLUDE_ENV=1 ./scripts/backup.sh [--stop-stack]
EOF
      exit 0
      ;;
    *) ARGS+=("$arg") ;;
  esac
done
if [[ "${#ARGS[@]}" -gt 0 ]]; then
  err "Argumento desconhecido: ${ARGS[*]} (use --help)"
fi

if [[ "$STOP_STACK" -eq 1 ]]; then
  running="$(docker compose --env-file .env ps --status running -q 2>/dev/null || true)"
  if [[ -n "$running" ]]; then
    log "Parando a stack para backup consistente..."
    ./scripts/stop.sh
    RESTART_AFTER=1
  else
    log "Stack já parada — backup a frio."
  fi
else
  log "Backup a quente. Para consistência máxima: ./scripts/backup.sh --stop-stack"
fi

STAMP="$(date +%Y%m%d-%H%M%S)"
OUT_DIR="${ROOT_DIR}/backups"
mkdir -p "$OUT_DIR"
ARCHIVE="${OUT_DIR}/yby-core-backup-${STAMP}.tar.gz"

log "Criando arquivo ${ARCHIVE}..."

# Dados em ./data costumam ser root (UID dos containers). Use sudo quando disponível.
TAR=(tar)
if [[ "$(id -u)" -ne 0 ]] && command -v sudo >/dev/null 2>&1; then
  TAR=(sudo tar)
fi

# tar exit 1 = avisos (ex.: arquivo mudou durante leitura em DB ao vivo).
run_tar() {
  set +e
  "${TAR[@]}" -czf "$ARCHIVE" "$@"
  local rc=$?
  set -e
  if [[ "$rc" -gt 1 ]]; then
    err "Falha no tar (código $rc)"
  fi
}

if [[ "${YBY_BACKUP_INCLUDE_ENV:-0}" == "1" ]]; then
  log "Incluindo .env no backup (cuidado ao mover o arquivo)."
  run_tar \
    --exclude='backups' \
    --exclude='.git' \
    --exclude='.venv' \
    data config .env.example .env docker-compose.yml docker-compose.override.yml.example
else
  run_tar \
    --exclude='backups' \
    --exclude='.git' \
    --exclude='.venv' \
    data config .env.example docker-compose.yml docker-compose.override.yml.example
  log "Arquivo .env NÃO incluído. Para incluir: YBY_BACKUP_INCLUDE_ENV=1 ./scripts/backup.sh"
fi

# Garante ownership legível se o tarball foi criado com sudo.
if [[ -f "$ARCHIVE" ]] && [[ "$(id -u)" -ne 0 ]]; then
  sudo chown "$(id -u):$(id -g)" "$ARCHIVE" 2>/dev/null || true
fi

sha256sum "$ARCHIVE" >"${ARCHIVE}.sha256"
log "Backup pronto: ${ARCHIVE}"
log "Checksum: ${ARCHIVE}.sha256"
log "Restauração: tar -xzf ${ARCHIVE}  (com a stack parada)"

if [[ "$RESTART_AFTER" -eq 1 ]]; then
  log "Subindo a stack novamente..."
  ./scripts/start.sh
fi
