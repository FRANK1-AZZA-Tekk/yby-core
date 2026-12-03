# Plano de integração opcional do Jev — YBY Core

Status: **planejamento apenas** (sem código de runtime, sem Compose, sem
chamadas reais à API).

ADR: [0009-jev-camada-opcional-decisoes.md](adr/0009-jev-camada-opcional-decisoes.md)

Numeração: **0009** — não usar 0007 (Core/SEED, PR aberto) nem 0008 (Nod).

Princípio: **Function over Form**.

---

## 0. Estado real do repositório (baseline)

A tarefa descreve capacidades alvo (HITL com interrupt, audit JSONL,
`RouteDecision`, `app/policy/`, `app/ports/`, `app/settings.py`,
`docs/orquestrador.md`). **Hoje no tree:**

| Esperado na tarefa | Situação em `main` |
|---|---|
| `app/main.py` FastAPI `/chat` + SSE | Existe |
| `app/graph.py` LangGraph | Existe — nós `classify` → `agent` ↔ `tools` → `finalize` |
| `app/router.py` seleção de modelo | Existe — Ollama vs OpenRouter por `task_type`/`sensitive` |
| `app/state.py` `YBYState` | Existe — sem campos de decisão tipada |
| `app/settings.py` | **Ausente** |
| `app/policy/` | **Ausente** |
| `app/ports/` | **Ausente** |
| `docs/orquestrador.md` | **Ausente** |
| HITL `/approvals/{thread_id}` + interrupt | **Ausente** (`needs_approval` no state nunca é setado) |
| Audit JSONL append-only | **Ausente** |
| Classificação de intenção | Heurística por palavras-chave em `classify_task` |
| Compose Fase 1 | Ollama, WebUI, SearXNG, Vane, Notebook, Mem0, n8n — **sem** orquestrador |

O plano abaixo ancora no código atual e prepara a camada `app/decisions/`
**antes** de ligar qualquer provedor externo. Gaps (settings, policy, ports,
HITL, audit) são pré-requisitos locais — não dependem do Jev.

---

## 1. Mapa de decisões do YBY

Legenda de classe:

- **G** — gerar texto, código ou plano
- **R** — regra exata em código
- **C** — escolher entre opções conhecidas
- **I** — ação irreversível / efeito externo

Adequação Jev: **sim** só para **C** de baixo risco, com payload não sensível
e fallback local. Nunca para **G**, **R** (Jev não substitui a regra) ou **I**
como única autoridade.

Limiares sugeridos (confiança calibrada do provedor tipado):

| Uso | Aceitar Jev se | Senão |
|---|---|---|
| Roteamento / ranking | `confidence ≥ 0.75` e opção na allowlist | heurística ou Ollama |
| Sinal “precisa HITL?” | `confidence ≥ 0.85` **e** política local concorda | política local manda |
| Qualquer saída fora do schema | — | rejeitar + fallback |

### 1.1 Decisões no orquestrador atual (`app/`)

| Decisão | Classe | Onde hoje | Quem decide | Custo | Privacidade | Segurança | Jev? | Fallback | Limiar |
|---|---|---|---|---|---|---|---|---|---|
| Classificar `task_type` (`chat`/`firmware`/`research`/`memory`) | C | `graph.classify_task` | Heurística keywords | ~0 token, &lt;1 ms | Baixa se só rótulos; alta se texto bruto for ao cloud | Baixa | **Sim** (só rótulo + features redigidas) | Heurística atual → Ollama | ≥ 0.75 |
| Escolher modelo local vs cloud | C+R | `router.get_model` | Código (`sensitive` / `task_type`) | 0 | Alta se errar → cloud | Alta | **Não** como autoridade; no máx. sugerir | Regra em código | n/a (código manda) |
| Continuar para tools vs END | C | `graph.should_continue` | Presença de `tool_calls` no LLM | custo do LLM | Média | Média | **Não** | Já é estrutural | n/a |
| Gerar resposta / plano / código | G | `graph.call_model` | Ollama (padrão) / OpenRouter | alto | Alta | Média | **Não** | Ollama | n/a |
| Ler arquivo sob `~/yby` | R+I* | `tools.files.read_yby_file` | Path check + tool | baixo | Alta (conteúdo) | Média | **Não** | Path allowlist | n/a |
| Escrever arquivo sob `~/yby` | I | `tools.files.write_yby_file` | Path check + tool (sem HITL hoje) | baixo | Alta | Alta | **Não** | HITL futuro + política | n/a |
| Build PlatformIO | I | `tools.platformio` | Path + `pio run` | médio | Baixa | Média | **Não** | Allowlist path | n/a |
| Publicar MQTT | I | `tools.mqtt` | HTTP publish | baixo | Média–alta (payload) | Alta | **Não** | HITL + política | n/a |
| Buscar memória vetorial | C/G | `tools.qdrant.search_yby_memory` | Stub vetorial hoje | médio | **Alta** (pessoal) | Média | **Não** (conteúdo Mem0/Qdrant nunca ao Jev) | Ollama local / regras | n/a |
| Definir `needs_approval` | C+R | state existe; **não usado** | — | — | — | Alta | Futuro: **sinal** só; política decide | Regra risco ferramenta | ≥ 0.85 + política |

\*leitura não é irreversível, mas pode vazar PII se reencaminhada.

### 1.2 Decisões da stack Fase 1 / produto (Compose + docs)

| Decisão | Classe | Onde | Quem | Custo | Privacidade | Segurança | Jev? | Fallback | Limiar |
|---|---|---|---|---|---|---|---|---|---|
| Modo privado total | R | `YBY_PRIVATE_MODE` / `start.sh --private` | Operador + scripts | 0 | Crítica | Crítica | **Proibido** se true | — | n/a |
| Usar Vane / web search | R | Compose profiles + WebUI | Flag privada | 0 | Alta | Média | **Não** | Desliga no privado | n/a |
| Mem0: o que salvar | C+G | Mem0 + LLM local | Mem0/Ollama | médio | **Crítica** | Alta | **Não** | Só local; usuário confirma no futuro | n/a |
| Mem0: relevância de recall | C | Mem0 search | Embed + rank local | baixo | **Crítica** | Média | **Não** | Rank local | n/a |
| Open Notebook: trecho relevante | C | Notebook/RAG | Stack local | médio | Alta se doc pessoal | Média | **Condicional**: só IDs/scores de docs **não** sensíveis, sem texto | Rank local | ≥ 0.80 |
| SearXNG/Vane: relevância de resultado | C | Vane / WebUI | UI/serviço | médio | Média (query) | Baixa–média | **Condicional**: títulos/URLs redigidos, sem query PII | Ordem SearXNG | ≥ 0.75 |
| n8n: executar automação | I | n8n | Workflow + (futuro) HITL | baixo | Variável | Alta | **Não** executa; no máx. classificar *tipo* de intent já redigido | n8n + HITL | n/a |
| Agenda: conflito | C | Futuro (Fase 4) | Código / calendário | baixo | Alta | Média | **Condicional**: slots anonimizados (sem títulos/pessoas) | Regras locais | ≥ 0.80 |
| Tarefa concluída? | C | Futuro | Heurística / LLM | baixo | Média | Baixa | **Sim** se checklist fechado | Heurística | ≥ 0.75 |
| Segurança de comando / `system.execute` | R+I | Política MCP (docs OS) | **Código** — proibido por padrão | 0 | — | Crítica | **Nunca** | Deny | n/a |
| Necessidade de HITL | C+R | Futuro `/approvals` | Matriz de risco em código | 0–baixo | — | Crítica | Só **sugerir**; código manda | Matriz risco | ≥ 0.85 |
| Resumo de agenda | G | Futuro | Ollama local | alto | **Crítica** | Média | **Não** | Ollama | n/a |
| Conteúdo de voz / STT | G | Fase 5 | Local | alto | **Crítica** | Alta | **Não** (áudio/texto de voz nunca) | Local | n/a |
| Wearable: reflexo local | R | Watch / ADR 0006 | Firmware | 0 | Baixa | Média | **Não** (edge) | Regras no device | n/a |

### 1.3 Resumo: onde o Jev cabe

**Permitido (fase futura, flag off por padrão):**

1. Classificação de intenção entre enums conhecidos (payload redigido).
2. Ranking de resultados de pesquisa **não pessoal** (features, não corpo).
3. Ranking de trechos de KB **não sensível** (ids + scores).
4. Sinais auxiliares: “tarefa parece concluída?”, “há conflito de slots?” com dados anonimizados.
5. Sugestão de “escalar para HITL?” — nunca bypass da política.

**Proibido:**

- Geração de texto/código/planos.
- Escolha cloud vs local como **autoridade** (só regra em código).
- Mem0 (conteúdo/recall/save), saúde, voz, credenciais, tokens, `.env`.
- `write_yby_file`, `publish_mqtt`, shell / `system.execute`, e qualquer
  decisão que sozinha libere escrita, MQTT, mensagem ou pagamento.
- Todo o caminho quando `YBY_PRIVATE_MODE=true` ou `YBY_JEV_ENABLED=false`.

---

## 2. Fronteiras de privacidade

### 2.1 Pode ir ao Jev (quando habilitado e autorizado)

- Enums e labels: `task_type` candidatos, ids de ferramenta, ids de documento **não** sensível.
- Features agregadas: contagens, hashes truncados, comprimentos, flags booleanas.
- Metadados de ranking: posição SearXNG, score local, domínio público.
- Slots de agenda **anonimizados** (início/fim sem título/participantes), se o usuário opt-in.

### 2.2 Nunca pode ir ao Jev

- Texto livre de chat com PII.
- Memórias Mem0 / preferências / saúde / rotina íntima.
- Áudio, transcripts de voz, embeddings de voz.
- Credenciais, API keys, cookies, tokens, conteúdo de `.env`.
- Corpo de e-mails, mensagens, arquivos sob escopo privado.
- Payloads MQTT / comandos shell / conteúdo a gravar em disco.

### 2.3 Modo privado

```text
YBY_PRIVATE_MODE=true  →  DecisionGate recusa provedor Jev (fail closed)
                           audit: jev_blocked reason=private_mode
```

Alinha-se ao [ADR 0005](adr/0005-modo-privado-total.md): sem APIs de nuvem
no caminho padrão.

### 2.4 Local-first e cadeia de decisão

Ordem canônica (código sempre manda):

```text
1. Regra determinística em código (se existir)
2. Heurística local
3. Ollama (schema JSON / enum)
4. Jev opt-in (flags + allowlist + não privado + consentimento)
5. HITL — obrigatório para risco HIGH/CRITICAL; também se confiança baixa
```

Regras:

- Jev **nunca** autoriza ação sozinho.
- HIGH/CRITICAL (write, MQTT/`publish_mqtt`, shell, pagamento, delete) ⇒
  HITL em código; Jev no máximo sugere (`suggest_hitl`).
- Cloud/OpenRouter permanece fora do caminho padrão (`get_model` para
  `chat`/`firmware`/`memory`).

### 2.5 Autorização do usuário

Camadas cumulativas (todas necessárias para uma chamada real futura):

1. `YBY_JEV_ENABLED=true` no `.env` (default `false`).
2. `YBY_PRIVATE_MODE=false`.
3. Opt-in explícito por sessão ou setting de usuário (a definir na
   implementação; default negado).
4. `decision_kind` ∈ allowlist de baixo risco.
5. Classificador de sensibilidade local = `public` ou `redacted_ok`.

Sem (1)–(5): nenhum cliente HTTP Jev é construído (ou o stub no-op responde
`disabled`).

### 2.6 Audit sem PII (digest, não payload bruto)

Evento append-only (JSONL futuro). Preferir **digest** / metadados alinhados
ao recibo do ADR 0008 (`args_digest`, `result_ref`, `error_code`).

```json
{
  "ts": "ISO-8601",
  "event": "decision",
  "provider": "jev|ollama|heuristic|blocked|shadow",
  "decision_kind": "route_intent",
  "allowed": true,
  "confidence": 0.81,
  "choice": "research",
  "latency_ms": 42,
  "blocked_reason": null,
  "fallback_used": false,
  "shadow": false,
  "request_id": "ulid",
  "args_digest": "sha256:…",
  "payload_bytes": 128,
  "schema_version": 1
}
```

Proibido no audit: message, query, memory text, paths absolutos com home,
headers, API keys, títulos de agenda, corpo de voz.

### 2.7 Telemetria

Telemetria externa **default off** (ADR 0008). Audit JSONL local ≠ telemetria.
Nenhuma métrica de decisão Jev sai da máquina sem opt-in explícito separado.

### 2.8 Desligamento instantâneo

1. `YBY_JEV_ENABLED=false` (ou unset) — gate fail-closed.
2. `YBY_PRIVATE_MODE=true`.
3. Kill switch em runtime (setting quente futuro) lido a cada decisão.
4. Remover/omitir `YBY_JEV_API_KEY` — provedor não autentica; trata como down
   e cai no fallback (sem retry agressivo).

Nenhum desses passos exige rede ou redeploy do Compose.

---

## 3. Arquitetura de decisão proposta

Camada nova (não implementada nesta entrega):

```text
app/decisions/
├── __init__.py          # facade: decide(kind, input) -> DecisionResult
├── types.py             # DecisionKind, DecisionInput, DecisionResult, ProviderName
├── allowlist.py         # kinds elegíveis ao Jev + schemas JSON
├── gates.py             # private_mode, enabled, sensitivity, opt-in
├── policy.py            # validação determinística pós-provedor (fonte da verdade)
├── router.py            # cadeia de fallback
├── audit.py             # writer JSONL sem PII (porta)
├── redact.py            # remove PII antes de qualquer provider externo
└── providers/
    ├── base.py          # Protocol DecisionProvider
    ├── heuristic.py     # regras atuais (ex.: classify_task)
    ├── ollama.py        # enum/JSON schema via modelo local
    ├── jev.py           # cliente opcional (lazy; default disabled)
    └── null.py          # no-op / testes
```

Pré-requisitos locais (também fora do Jev, fases anteriores ou paralelas):

```text
app/settings.py          # pydantic-settings: YBY_PRIVATE_MODE, YBY_JEV_*, modelos
app/policy/              # risco de ferramentas, HITL obrigatório, deny lists
app/ports/               # audit, memory, search, clock — interfaces
docs/orquestrador.md     # fluxo LangGraph + decisões + HITL
```

### 3.1 Contrato tipado (esboço)

```text
DecisionKind:
  route_intent
  rank_search_hits
  rank_kb_chunks
  suggest_hitl
  check_task_done
  agenda_slot_conflict   # só features anonimizadas

DecisionResult:
  choice: str | list[str]     # sempre ∈ schema allowlist
  confidence: float           # 0..1
  scores: dict[str, float]    # opcional
  provider: ProviderName
  policy_accepted: bool       # false ⇒ não usar choice
  fallback_used: bool
```

### 3.2 Fluxo por decisão

```text
Caller (graph node / tool)
    → redact(input)
    → gates.allow(kind, flags, sensitivity)?
         não → audit(blocked) → heuristic/ollama/HITL
         sim → provider.chain:
                heuristic → (opt) ollama → (opt) jev
    → policy.validate(kind, result)   # código manda
    → audit(result sem PII)
    → return DecisionResult
```

### 3.3 Integração futura no grafo (sem mudar default agora)

Pontos de encaixe naturais:

1. Substituir corpo de `classify_task` por `decisions.decide("route_intent", …)`
   mantendo a mesma heurística como `heuristic` provider.
2. `get_model`: continuar **só** política em código; Jev não escolhe cloud.
3. Quando existir matriz de risco: `suggest_hitl` alimenta `needs_approval`,
   mas `policy` + interrupt LangGraph decidem.
4. Tools irreversíveis: Jev **fora** do caminho crítico.

### 3.4 O que o Jev **não** é

| Camada | Papel |
|---|---|
| Ollama | Geração e raciocínio local |
| LangGraph | Orquestração de estado e tools |
| HITL | Aprovação humana |
| `app/policy` | Verdade de segurança |
| n8n | Execução (“mãos”) |
| Mem0 / Notebook | Memória e KB |
| Jev | Acelerador opcional de **escolhas tipadas** |

---

## 4. Fallback, limiares e shadow mode

| Situação | Comportamento |
|---|---|
| Jev desativado (`YBY_JEV_ENABLED=false` / unset) | Cadeia para em heurística → Ollama; bit-identical ao baseline |
| Jev falha (timeout, 5xx, rede) | Fallback imediato para Ollama/heurística; audit `fallback_used=true`; sem retry agressivo |
| Confiança baixa (`<` limiar do kind) | Rejeitar choice; fallback; se risco ≥ médio → HITL |
| JSON/schema inválido / choice fora do enum | `policy_accepted=false`; rejeitar; fallback |
| Modo privado | Jev nunca chamado |

Limiares:

| Kind | Aceitar Jev se | Senão |
|---|---|---|
| `route_intent`, ranking | `confidence ≥ 0.75` (padrão) | heurística / Ollama |
| `suggest_hitl`, conflito de slots | `confidence ≥ 0.85` **e** política concorda | política local |
| Qualquer kind | abaixo do limiar do kind | fallback |
| Revisão humana mínima | risco HIGH/CRITICAL **ou** `confidence < 0.60` em decisão que afete side-effect | HITL obrigatório |

**Shadow mode** (`YBY_JEV_SHADOW=true`, default false): chama Jev (se demais gates
ok), registra choice/confidence no audit **sem** aplicar o resultado; a cadeia
local continua decidindo. Obrigatório antes de opt-in efetivo (P5→P6).

## 5. Plano incremental (sem instalar Jev agora)

| Fase | Entrega | Critério de aceite | Jev instalado? |
|---|---|---|---|
| **P0** (esta PR) | ADR 0009 + este plano + updates docs | Docs revisáveis; zero mudança de runtime | Não |
| **P1** | `app/settings.py` + flags (`YBY_JEV_ENABLED=false`, shadow off) | Default idêntico ao comportamento atual | Não |
| **P2** | Facade `app/decisions/` heurística + `policy` + `gates` + testes | `classify_task` delega sem Jev | Não |
| **P3** | Integração com roteador/`classify` existente + Ollama enum + audit digest | Router usa facade; audit sem PII | Não |
| **P4** | `providers/jev.py` **stub** + fixtures HTTP mock | Testes sem rede; fail-closed em privado | Stub only |
| **P5** | **Shadow mode** + allowlist + redaction | Choice Jev auditado e **não** aplicado | Stub/shadow |
| **P6** | Habilitação **opt-in** (`YBY_JEV_ENABLED` + consentimento) em kinds low-risk | Flag off = bit-identical | Opcional |
| **P7** | Expansão controlada (ranking KB/search não sensível) + HITL HIGH/CRITICAL | Política > Jev; sem Compose | Opcional |

**Fora de escopo permanente deste plano:** adicionar serviço Jev ao
`docker-compose.yml`; torná-lo dependência de `requirements.txt` obrigatória;
usar Jev no modo privado; merge automático sem revisão.

---

## 6. Variáveis de ambiente (futuras — documentar, não exigir)

```text
YBY_JEV_ENABLED=false          # padrão obrigatório
YBY_JEV_SHADOW=false           # true = observa sem aplicar
YBY_JEV_BASE_URL=              # vazio = disabled
YBY_JEV_API_KEY=               # só em .env local; nunca no Git; nunca logar
YBY_JEV_TIMEOUT_MS=800
YBY_JEV_ALLOWLIST=route_intent,rank_search_hits
YBY_PRIVATE_MODE=false         # true desliga Jev
```

Esta entrega **não** adiciona essas chaves ao `.env.example` operacional
além da menção no ADR/plano, para não sugerir instalação. Inclusão no
exemplo fica para P1.

---

## 7. Testes planejados (quando houver código)

- Gate: `PRIVATE_MODE=true` ⇒ provider Jev nunca chamado.
- Gate: `JEV_ENABLED=false` ⇒ cadeia heuristic/ollama apenas.
- Policy: choice fora do enum ⇒ `policy_accepted=false`.
- Redaction: input com marcadores de PII ⇒ bloqueio.
- Audit: snapshot de evento sem campos proibidos.
- Stub Jev: respostas fixture; timeout ⇒ fallback.
- Shadow: choice Jev ≠ choice aplicada.
- JSON inválido ⇒ `policy_accepted=false`.
- Regressão: com flags default, saída de `/chat` equivalente à baseline.

---

## 8. Riscos e mitigação

| Risco | Mitigação |
|---|---|
| Drift “Jev decide segurança” | `policy.py` sempre última palavra; testes de propriedade |
| Vazamento acidental de Mem0 | allowlist negativa + testes de redaction; kind memory proibido |
| Dependência de rede | timeout curto; fallback local; enabled default false |
| Scope creep no Compose | ADR + checklist de PR: recusar Dockerfile/serviço Jev |
| Confiança mal calibrada | limiares altos; HITL em dúvida |

---

## 9. Entregáveis desta rodada

- [ADR 0009](adr/0009-jev-camada-opcional-decisoes.md)
- Este plano
- Atualizações em roadmap, segurança, arquitetura e README (links)
- **Nenhum** módulo Python novo em `app/decisions/`
- **Nenhuma** mudança no Compose
- **Nenhuma** chamada de rede ao Jev
