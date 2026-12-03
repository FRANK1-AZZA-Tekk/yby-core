---
name: yby-hitl-policy
description: Lembrar que HITL é determinístico em código; skills e LLMs não aprovam ações.
version: 0.1.0
---

# HITL YBY

## Quando usar

Ferramentas com efeito (write, MQTT, n8n, flash, cloud, calendário).

## Regras

1. Aprovação humana vem de **código** (interrupt / `/approvals` futuro / SEED safety).
2. Skill, plugin ou score de modelo **não** equivalem a approve.
3. Ações irreversíveis: default deny até HITL.
4. `needs_approval` no state deve ser setado por política, não por “confiança” do LLM sozinho.

## Hoje no core

`YBYState.needs_approval` existe; fluxo HITL completo ainda é alvo de fases
futuras. Não inventar endpoint de aprovação sem ADR.
