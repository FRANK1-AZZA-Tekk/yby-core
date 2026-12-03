---
name: yby-private-mode
description: Aplicar regras do modo privado total YBY — sem web search, sem Vane, sem browser agent, só local.
version: 0.1.1
auto_approve: false
---

# Modo privado total

## Quando usar

Qualquer mudança que toque rede, pesquisa, cloud, Jev, browser, voz ou dados
pessoais.

## Checklist

1. `YBY_PRIVATE_MODE=true` ou `./scripts/start.sh --private`.
2. Sem Vane / web search no caminho padrão.
3. Sem browser agent / computer-use.
4. Sem enviar Mem0, saúde, voz ou credenciais a serviços externos.
5. Preferir Ollama; cloud só com autorização explícita fora do privado.
6. Telemetria default off.

## Segurança

- **Nunca auto-aprova.**
- **Permitido:** checklist e leitura de ADRs/flags.
- **Proibido:** sugerir browser/Vane no privado; write/MQTT/shell; exfiltrar PII;
  ações que requeiram HIGH/CRITICAL sem HITL.
- **HITL:** qualquer exceção proposta ao privado → humano + ADR.
- Ver [_COMMON_SECURITY.md](../_COMMON_SECURITY.md).

## Referências

- ADR 0005, `docs/seguranca.md`
- ADR 0008 (Nod/limites; telemetria off; browser fora do privado)
- ADR 0009 (Jev proibido no privado), se existir no branch
