# YBY OS v0.2 — Arquitetura consolidada

## Princípio

YBY é um exocórtex vestível distribuído, local-first e orientado a eventos.

- **YBY Watch / Reflex:** LilyGO T-Watch S3 Plus; interface corporal, sensores, haptics, fallback e regras locais.
- **YBY Gateway:** Xiaomi 12; voz, cache, fila, rede, ações móveis autorizadas.
- **YBY Mind / Core:** PC; memória, agentes, LLM, automações e ferramentas MCP.
- **YBY Edge 30:** conectividade móvel independente quando necessário.

O relógio não é o cérebro da IA. Ele percebe, mostra, confirma e sobrevive offline.

## Arquitetura

```text
CORPO
  voz, pulso, movimento, sono, local
        ↓
YBY WATCH / REFLEX
  HUD, haptics, sensores, fallback
        ⇅ BLE-first / Wi-Fi sob demanda
YBY GATEWAY
  Xiaomi 12: voz, cache, fila, ações móveis
        ⇅ Tailscale / rede local
YBY MIND / CORE
  PC: memória, agentes, LLM, automações
        ↓
MUNDO
  agenda, casa, mensagens, arquivos, serviços
```

## Camadas

| Camada | Componente | Função |
|---|---|---|
| Hardware | `yby-hal` | Display, touch, IMU, microfone, alto-falante, vibração, PMU e RTC |
| Sistema | `yby-shell` | Boot, FreeRTOS, energia, rede, permissões e serviços |
| Interface | `yby-ui` | LVGL, HUD, launcher, cartões e apps |
| Voz | `yby-voice` | Wake word, captura, ASR, LLM e TTS |
| Agente | `yby-agent` | Intenção, plano, ferramentas MCP e confirmação |
| Memória | `yby-memory` | Contexto, preferências, rotina e histórico |
| Sensores | `yby-sense` | Gesto, atividade, sono, orientação e alertas |
| Energia | `yby-power` | Deep sleep, wake por pulso, rádios e PMU |
| Fallback | `yby-offline` | Fila, alarmes, regras locais e modo de emergência |

## Decisões de melhoria

1. **Substituir “sempre ativo” por “sempre disponível”.** O sistema usa níveis de atenção: corpo, vigília, ativação, contexto e sono.
2. **BLE-first.** Wi-Fi só é ativado quando necessário; LoRa e GPS permanecem desligados no MVP.
3. **IA local limitada no relógio.** Apenas wake word, gestos, regras e fallback determinístico.
4. **Separação Reflex/Mind.** O relógio executa reflexos; PC e celular raciocinam.
5. **MCP seguro.** Ferramentas pequenas, auditáveis, com escopo e confirmação para ações sensíveis.
6. **Energia medida.** Cada modo deve ter metas de consumo e bateria medidas no hardware real.
7. **FreeRTOS disciplinado.** Tarefas separadas por núcleo, prioridades moderadas, filas e watchdog.
8. **Privacidade por padrão.** Áudio só é capturado após wake word; dados sensíveis permanecem locais.

## Modos de energia

```text
MODO CORPO
  IMU ativo, RTC ativo
  microfone desligado
  Wi-Fi desligado
  BLE em janelas curtas
  LoRa desligado
  GPS desligado

MODO VIGÍLIA
  IMU detecta pulso
  microfone liga por 3–8 s
  wake word roda local

MODO SESSÃO
  BLE/Wi-Fi ativo
  áudio streaming
  HUD ativa
  timeout de 20–60 s

MODO SONO
  sem voz
  sem rede contínua
  apenas alarmes e sensores
```

## Ferramentas MCP

| Ferramenta | Risco | Política |
|---|---|---|
| `watch.vibrate` | Baixo | Automática |
| `watch.notify` | Baixo | Automática |
| `reminder.create` | Baixo | Automática |
| `calendar.create_event` | Médio | Confirmação |
| `message.send` | Alto | Confirmação obrigatória |
| `home.control` | Alto | Confirmação por dispositivo |
| `file.read_private` | Alto | Escopo restrito |
| `phone.call` | Alto | Confirmação obrigatória |
| `system.execute` | Crítico | Proibido por padrão |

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

## Estrutura proposta

```text
yby-os/
├─ main/
├─ components/
│  ├─ yby_hal/
│  ├─ yby_shell/
│  ├─ yby_ui/
│  ├─ yby_voice/
│  ├─ yby_wakeword/
│  ├─ yby_agent/
│  ├─ yby_sense/
│  ├─ yby_power/
│  └─ yby_offline/
├─ apps/
├─ assets/
├─ models/
├─ server/
└─ docs/
```

## Roadmap

| Fase | Entrega | Critério de sucesso |
|---|---|---|
| P0 | Diagnóstico e baseline | Periféricos validados e consumo medido |
| P1 | YBY Reflex | Relógio acorda, mostra HUD, vibra e funciona offline |
| P2 | YBY Link | BLE confiável com Xiaomi 12 e notificações |
| P3 | YBY Voice | “YBY” ativa sessão e responde por fone |
| P4 | YBY Mind | Memória, agentes e ferramentas MCP seguras |
| P5 | YBY Sense | Gestos, atividade, sono e automações locais |
| P6 | YBY Mesh | LoRa opcional para mensagens e telemetria |

## Referências

- LilyGoLib e T-Watch S3 Plus Quick Start.
- ESP-Brookesia v0.7: HAL, General Service, AI Agent e AI Expression.
- XiaoZhi ESP32: voz bidirecional e MCP.
- microWakeWord: wake word INT8 no ESP32-S3.
- OWASP MCP Security Cheat Sheet.
- ESP-IDF: FreeRTOS, sleep modes e power management.
