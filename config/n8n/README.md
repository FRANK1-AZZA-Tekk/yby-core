# n8n — mãos do YBY

O n8n executa ações concretas (lembretes, backups, notificações). O modelo
decide a intenção; o n8n age.

Workflows JSON exportáveis entram na **Fase 4**, em:

```text
config/n8n/workflows/
```

## Importação (quando houver workflows)

1. Abra http://127.0.0.1:5678
2. Menu → Import from File
3. Selecione o JSON em `config/n8n/workflows/`
4. Configure credenciais só pela UI do n8n (nunca no Git)

Credenciais de nuvem (Gmail, Calendar) só com autorização explícita do usuário.
