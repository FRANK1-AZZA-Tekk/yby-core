# Segurança — YBY Core

## Regras da Fase 1

1. **Somente localhost** — todas as portas em `127.0.0.1`.
2. **Sem exposição direta à internet** — sem Traefik/Caddy público nesta fase.
3. **Segredos só no `.env`** — nunca no Git.
4. **Auth ligado** no Open WebUI (`WEBUI_AUTH=true`).
5. **Mem0** exige `MEM0_API_KEY` não vazio e header `X-API-Key` em toda operação.

## Modo privado total

Para notas, saúde, reuniões e dados pessoais:

```bash
./scripts/start.sh --private
```

Efeitos:

- Web search do Open WebUI desligado
- Vane não sobe
- Sem APIs de nuvem no caminho padrão
- Apenas modelos locais (Ollama)
- Qualquer integração futura tipo Jev/TypeSafe **permanece proibida**
  (`YBY_PRIVATE_MODE=true` ⇒ fail closed)

Ver [ADR 0005](adr/0005-modo-privado-total.md).

## Harness de desenvolvimento (agentes)

O scaffold `.claude/` orienta agentes de código. Regras:

- Não instalar marketplaces/plugins de terceiros neste repo sem ADR.
- Skills **não** são ACL; HITL e safety em código mandam.
- Modo privado: harness deve negar browser/computer-use.
- Telemetria default off; ver `settings.example.json` (exemplo, não ativo).

Detalhe: [yby-harness.md](yby-harness.md), [ADR 0010](adr/0010-yby-harness.md).

## Nod e limites de privacidade

Extensões de privacidade e limites ([ADR 0008](adr/0008-nod-privacidade-e-limites-do-yby.md)):

- Telemetria **default off**; egress só com consentimento explícito.
- Modo privado: **sem** browser agent / computer-use; só ferramentas estruturadas.
- HITL determinístico em código para HIGH/CRITICAL; LLM não é a única barreira.
- Nod da n8n Labs é **referência**, não componente do Compose.

## Decisões tipadas externas (Jev) — regras futuras

Planejamento apenas; **não** instalado, **não** no Compose, **desligado** por
padrão. Ver [ADR 0009](adr/0009-jev-camada-opcional-decisoes.md) e
[jev-integration-plan.md](jev-integration-plan.md).

1. `YBY_JEV_ENABLED=false` é o padrão; telemetria externa permanece default off.
2. Memória pessoal, saúde, voz, credenciais e conteúdo sensível **nunca** saem
   para o Jev.
3. Toda chamada (ou bloqueio) deve gerar audit **sem PII** (digest, não payload).
4. Políticas em código e HITL (HIGH/CRITICAL) têm precedência; Jev nunca autoriza sozinho.
5. Kill switch: desligar a flag ou ativar modo privado — efeito imediato.
6. Shadow mode antes de opt-in efetivo (ver plano).


## Política de voz (preparação — Fase 5)

- Só clone voz com **consentimento explícito**.
- Não use voz de celebridades, familiares ou terceiros sem autorização.
- Amostras de voz ficam locais; criptografe quando possível.
- Permita exclusão completa dos dados de voz.

## Acesso pela rede local

Por padrão os serviços escutam só em `127.0.0.1` neste host.
Para outro dispositivo na LAN (não recomendado sem VPN na Fase 1):

1. Entenda o risco (qualquer um na rede pode tentar acessar).
2. Prefira SSH tunnel ou VPN (Fase 7: Tailscale).
3. Não abra portas no roteador.

## Apagar dados pessoais

| Dado | Como apagar |
|---|---|
| Chat Open WebUI | UI do Open WebUI ou apague `data/open-webui/` |
| Mem0 | `DELETE /memories?user_id=...` ou apague `data/mem0/` + coleção Qdrant |
| Open Notebook | UI / `data/open-notebook/` + `data/surrealdb/` |
| n8n | UI / `data/n8n/` |

Sempre pare a stack antes de apagar pastas: `./scripts/stop.sh`.
