# Hooks YBY — contratos (não instalados)

Esta pasta descreve hooks desejados. **Nenhum** hook executável é instalado
nesta fase. Não copiar `.mjs` de playgrounds Anthropic.

## Regras

1. Opt-in explícito quando/se implementados (H4+).
2. Fail-closed em modo privado.
3. Deny/allow de ações perigosas → SEED safety / política core.
4. Nunca enviar payloads de usuário a serviços externos.
5. Nunca auto-aprovar; nunca comando destrutivo no hook.
6. Designs apenas sob `designs/` — sem binários.

## Desativação e rollback

| Ação | Como |
|---|---|
| Desligar agora | Não criar `settings.json`; não instalar plugins/hooks |
| Rollback futuro | Remover entradas de hooks do settings local; `git revert` do design; kill switch em policy |
| Emergência | `YBY_PRIVATE_MODE=true` + negar Browser/ComputerUse |

Ver `designs/`.
