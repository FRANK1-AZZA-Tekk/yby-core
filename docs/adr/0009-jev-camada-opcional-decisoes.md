# ADR 0009 — Jev como camada opcional de decisões tipadas

**Escopo:** stack/infraestrutura (yby-core)

- Status: Proposto
- Data: 2026-12-03
- Fase: planejamento (sem implementação nesta entrega)
- Numeração: **0009** (0007 reservado a Core/SEED; 0008 a Nod/limites)

## Contexto

O YBY Core é local-first. O orquestrador em `app/` (FastAPI + LangGraph)
classifica intenção, escolhe modelo e chama ferramentas. Decisões rápidas
entre opções conhecidas (roteamento, ranking de relevância, necessidade de
HITL) hoje misturam heurística e LLM local — ou ainda não existem no código.

O Jev/TypeSafe AI é um serviço externo de decisões tipadas (escolhas, scores,
probabilidades). Pode reduzir latência e custo em decisões estreitas, mas
**não** pode substituir Ollama, LangGraph, HITL, n8n nem políticas em código.

Alinha-se a:

- ADR 0001 (Mem0 ≠ RAG), ADR 0003 (n8n = mãos), ADR 0005 (privado total),
  ADR 0006 (wearable fino).
- ADR 0007 (aberto: Core orquestrador fino; SEED runtime) — Jev não invade
  o runtime SEED nem substitui o Core.
- ADR 0008 (aberto: Nod = referência; telemetria default off; HITL
  HIGH/CRITICAL em código; audit com digest) — Jev segue as mesmas
  fronteiras de privacidade e nunca é checker único.

Princípio: **Function over Form**.

## Decisão

1. Tratar o Jev como **camada opcional** de decisões de baixo risco.
2. Desativado por padrão: `YBY_JEV_ENABLED=false`.
3. Proibido quando `YBY_PRIVATE_MODE=true`.
4. Proibido para memória pessoal, saúde, voz, credenciais e conteúdo sensível.
5. Toda saída do Jev passa por **política determinística** em código antes
   de qualquer efeito.
6. Toda chamada (ou tentativa bloqueada) gera **audit sem PII** (preferir
   `args_digest` / metadados — nunca payload bruto sensível).
7. Cadeia: código → heurística → Ollama → Jev opt-in → HITL.
8. HIGH/CRITICAL: HITL obrigatório; Jev **nunca** autoriza ação sozinho.
9. Telemetria YBY permanece **default off** (ADR 0008).
10. **Não** instalar o Jev no Compose; **não** torná-lo dependência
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
  heurístico/Ollama — o cliente Jev só entra depois, atrás de feature flag
  e preferencialmente em **shadow mode** antes de opt-in efetivo.
- Roadmap e segurança passam a citar o kill switch e as fronteiras de PII.
- O comportamento atual do Compose e do caminho padrão permanece idêntico
  até uma fase de implementação aprovada.
