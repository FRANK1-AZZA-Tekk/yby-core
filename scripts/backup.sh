#!/usr/bin/env bash
# YBY Core — backup dos dados persistentes
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

log() { printf '[yby-backup] %s\n' "$*"; }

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

err() { printf '[yby-backup] ERRO: %s\n' "$*" >&2; exit 1; }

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
