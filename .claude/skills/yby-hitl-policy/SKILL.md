---
name: yby-hitl-policy
description: Lembrar que HITL é determinístico em código; skills e LLMs não aprovam ações.
version: 0.1.1
auto_approve: false
---

# HITL YBY

## Definition of Done

- Nenhuma ação HIGH/CRITICAL marcada como aprovada por esta skill.
- Risco classificado com ponteiro para policy/SEED; evidência no state ou doc.
- Ver [CONSTRAINTS](https://github.com/FRANK1-AZZA-Tekk/yby-seed/blob/main/docs/CONSTRAINTS.md) (espelho seed).

## Quando usar

Ferramentas com efeito (write, MQTT, n8n, flash, cloud, calendário).

## Regras

1. Aprovação humana vem de **código** (interrupt / `/approvals` futuro / SEED safety).
2. Skill, plugin, agente ou score de modelo **não** equivalem a approve.
3. HIGH/CRITICAL: default deny até HITL (ADR 0008).
4. `needs_approval` no state deve ser setado por política, não por “confiança” do LLM sozinho.

## Segurança

- **Nunca auto-aprova** (esta skill reforça a proibição).
- **Permitido:** classificar risco sugerido; apontar para policy/SEED.
- **Proibido:** aprovar HIGH/CRITICAL; executar write/MQTT/pio/shell; acessar
  segredos; browser; alterar Compose/políticas sem revisão.
- **HITL:** sempre que a ação tiver side-effect.
- Ver [_COMMON_SECURITY.md](../_COMMON_SECURITY.md).

## Hoje no core

`YBYState.needs_approval` existe; fluxo HITL completo ainda é alvo de fases
futuras. Não inventar endpoint de aprovação sem ADR.
