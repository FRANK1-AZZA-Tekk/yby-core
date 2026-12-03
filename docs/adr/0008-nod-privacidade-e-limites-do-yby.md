# ADR 0008 — Nod como referência; privacidade, HITL e limites do YBY

**Escopo:** stack/infraestrutura (yby-core)

- Status: Aceito
- Data: 2026-12-02
- Fase: pós Fase 1 Docker / orquestrador em evolução

## Contexto

O **Nod** (n8n Labs) é um agente pessoal *standalone*, open source (Apache 2.0),
separado do produto **n8n**. Possui workspace Linux, browser próprio, conexão a
apps (via connection service / Composio por padrão), schedules, Vault de
credenciais e modelos BYO (nuvem ou OpenAI-compatível local). É *research
preview*: rough edges, breaking changes e telemetria de usage **ligada por
padrão**.

Fontes oficiais:

- [Meet Nod](https://blog.n8n.io/meet-nod/)
- [What is Nod](https://nod.n8n.io/docs/get-started/what-is-nod/)
- [Repositório n8n-io/nod](https://github.com/n8n-io/nod)
- [Security model](https://nod.n8n.io/docs/trust/security-model/)
- [Privacy](https://nod.n8n.io/docs/trust/privacy/)
- [Local models](https://nod.n8n.io/docs/connect/local-models/) (tool calling + contexto ≥ 64k)

O **YBY** é um ecossistema local-first, privado, modular e centrado no usuário
(**Function over Form**), com papéis já fixados em ADRs anteriores:

| Peça | Papel |
|---|---|
| **YBY** | Produto, visão e requisitos |
| **yby-core** | Orquestrador FastAPI/LangGraph + stack Docker local |
| **yby-seed** | CLI, runtime de segurança, vault e skills |
| **yby-watch** | Firmware / wearable ESP32 (cliente fino) |
| **n8n** | Executor de workflows e integrações (mãos) |

Ver [ADR 0001](0001-mem0-nao-e-rag.md), [ADR 0003](0003-n8n-como-maos.md),
[ADR 0005](0005-modo-privado-total.md), [ADR 0006](0006-wearable-cliente-fino.md).

### Por que o Nod é interessante como referência

- Policy e trust boundaries no **servidor**, não só no prompt.
- Segredos (Vault) fora do alcance do modelo.
- Dados de apps/páginas tratados como **não confiáveis** (não viram ordem).
- Recibos de custo/ação e limites de gasto.
- HITL antes de side-effects (enviar, pagar, apagar).
- Separação clara: n8n = multiplayer/processos; Nod = agente pessoal 1:1.

### Por que **não** integrar agora

1. **Conflito com modo privado:** usage default-on, connection service hospedado
   pela n8n, Composio e busca externa no caminho padrão ([Privacy](https://nod.n8n.io/docs/trust/privacy/)).
2. **Checker de confiança baseado em LLM** pode errar; o próprio Nod documenta
   isso ([Security model](https://nod.n8n.io/docs/trust/security-model/), blog).
3. **Hardware/modelo YBY:** Ollama 3B e contexto ~4096 no Compose
   (`docs/modelos.md`) **não** atendem o perfil Nod (tools + ≥64k).
4. **Browser / computer-use** amplia superfície de injection e egress — incompatível
   com [ADR 0005](0005-modo-privado-total.md).
5. **Compose e custo:** sandbox + Chromium + PostgreSQL aumentam RAM/disco e
   complexidade sem fechar recibo HITL e CalendarPort primeiro.
6. Acoplar Nod ao Core misturaria runtimes (Pi/Electron vs LangGraph/SEED) e
   quebraria fronteiras do [ADR 0006](0006-wearable-cliente-fino.md) / D7 do SEED.

## Decisão

1. O **Nod não será integrado** ao YBY agora.
2. O Nod será usado **apenas como referência** de produto, privacidade, trust
   boundaries, recibos de execução e limites de agente pessoal.
3. O Nod **fica fora** do Docker Compose e **fora** do modo privado.
4. **Browser agent / computer-use** ficam **fora do modo privado** para sempre
   neste ADR; avaliação futura só em perfil separado, opt-in, isolado.
5. **Telemetria YBY = default off.** Nenhum dado sai da máquina sem consentimento
   explícito. Nenhum serviço de terceiros no caminho privado por padrão.
6. **HITL determinístico em código** para ações HIGH/CRITICAL. LLM-as-checker
   pode ser sinal auxiliar, **nunca** a única barreira.
7. **Agenda simulada** (fixture + CalendarPort) antes de agenda real.
8. Agenda real só após recibo de execução, HITL e CalendarPort estáveis; só via
   **API estruturada** (nunca scraping/browser). Criar/alterar/excluir exige HITL.
9. **`yby-watch`** é o repositório canônico do firmware; **yby-core** mantém só o
   contrato de integração wearable; **YBY** mantém produto/visão; **yby-seed**
   mantém CLI/safety/vault/skills.
10. Procedimentos versionados em **n8n** ou skills SEED; **skills nunca concedem
    permissão automática**.
11. Memória: **Mem0** = pessoal; **Open Notebook** = RAG; **checkpointer LangGraph**
    = histórico de conversa.

## Alternativas consideradas

| Alternativa | Motivo de rejeição / adiamento |
|---|---|
| A) Embutir Nod no Compose YBY | Viola privado total; telemetria/Composio; hardware inadequado |
| B) Substituir Core/SEED pelo Nod | Perde CLI safety, wearable fino, ADRs de memória e n8n=mãos |
| C) Usar só o browser do Nod para agenda | Scraping frágil; injection; fora do privado |
| D) Adiar qualquer lição do Nod | Perde padrões úteis de trust/recibo/HITL |
| E) **Referência sem integração (escolhida)** | Aprende limites e trust; preserva privacidade e modularidade |

## Consequências

### Positivas

- Fronteiras de produto claras; Compose permanece enxuto.
- Modo privado continua auditável e previsível.
- Roadmap prioriza recibo, agenda simulada e HITL antes de OAuth/browser.
- Firmware tem dono canônico (`yby-watch`).

### Negativas / trade-offs

- Sem computer-use “estilo Nod” no curto prazo.
- Agenda real atrasada até ports/HITL/recibo estáveis.
- Avaliar browser agent no futuro exige ADR, hardware e isolamento novos.

## Fronteiras de responsabilidade

| Sistema | Responsabilidade | Nunca fazer |
|---|---|---|
| **YBY** | Produto, visão e requisitos | Conter firmware ou orquestrador |
| **yby-core** | Orquestrador, memória, RAG, pesquisa, HITL e wearable APIs | Embutir browser agent ou firmware |
| **yby-seed** | CLI, safety, vault e skills | Conceder permissão automática |
| **yby-watch** | Firmware, sensores, BLE e confirmação | Rodar LLM ou computer-use |
| **n8n** | Workflows, integrações e ações | Decidir intenção ou ser o cérebro |
| **Nod** | Referência de produto e trust | Fazer parte do Compose ou modo privado |

## Mapa de privacidade

```text
Modo privado YBY (ADR 0005 + este ADR)
  Usuário → Core / SEED / UIs locais
              → Ollama / Mem0 / Open Notebook / n8n   [127.0.0.1]
              → audit JSONL local (sem PII de conteúdo)
              ✗ cloud APIs
              ✗ browser agent / computer-use
              ✗ connection service / Composio
              ✗ telemetria (default off)
```

| Fluxo | Regra |
|---|---|
| Fica local | Chat, Mem0, RAG, n8n local, vault SEED, audit, firmware offline queue |
| Pode ir ao Ollama local | Prompt + dados necessários da ferramenta **estruturada** (loopback) |
| Nunca sai sem consentimento | PII, áudio, agenda real, tokens, conteúdo de mensagens |
| Audit JSONL | IDs, tool, risk, status, actor, `args_digest`, `result_ref`, `error_code` — **sem** title/when, corpo de mensagem, tokens, senhas, paths com home, webhook bruto, stack |

O modo privado bloqueia cloud, Vane/web search no caminho padrão ([ADR 0005](0005-modo-privado-total.md)) e, por este ADR, também browser agent e telemetria.

## Política de HITL

1. **Risco em código** (`ActionRisk` / risk table): HIGH e CRITICAL **sempre**
   passam por aprovação humana antes da execução.
2. **Interrupt LangGraph** + `POST /approvals/{thread_id}` e
   `POST /wearable/confirm` são os canais de resume — não o “ok” implícito do LLM.
3. **Wearable** só confirma/nega; não executa tool nem roda modelo ([ADR 0006](0006-wearable-cliente-fino.md)).
4. **Recibo/audit** por ação sensível: `proposto → aprovado → executado|falhou`;
   negação gera `action_denied` (sem `executed`/`failed` de execução).
5. **Checker LLM** (inspirado no Nod): opcional, auxiliar, never-alone.
6. **Prompt injection** via páginas, e-mails ou busca: no privado, não há browser;
   resultados de tools/busca entram como dados não autorizadores.
7. Ações irreversíveis (apagar, publicar, pagar, escrever fora de sandbox) = CRITICAL
   ou HIGH conforme tabela — nunca auto.

## Política de telemetria

- Default: **off**.
- Opt-in explícito, documentado, reversível.
- Sem equivalente ao “Share usage data” default-on do Nod.
- Logs locais (audit, cloud_usage do SEED quando houver nuvem) ≠ telemetria externa.

## Política de browser agent

- **Proibido** no modo privado.
- Futuro: somente com **ADR dedicado**, perfil opt-in, isolamento (sandbox),
  hardware/modelo adequados (tools + contexto amplo), **fora** do Compose privado.
- Não roda no `yby-watch`.

## Política de agenda real

1. Antes: fixture simulada + `CalendarPort` + métricas + egress loopback.
2. Depois: API estruturada (ex. CalDAV/provedor com OAuth explícito) — **nunca**
   scraping/browser.
3. Pré-requisitos: recibo de execução, HITL estável, port estável.
4. Create / update / delete de eventos = HITL obrigatório.

## Política de firmware e wearable

- **`yby-watch`**: canônico do firmware, sensores, BLE, haptics, fila offline.
- **`yby-core`**: contrato HTTP/MQTT (`/wearable/*`, allowlist de tópicos).
- **`YBY`**: produto e requisitos de experiência.
- Relógio = cliente fino: sem LLM, sem computer-use, sem MCP no wrist.

## Critérios de aceite (desta decisão documental)

- [x] ADR `0008` criado com status Aceito.
- [x] `docs/roadmap.md` atualizado com fases A–F.
- [x] README / segurança / arquitetura apontam o ADR (docs only).
- [x] Nenhum código de runtime alterado nesta mudança.
- [x] Nenhum merge realizado pelo agente.
- [x] Nenhum serviço novo / Nod / Compose alterado.
- [x] Perguntas bloqueantes registradas abaixo com respostas aprovadas.

## Riscos

| Risco | Mitigação |
|---|---|
| Pressão para “igualar o Nod” cedo | Este ADR + Function over Form; browser só com ADR futuro |
| Checker LLM virar gate único | Proibido; HITL em código obrigatório para HIGH/CRITICAL |
| PII no audit | Redação / digest; critérios do recibo |
| Drift de firmware entre repos | `yby-watch` canônico; Core só contrato |
| Agenda real via atalho browser | Bloqueado explicitamente |
| Telemetria “ligada sem querer” | Default off; revisão em qualquer dependência nova |

## Perguntas bloqueantes (resolvidas)

| # | Pergunta | Resposta aprovada |
|---|---|---|
| 1 | Computer-use no caminho privado? | **Nunca** |
| 2 | Hardware para browser agent agora? | Não no v1; só avaliação futura com ADR |
| 3 | Agenda real? | Só API estruturada **após** recibo + HITL + CalendarPort |
| 4 | Telemetria? | **Default off** |
| 5 | Fonte do firmware? | **`yby-watch` canônico**; Core = contrato; YBY = produto |

## Referências

- Nod: blog, docs What is Nod, GitHub `n8n-io/nod`, Security model, Privacy, Local models.
- YBY Core: ADR 0001, 0003, 0005, 0006; `docs/modelos.md`; `docs/seguranca.md`;
  `docs/yby-watch-core-v0.1.md`.
- YBY SEED: `DECISIONS.md` (D3/D4/D12 local-first e economia); safety allowlist.
- Princípio: **Function over Form**.
