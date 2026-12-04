# YBY WATCH CORE v0.1

> **Contratos hub-side (MQTT/Pydantic) SoT:** [yby-seed WATCH_CONTRACTS.md](https://github.com/FRANK1-AZZA-Tekk/yby-seed/blob/main/docs/WATCH_CONTRACTS.md).  
> Este doc é referência de produto/engenharia wearable; **não** substitui o hub seed nem o firmware em yby-watch. Ver ADR 0006 adendo.

## Objetivo

Entregar a base estável do YBY no LilyGO T-Watch S3 Plus.

Esta versão não inclui IA avançada, voz completa, LoRa, GPS contínuo ou automações complexas.

O foco é garantir que o relógio seja um nó corporal confiável: acorda, mostra status, vibra, lê sensores e sincroniza com o Xiaomi 12.

## Escopo

### Incluído

- Diagnóstico de hardware no boot.
- Display LVGL e HUD básica.
- Touch FT6236U.
- PMU AXP2101 e leitura de bateria.
- IMU BMA423 e gesto de levantar pulso.
- Vibração DRV2605L.
- RTC PCF85063A.
- BLE-first com Xiaomi 12.
- Notificações básicas.
- Fila offline.
- Modo corpo e modo sessão.
- Telemetria básica.

### Excluído

- Wake word e captura contínua de áudio.
- ASR, LLM e TTS no relógio.
- Wi-Fi permanente.
- LoRa.
- GPS contínuo.
- Automações complexas.
- Execução autônoma de ferramentas MCP.

## Estados

```text
BODY
  deep/light sleep
  IMU ativo
  RTC ativo
  microfone desligado
  Wi-Fi desligado
  BLE em janelas curtas
  LoRa desligado
  GPS desligado

AWAKE
  HUD ativa
  IMU ativo
  BLE disponível
  microfone desligado

LINKED
  BLE conectado ao Xiaomi 12
  notificações ativas
  sincronização disponível

OFFLINE
  sem BLE
  fila local ativa
  relógio e alarmes funcionam

SLEEP
  modo noturno
  alarmes e sensores mínimos
```

## HUD inicial

```text
┌──────────────────────────┐
│  YBY ● CONECTADO          │
│                           │
│  14:32                    │
│  Bateria: 72%             │
│  Movimento: ativo         │
│                           │
│  [ Status ]  [ Silenciar ]│
└──────────────────────────┘
```

## Fluxo principal

1. Relógio inicia em modo corpo.
2. IMU detecta levantar pulso.
3. HUD acende e mostra status.
4. BLE tenta conectar ao Xiaomi 12.
5. Notificações chegam pelo gateway.
6. Ações sensíveis exigem confirmação no relógio.
7. Sem conexão, eventos entram na fila offline.
8. Após timeout, o relógio volta ao modo corpo.

## Tarefas FreeRTOS

| Tarefa | Núcleo | Prioridade | Função |
|---|---:|---:|---|
| `power_task` | 0 | Alta | PMU, sleep, bateria e wake |
| `ble_task` | 0 | Média-alta | Conexão, pareamento e comandos |
| `ui_task` | 1 | Média | LVGL, HUD e interação |
| `sensor_task` | 1 | Média | IMU, RTC e gestos |
| `queue_task` | 1 | Baixa | Fila offline e sincronização |

## Critérios de aceite

- Relógio inicia sem crash.
- Display, touch, IMU, vibração, PMU e RTC são validados.
- Levantar pulso acorda a HUD.
- Vibração responde a eventos.
- BLE pareia com o Xiaomi 12.
- Notificações aparecem na HUD.
- Sem BLE, o relógio continua funcionando.
- Fila offline preserva eventos.
- Consumo por modo é medido.
- Nenhuma tarefa bloqueia o watchdog.

## Testes

1. Teste de boot e diagnóstico.
2. Teste de display e touch.
3. Teste de PMU e bateria.
4. Teste de IMU e gesto.
5. Teste de vibração.
6. Teste de RTC.
7. Teste de BLE e pareamento.
8. Teste de notificações.
9. Teste de fila offline.
10. Teste de consumo por modo.

## Entregáveis

- `yby_os` compilável para T-Watch S3 Plus.
- Componentes `yby_hal`, `yby_ui`, `yby_power`, `yby_sense` e `yby_offline`.
- HUD básica.
- Serviço BLE.
- Fila offline.
- Relatório de diagnóstico.
- Tabela de consumo por modo.
