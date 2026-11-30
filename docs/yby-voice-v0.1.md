# YBY VOICE v0.1

## Objetivo

Entregar a primeira camada de voz do YBY.

O relógio detecta “YBY” localmente, captura áudio por janela curta e envia ao gateway no Xiaomi 12 ou PC.

O processamento pesado — ASR, LLM e TTS — fica fora do relógio.

## Escopo

### Incluído

- Wake word “YBY” local no ESP32-S3.
- Captura de áudio após ativação.
- Envio de áudio ao gateway.
- Gateway no Xiaomi 12 ou PC.
- ASR no gateway ou PC.
- LLM no PC via Ollama/OpenRouter.
- TTS no gateway ou PC.
- Resposta no fone Baseus Bowie MC2 Air.
- Fallback de resposta no alto-falante do relógio.
- Três ferramentas MCP: lembrete, calendário e vibração.
- Confirmação no relógio para ações sensíveis.

### Excluído

- ASR, LLM e TTS rodando no relógio.
- Captura contínua de áudio.
- Envio de áudio sem wake word.
- Execução autônoma de ferramentas MCP.
- Controle de mensagens, chamadas ou casa nesta versão.
- LoRa.

## Arquitetura

```text
FONE
  voz de entrada e saída
        ⇅
T-WATCH S3 PLUS
  wake word local
  captura de áudio
  HUD e vibração
        ⇅ BLE / Wi-Fi sob demanda
XIAOMI 12 OU PC
  gateway de voz
  ASR
  LLM
  TTS
        ⇅
YBY SEED
  memória
  ferramentas MCP
```

## Fluxo principal

1. Relógio em modo corpo.
2. IMU detecta levantar pulso ou usuário diz “YBY”.
3. Wake word local confirma ativação.
4. Relógio vibra e abre HUD de voz.
5. Microfone captura áudio por janela curta.
6. Áudio é enviado ao gateway.
7. Gateway faz ASR e envia texto ao YBY SEED.
8. YBY SEED interpreta intenção e escolhe ferramenta.
9. Ação sensível exige confirmação no relógio.
10. Resposta é reproduzida no fone.
11. Relógio volta ao modo corpo.

## Wake word

- Modelo: microWakeWord INT8.
- Palavra: “YBY”.
- Execução: local no ESP32-S3.
- Áudio: 16 kHz PCM.
- Janela de escuta: 3–8 segundos após gesto ou botão.
- Falso positivo: deve ser medido e reduzido antes de liberar uso contínuo.

## Áudio

| Etapa | Responsável | Formato |
|---|---|---|
| Captura | T-Watch S3 Plus | PCM 16 kHz |
| Transporte | BLE ou Wi-Fi | Opus ou PCM compactado |
| ASR | Gateway ou PC | Texto |
| LLM | PC YBY SEED | Texto e ação |
| TTS | Gateway ou PC | Áudio |
| Reprodução | Fone ou alto-falante do relógio | Áudio |

## Ferramentas MCP

| Ferramenta | Risco | Política |
|---|---|---|
| `reminder.create` | Baixo | Automática |
| `calendar.create_event` | Médio | Confirmação |
| `watch.vibrate` | Baixo | Automática |

## Exemplo

Usuário diz:

> “YBY, lembre-me de levar o carregador amanhã.”

Fluxo:

1. Wake word detecta “YBY”.
2. Relógio vibra e abre HUD.
3. Áudio vai ao gateway.
4. ASR converte em texto.
5. YBY SEED identifica `reminder.create`.
6. Relógio confirma: “Criar lembrete: levar carregador amanhã?”
7. Usuário confirma.
8. Lembrete é criado.
9. Relógio vibra e mostra “Feito”.

## Estados

```text
BODY
  wake word desligado
  microfone desligado

LISTENING
  wake word ativo
  microfone em janela curta

CAPTURING
  áudio sendo capturado

TRANSMITTING
  áudio indo ao gateway

PROCESSING
  ASR, LLM e TTS em execução

RESPONDING
  resposta no fone ou relógio

BODY
  retorno ao modo corpo
```

## Critérios de aceite

- Wake word “YBY” é detectado localmente.
- Áudio só é capturado após ativação.
- Áudio chega ao gateway.
- ASR converte fala em texto.
- YBY SEED interpreta intenção.
- Lembrete pode ser criado.
- Calendário exige confirmação.
- Vibração responde ao comando.
- Resposta é reproduzida no fone.
- Latência total é medida.
- Consumo por sessão é medido.

## Testes

1. Teste de wake word.
2. Teste de captura de áudio.
3. Teste de transporte BLE/Wi-Fi.
4. Teste de ASR.
5. Teste de LLM.
6. Teste de TTS.
7. Teste de ferramentas MCP.
8. Teste de confirmação no relógio.
9. Teste de latência ponta a ponta.
10. Teste de consumo por sessão.

## Entregáveis

- Componente `yby_voice`.
- Componente `yby_wakeword`.
- Gateway de voz no Xiaomi 12 ou PC.
- Integração com YBY SEED.
- Três ferramentas MCP.
- HUD de voz.
- Relatório de latência.
- Relatório de consumo.
