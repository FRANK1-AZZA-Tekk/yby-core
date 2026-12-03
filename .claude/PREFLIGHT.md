# Pre-flight YBY — antes de abrir PR com ajuda de agente

Inspirado na *ideia* de checklists públicos; conteúdo **próprio** do YBY.

- [ ] Diff mínimo; sem refatoração cosmética fora do escopo.
- [ ] Sem secrets, tokens, `.env` real, chaves Mem0/n8n/WebUI no Git.
- [ ] Sem PII, saúde, voz ou memória pessoal em fixtures/logs do PR.
- [ ] `YBY_PRIVATE_MODE` / browser agent: se a mudança toca rede ou UI
      de pesquisa, documentar impacto no modo privado.
- [ ] Skills/hooks/commands **não** adicionam auto-approve de ferramentas
      (`auto_approve: false` / sem ACL).
- [ ] Skills/agentes não autorizam write, MQTT, pio, shell, Mem0 sensível,
      credenciais ou browser no privado.
- [ ] Sem novos serviços no Compose sem ADR.
- [ ] Sem dependências novas sem aprovação explícita.
- [ ] Runtime `app/` e scripts testados ou explicitamente “docs-only”.
- [ ] Links de ADR/docs atualizados se a decisão for estrutural.
- [ ] Telemetria continua default off.
