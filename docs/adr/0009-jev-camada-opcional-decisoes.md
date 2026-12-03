# ADR 0009 — Jev como camada opcional de decisões tipadas

- Status: Proposto
- Data: 2026-12-03
- Fase: planejamento (sem implementação nesta entrega)

## Contexto

O YBY Core é local-first. O orquestrador em `app/` (FastAPI + LangGraph)
classifica intenção, escolhe modelo e chama ferramentas. Decisões rápidas
entre opções conhecidas (roteamento, ranking de relevância, necessidade de
HITL) hoje misturam heurística e LLM local — ou ainda não existem no código.

O Jev/TypeSafe AI é um serviço externo de decisões tipadas (escolhas, scores,
probabilidades). Pode reduzir latência e custo em decisões estreitas, mas
**não** pode substituir Ollama, LangGraph, HITL, n8n nem políticas em código.

Princípio: **Function over Form**.

## Decisão

1. Tratar o Jev como **camada opcional** de decisões de baixo risco.
2. Desativado por padrão: `YBY_JEV_ENABLED=false`.
3. Proibido quando `YBY_PRIVATE_MODE=true`.
4. Proibido para memória pessoal, saúde, voz, credenciais e conteúdo sensível.
5. Toda saída do Jev passa por **política determinística** em código antes
   de qualquer efeito.
6. Toda chamada (ou tentativa bloqueada) gera **audit sem PII**.
7. Fallback obrigatório: heurística → Ollama → HITL (conforme o tipo).
8. **Não** instalar o Jev no Compose; **não** torná-lo dependência de runtime
   obrigatória; **não** alterar o comportamento padrão nesta fase.

A arquitetura-alvo fica em `app/decisions/` (porta + provedores + gates).
Detalhe operacional: [docs/jev-integration-plan.md](../jev-integration-plan.md).

## Não-decisões (explícitas)

- Jev **não** gera texto livre, código, planos longos nem resumos de agenda
  com conteúdo pessoal.
- Jev **não** é a única barreira de segurança.
- Jev **não** decide ações irreversíveis sozinho.
- Esta ADR **não** autoriza chamadas reais à API do Jev nem envio de
  segredos.

## Consequências

- Próximas implementações devem começar por tipos, gates e provedor
  heurístico/Ollama — o cliente Jev só entra depois, atrás de feature flag.
- Roadmap e segurança passam a citar o kill switch e as fronteiras de PII.
- O comportamento atual do Compose e do caminho padrão permanece idêntico
  até uma fase de implementação aprovada.
