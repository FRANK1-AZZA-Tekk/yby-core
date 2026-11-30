# YBY Product Brief v0.1

## Visão

YBY é um exocórtex vestível distribuído, local-first e orientado a eventos.

Ele amplifica atenção, memória, autonomia e bem-estar sem transformar o relógio em um celular no pulso.

## Nós do ecossistema

| Nó | Papel |
|---|---|
| YBY Watch / Reflex | LilyGO T-Watch S3 Plus: sensores, HUD, haptics, fallback e regras locais |
| YBY Gateway | Xiaomi 12: voz, cache, fila, rede e ações móveis autorizadas |
| YBY Mind / Core | PC com YBY SEED: memória, agentes, LLM, automações e ferramentas MCP |
| YBY Voice | Baseus Bowie MC2 Air: canal principal de voz e resposta |
| YBY Edge 30 | Conectividade móvel independente quando necessário |

## Jobs to Be Done

| Job | Resultado esperado | Nó responsável |
|---|---|---|
| Capturar pensamento sem tirar as mãos | Nota, lembrete ou tarefa registrada | Fone + Xiaomi 12 + PC |
| Saber se vale interromper atenção | Vibração curta, resumo e ação rápida | Relógio + Xiaomi 12 |
| Proteger foco | Modo foco, silêncio seletivo e resumo posterior | Relógio + PC |
| Continuar orientado fora de casa | Alarmes, localização limitada e fallback | Relógio + Xiaomi 12 |
| Continuar útil sem rede | Relógio, alarmes, sensores e fila offline | Relógio |
| Obter resposta rápida e privada | Wake word local e roteamento | Fone + Gateway + PC |

## Princípios

1. **Function over Form:** funcionalidade antes de estética.
2. **Local-first:** dados sensíveis permanecem locais.
3. **Event-driven:** o sistema reage a eventos, não fica escutando continuamente.
4. **Glanceable:** cada tela responde em até 2 segundos.
5. **Haptics significativos:** vibração apenas para eventos relevantes.
6. **Fallback determinístico:** o relógio continua útil offline.
7. **Least privilege:** ferramentas MCP têm escopo mínimo.
8. **Human-in-the-loop:** ações sensíveis exigem confirmação.

## Métricas de sucesso

- Tempo até primeira resposta de voz.
- Taxa de reconhecimento do wake word “YBY”.
- Consumo de bateria por modo.
- Taxa de ações confirmadas corretamente.
- Taxa de falsos positivos de notificação.
- Tempo de recuperação após perda de conexão.
- Satisfação após 7 dias de uso contínuo.

## MVP

### YBY v0.1 — Corpo Vivo

1. Diagnóstico de hardware.
2. Relógio e bateria.
3. Vibração.
4. Gesto de levantar pulso.
5. HUD básica.
6. BLE pareado com Xiaomi 12.
7. Notificações.
8. Fila offline.

### YBY v0.2 — Voz YBY

1. Wake word “YBY” local.
2. Captura de áudio.
3. Gateway no Xiaomi 12 ou PC.
4. ASR + LLM + TTS.
5. Três ferramentas MCP.
6. Confirmação no relógio.

### YBY v0.3 — Memória e Contexto

1. Memória local.
2. Rotina.
3. Foco.
4. Saúde.
5. Casa.
6. Agentes autônomos limitados.
