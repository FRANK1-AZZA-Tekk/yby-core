# YBY Engineering Standards v0.1

## Princípio

O YBY OS deve ser modular, seguro, eficiente e observável.

Cada componente deve poder ser testado, substituído e evoluído isoladamente.

## Stack

- ESP-IDF + FreeRTOS.
- LVGL 9.
- ESP-Brookesia como shell e framework de apps.
- microWakeWord para wake word local.
- XiaoZhi como referência de voz e MCP.
- MCP como protocolo de ferramentas.
- Ollama, LiteLLM e OpenRouter no PC.

## Estrutura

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

## Tarefas FreeRTOS

| Tarefa | Núcleo | Prioridade | Função |
|---|---:|---:|---|
| `power_task` | 0 | Alta | PMU, sleep, bateria e wake |
| `ble_task` | 0 | Média-alta | Conexão, pareamento e comandos |
| `audio_task` | 1 | Alta | Microfone, I2S e streaming |
| `ui_task` | 1 | Média | LVGL, HUD e apps |
| `sensor_task` | 1 | Média | IMU, RTC e gestos |
| `agent_task` | 1 | Baixa | Fila, sincronização e telemetria |

## Regras FreeRTOS

- Use filas para comunicação entre tarefas.
- Use mutex apenas para recursos compartilhados.
- Não use `while(true)` sem bloqueio.
- Fixe tarefas de mesma prioridade no mesmo núcleo.
- Alimente o watchdog em loops longos.
- Meça stack e heap antes de definir tamanho final.

## Energia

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

## BLE

- Use LE Secure Connections.
- Prefira pareamento com confirmação visual ou numérica.
- Use bonding para persistir a relação com o Xiaomi 12.
- Ative privacy/RPA.
- Abra modo de pareamento apenas por ação física e tempo limitado.
- Separe características públicas, protegidas e críticas no GATT.

## MCP

- Cada ferramenta deve ter escopo mínimo.
- Ações sensíveis exigem confirmação explícita.
- Valide chamadas em código confiável, não na interpretação do modelo.
- Separe servidores MCP por domínio.
- Registre auditoria de chamadas.
- `system.execute` é proibido por padrão.

## IA híbrida

```text
1. Regra local no relógio
2. Modelo pequeno local no PC
3. Modelo local maior no PC
4. Modelo gratuito/low-cost na nuvem
5. Modelo premium na nuvem
```

- Dados sensíveis: apenas local.
- Comandos simples: regra local ou modelo pequeno.
- Raciocínio complexo: PC local ou nuvem.
- Resposta urgente: cache no Xiaomi 12 e modelo rápido.
- Fora do orçamento: fallback local.

## Testes

- Teste de diagnóstico de hardware.
- Teste de consumo por modo.
- Teste de wake word.
- Teste de latência de voz.
- Teste de reconexão BLE.
- Teste de fila offline.
- Teste de permissões MCP.
- Teste de UI em brilho baixo e alto.

## Critérios de aceite

- Nenhum periférico crítico pode falhar silenciosamente.
- Nenhuma ação sensível pode ser executada sem confirmação.
- Nenhum dado sensível pode sair do PC sem autorização.
- Nenhum app pode impedir o relógio de voltar ao modo corpo.
- Nenhuma tarefa pode bloquear o watchdog.
