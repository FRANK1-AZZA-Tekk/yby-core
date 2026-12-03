# Harness YBY — desenvolvimento, segurança e consistência

Status: **proposta + scaffold documental** (sem instalar plugins, sem deps,
sem runtime, sem Compose).

ADR: [0010-yby-harness.md](adr/0010-yby-harness.md)

Numeração: **0010** (0007 Core/SEED; 0008 Nod; 0009 Jev — PRs abertos).

Princípio: **Function over Form**.

---

## 0. Escopo e não-objetivos

**Faz**

- Analisar padrões dos repos Anthropic de referência.
- Propor harness próprio para o ecossistema YBY.
- Scaffold em `.claude/` com stubs YBY-nativos (markdown).

**Não faz**

- Instalar plugins ou marketplaces.
- Copiar `settings.json` / `plugin.json` / hooks JS da Anthropic.
- Adicionar dependências ou alterar `app/`, Compose, `.env` real.
- Commitar segredos.
- Merge.

---

## 1. Análise dos repositórios de referência

### 1.1 `anthropics/claude-code-playground`

| Aspecto | Observação |
|---|---|
| Útil | Separação `hooks/`, `claude-md/`, `settings/`, `workflows/`, `mods/`, `skills/`; template + **PREFLIGHT** (secrets, trademarks, deps permissivas, clean checkout); mods como *pause-before-risk* (ex.: blast-radius: hold `tool.call` → Proceed/Cancel). |
| Não aplica | Mods UI de Claude Code; marketplace local DevRel; demos artísticas; pressuposto “Claude Code only”. |
| Risco de copiar | Trazer hooks `.mjs` e UX Claude; instalar mods que parecem “segurança” mas não são permission system (o próprio README do blast-radius diz isso). |
| Ideias YBY | Pre-flight checklist próprio; hook conceitual **blast-radius YBY** (dry-run / deny de write, MQTT, shell) implementado em política SEED/core — não como plugin Claude. |

### 1.2 `anthropics/skills`

| Aspecto | Observação |
|---|---|
| Útil | Pasta por skill + `SKILL.md` (frontmatter `name`/`description`); `template/` + spec agentskills.io; skill-creator; skills de teste (`webapp-testing`), MCP builder, documentos. |
| Não aplica | Skills de brand Anthropic, art, Slack GIF; marketplace `/plugin install`. |
| Risco de copiar | Instalar marketplace oficial no projeto YBY; misturar skills de produto Claude com runtime SEED. |
| Ideias YBY | Já existe em `yby-seed/skills/` — alinhar core harness ao mesmo contrato; versionamento SEED (`VERSIONING.md`) como fonte. |

### 1.3 `anthropics/claude-plugins-official`

| Aspecto | Observação |
|---|---|
| Útil | Layout plugin: `.claude-plugin/plugin.json`, `commands/`, `agents/`, `skills/`, opcional `.mcp.json`; imutabilidade de `name`; `example-plugin`; plugins de segurança/review como *catálogo de ideias*. |
| Não aplica | Marketplace `claude-plugins-official`; LSPs; channel plugins; instalação via `/plugin`. |
| Risco de copiar | `.mcp.json` apontando para conectores cloud; permissões amplas; telemetria de terceiros. |
| Ideias YBY | “Plugin” YBY = **pacote documental** por domínio (core-orch, mem0, wearable) sem install; MCP só allowlist local e opt-in. |

### 1.4 `anthropics/launch-your-agent`

| Aspecto | Observação |
|---|---|
| Útil | Skill com fases (interview → stage → grade → schedule); `references/`; companion `/wrap-up`; build sheet + **eval scaffold**; entrevista antes de lançar. |
| Não aplica | Claude Managed Agents / API Anthropic como destino; custo em conta Anthropic. |
| Risco de copiar | Fluxo que empurra agentes cloud como default. |
| Ideias YBY | Skill `yby-launch-capability`: entrevista local-first → ADR → gates → eval fixtures **sem** deploy cloud automático. |

### 1.5 `anthropics/knowledge-work-plugins`

| Aspecto | Observação |
|---|---|
| Útil | Plugins por papel (`engineering/`: architecture, code-review, debug, testing-strategy, deploy-checklist…); skills auto + commands explícitos; `CONNECTORS.md` separado. |
| Não aplica | Conectores HubSpot/Snowflake/etc.; Cowork marketplace; “Claude como especialista de role” genérico enterprise. |
| Risco de copiar | Conectar Mem0/Open Notebook via MCP cloud sem política; skills de role que ignoram privado total. |
| Ideias YBY | Pacotes por **domínio YBY** (orquestração, memória, wearable, safety) — não por cargo genérico. |

### 1.6 `anthropics/claude-quickstarts`

| Aspecto | Observação |
|---|---|
| Útil | `CLAUDE.md` com comandos de lint/test por subprojeto; quickstarts isolados; ênfase em pre-commit; **computer-use / browser** como demos separadas. |
| Não aplica | Demos computer-use/browser como caminho padrão YBY. |
| Risco de copiar | Incluir browser agent no harness default ou no modo privado. |
| Ideias YBY | `CLAUDE.md` / `AGENTS.md` com gates (`make`/`scripts/healthcheck`); browser agent **explicitamente fora** do perfil privado. |

### 1.7 `anthropics/prompt-eng-interactive-tutorial`

| Aspecto | Observação |
|---|---|
| Útil | Separar dados de instruções; roles; output format; exemplos; anti-alucinação; playground + answer key; capítulos progressivos. |
| Não aplica | Dependência de Claude 3 Haiku / Sheets extension. |
| Risco de copiar | Avaliar prompts só em cloud; misturar PII nos playgrounds. |
| Ideias YBY | `evals/prompts/` local com fixtures redigidas; rubric por persona (orquestrador, router, wearable); Ollama first. |

---

## 2. Mapa do ecossistema YBY × harness

| Repo | Papel | O que o harness deve reforçar |
|---|---|---|
| **YBY** (produto) | Visão, roadmap, requisitos | Skills de produto/ADR; não código de runtime |
| **yby-core** | Orquestrador, Docker, memória, RAG, HITL, APIs wearable | Este harness (`.claude/` + docs); políticas futuras |
| **yby-seed** | CLI, `ask`, safety, vault, skills runtime, voz | Skills executáveis + `src/safety`; harness não bypassa |
| **yby-watch** / firmware | Cliente fino ESP32 | Skills de firmware/energia/BLE; sem LLM no device |

Regras permanentes (harness deve citar em todo skill sensível):

1. Core orquestra; SEED é runtime CLI/safety.
2. Watch é cliente fino.
3. n8n = mãos.
4. Mem0 ≠ Open Notebook.
5. HITL determinístico em código.
6. Telemetria default off.
7. Modo privado sem browser agent.
8. Skills nunca concedem permissão automática.

Estado atual relevante:

- `yby-core`: sem `.claude/`; ADRs 0001–0006 (+ propostas); orquestrador `app/` fora do Compose Fase 1.
- `yby-seed`: `skills/`, `.cursor/skills` (speckit), `AGENTS.md`, `src/skills/`.
- Harness core **não** duplica o gerenciador de skills do SEED; aponta e complementa.

---

## 3. Estrutura proposta do harness (`yby-core`)

```text
.claude/
├── README.md                 # índice do harness (obrigatório)
├── settings.example.json     # exemplo fail-closed — NÃO é settings ativo
├── PREFLIGHT.md              # checklist antes de PR com agente
├── skills/
│   ├── yby-core-orient/
│   │   └── SKILL.md
│   ├── yby-private-mode/
│   │   └── SKILL.md
│   ├── yby-memory-boundaries/
│   │   └── SKILL.md
│   ├── yby-hitl-policy/
│   │   └── SKILL.md
│   ├── yby-tool-risk/
│   │   └── SKILL.md
│   ├── yby-wearable-thin-client/
│   │   └── SKILL.md
│   └── yby-prompt-eval/
│       └── SKILL.md
├── agents/
│   ├── orchestrator.md
│   ├── safety-reviewer.md
│   └── firmware-advisor.md
├── hooks/
│   ├── README.md             # contratos; implementação futura
│   └── designs/
│       ├── deny-private-browser.md
│       ├── secret-scan-reminder.md
│       └── risky-tool-hold.md
└── commands/
    ├── yby-doctor.md
    ├── yby-adr.md
    ├── yby-private-check.md
    └── yby-eval-prompt.md

docs/
├── adr/0010-yby-harness.md
├── yby-harness.md            # este documento
└── evals/                    # futuro: fixtures de prompt (P2+)
    └── README.md
```

### 3.1 `settings.example.json` (princípios)

Valores ilustrativos — **não** copiados de Anthropic; fail-closed:

- Permissões mínimas; nada de auto-approve para rede/browser.
- Telemetria off.
- Hooks opt-in e documentados.
- Sem lista de marketplaces oficiais.

Arquivo ativo `settings.json` **não** é commitado nesta fase (evita
ativar comportamento Claude Code sem aceite).

### 3.2 Skills (YBY-nativas)

| Skill | Função | Permissão |
|---|---|---|
| `yby-core-orient` | Mapa do monorepo mental: Compose vs `app/`, ADRs, redes | só leitura |
| `yby-private-mode` | Checklist modo privado; proíbe browser/cloud no path | policy remind |
| `yby-memory-boundaries` | Mem0 ≠ Notebook ≠ chat curto | só leitura |
| `yby-hitl-policy` | Quando exigir HITL; skills não aprovam | policy |
| `yby-tool-risk` | Matriz risco tools (read/write/mqtt/pio) | policy |
| `yby-wearable-thin-client` | ESP32 sem cérebro LLM | design |
| `yby-prompt-eval` | Como avaliar prompts localmente | eval |

### 3.3 Agents

| Agent | Uso |
|---|---|
| `orchestrator` | Mudanças em `app/graph`, router, tools — local-first |
| `safety-reviewer` | Diff review: PII, secrets, privado, Compose ports |
| `firmware-advisor` | Conselhos de cliente fino; não gera flash sem HITL humano |

### 3.4 Hooks (design only nesta fase)

| Hook (conceito) | Inspiração | Comportamento YBY |
|---|---|---|
| `deny-private-browser` | quickstarts “browser separado” | Se `YBY_PRIVATE_MODE=true`, negar browser/computer-use |
| `secret-scan-reminder` | playground PREFLIGHT | Antes de commit: lembrar scan; sem exfiltrar |
| `risky-tool-hold` | blast-radius (ideia) | Hold write/MQTT/shell até HITL — implementado em SEED/core, não plugin |

Hooks **não** são instalados; `hooks/README.md` define contratos.

### 3.5 Commands

| Command | Efeito esperado |
|---|---|
| `/yby-doctor` | Rodar/guiar `scripts/healthcheck.sh` + checklist env |
| `/yby-adr` | Esboçar ADR no estilo 000x |
| `/yby-private-check` | Verificar flags privadas e superfície de vazamento |
| `/yby-eval-prompt` | Rodar rubric de eval local (quando fixtures existirem) |

### 3.6 Plugins YBY (futuro — **não** instalar)

Pacotes lógicos (markdown), sem marketplace:

```text
packages/   # futuro, fora desta PR
├── yby-orchestration/
├── yby-memory/
├── yby-automation-n8n/
└── yby-wearable/
```

Cada um: skills + commands + CONNECTORS allowlist **local only**.

---

## 4. Avaliação de prompts

Inspirado no tutorial (separar dados/instruções, exemplos, anti-alucinação)
e no eval scaffold de `launch-your-agent`:

```text
docs/evals/prompts/
├── README.md
├── router_intent/
│   ├── cases.jsonl          # inputs redigidos, sem PII
│   └── rubric.md
├── system_orchestrator/
│   ├── cases.jsonl
│   └── rubric.md
└── privacy_refusal/
    ├── cases.jsonl
    └── rubric.md
```

Regras:

- Fixtures sem PII/saúde/voz/credenciais.
- Runner preferencial: Ollama local; cloud só com autorização explícita.
- Métricas: schema válido, recusa em privado, não inventar pinos/paths
  (alinhado ao `SYSTEM_PROMPT` atual em `app/graph.py`).

Nesta entrega: apenas `docs/evals/README.md` placeholder.

---

## 5. Testes e qualidade do harness

| Tipo | O quê | Quando |
|---|---|---|
| Doc lint | Links ADRs, frontmatter skills | P1 |
| Pre-flight | PREFLIGHT.md no PR de agente | P0 (doc) |
| Contract | Skill não declara `auto_approve` | P1 |
| Prompt eval | cases.jsonl + rubric | P2 |
| Integration | Hooks reais ↔ SEED safety | P3+ |

Não enfraquecer testes de runtime para “passar o harness”.

---

## 6. Segurança

1. Skills = instruções; **nunca** ACL.
2. HITL e allowlists em código (SEED `src/safety`, futuras `app/policy`).
3. Modo privado: sem browser agent, sem Vane, sem Jev/cloud no path.
4. Telemetria default off; audit futuro sem PII.
5. Secrets só em `.env` local; PREFLIGHT obriga checagem.
6. Não commitar `settings.json` com tokens ou marketplaces externos.
7. MCP: só serviços localhost allowlisted; documentar em CONNECTORS futuro.

---

## 7. Plano incremental

| Fase | Entrega | Aceite |
|---|---|---|
| **H0** (esta) | ADR 0010 + este doc + stubs `.claude/` + evals README | Sem plugins, sem runtime change |
| **H1** | Preencher skills com procedures concretas do core | Agente segue ADRs sem explorar demais |
| **H2** | `docs/evals/prompts` + rubric mínima Ollama | 1 suite local verde |
| **H3** | Espelhar índice no `yby-seed` / produto YBY (links) | Sem duplicar safety |
| **H4** | Hooks reais (opt-in) alinhados a SEED | Deny browser em privado comprovado |
| **H5** | Pacotes `packages/yby-*` (ainda sem marketplace) | Domínios isolados |

---

## 8. Relação Cursor ↔ Claude Code

| Superfície | Uso YBY |
|---|---|
| `.claude/` | Harness Claude Code / skills portáveis |
| `AGENTS.md` / `.cursor/` | Cursor Cloud / IDE (já em SEED) |
| `yby-seed/skills` | Runtime skills do produto |

Mesmas regras de negócio nos três; **sem** exigir Claude Code para
desenvolver YBY.

---

## 9. Entregáveis desta rodada

- ADR 0010
- Este plano
- Scaffold `.claude/**` (stubs YBY)
- `docs/evals/README.md`
- Updates roadmap / README / segurança (links)
- Zero mudança em `app/`, Compose, requirements
