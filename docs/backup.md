# Backup e restauração

## Backup

Recomendado (stack parada — backup consistente):

```bash
./scripts/backup.sh --stop-stack
```

Backup a quente (rápido; DBs ao vivo podem gerar avisos do tar):

```bash
./scripts/backup.sh
```

Gera:

```text
backups/yby-core-backup-AAAAMMDD-HHMMSS.tar.gz
backups/yby-core-backup-AAAAMMDD-HHMMSS.tar.gz.sha256
```

Conteúdo padrão:

- `data/` (Ollama, Open WebUI, Open Notebook, SurrealDB, n8n, Mem0, Vane, Qdrant)
- `config/`
- `docker-compose.yml` e exemplos

O arquivo `.env` **não** entra por padrão (contém segredos).
Para incluí-lo:

```bash
YBY_BACKUP_INCLUDE_ENV=1 ./scripts/backup.sh
```

Guarde esse tarball em local seguro e criptografado.

## Restauração

1. Pare a stack: `./scripts/stop.sh`
2. Extraia sobre o repositório:

```bash
tar -xzf backups/yby-core-backup-....tar.gz
```

3. Restaure/crie o `.env` se necessário
4. Suba: `./scripts/start.sh`
5. Verifique: `./scripts/healthcheck.sh`

## O que cada pasta significa

| Pasta | Conteúdo |
|---|---|
| `data/ollama` | Modelos LLM/embeddings |
| `data/open-webui` | Usuários, chats, settings |
| `data/open-notebook` | Notebooks e arquivos |
| `data/surrealdb` | DB do Open Notebook |
| `data/mem0` | Histórico Mem0 |
| `data/qdrant` | Vetores da memória pessoal |
| `data/n8n` | Workflows e credenciais n8n |
| `data/vane` | Dados/pesquisa Vane |
