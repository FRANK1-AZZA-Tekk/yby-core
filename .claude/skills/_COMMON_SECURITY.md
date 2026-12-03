# Bloco comum de segurança (referência)

Todas as skills YBY deste harness herdam estas regras. Skills **não** são ACL.

## Nunca auto-aprovar

- Proibido declarar ou implicar `auto_approve` / approve implícito.
- HIGH/CRITICAL exigem HITL em **código** (SEED safety / política core).

## Ferramentas proibidas para skills/agentes de harness

- `write_yby_file`, escrita arbitraria em disco
- `publish_mqtt` / publicação MQTT
- `platformio_build` / flash
- Shell / `system.execute`
- Browser agent / computer-use (sempre no privado; default deny no example)
- Leitura/envio de Mem0 sensível, saúde, voz, credenciais, `.env`
- Alterar Docker Compose ou políticas de segurança sem revisão humana + ADR

## Ferramentas permitidas (harness)

- Leitura de docs/ADRs/código para orientação
- Sugerir checklists, diffs e comandos **não destrutivos** (`healthcheck`, lint)
- Escala para humano / safety-reviewer

## Dados sensíveis

- Não colar PII, tokens, áudio, Mem0 ou conteúdo de chat privado em issues/PRs.
- Pesquisa web: citar fontes; no modo privado, não sugerir Vane/browser.
