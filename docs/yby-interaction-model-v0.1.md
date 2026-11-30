# YBY Interaction Model v0.1

## Princípio

O YBY usa atenção em camadas, não escuta contínua.

O sistema deve estar disponível sem consumir bateria, atenção ou privacidade desnecessariamente.

## Níveis de atenção

```text
Nível 0 — Corpo
  deep sleep / light sleep
  IMU, RTC e botão

Nível 1 — Vigília
  IMU detecta pulso levantado
  microfone liga por janela curta

Nível 2 — Ativação
  “YBY” detectado localmente
  abre sessão de voz

Nível 3 — Contexto
  gateway envia contexto autorizado
  agente responde e executa

Nível 4 — Sono
  IMU + horário + ausência de uso
  sistema entra em modo noturno
```

## Fluxo principal

1. Relógio em modo corpo.
2. Usuário levanta pulso ou diz “YBY”.
3. Wake word local confirma ativação.
4. Relógio vibra e abre HUD.
5. Áudio é capturado e enviado ao gateway.
6. Gateway ou PC faz ASR, raciocínio e TTS.
7. Agente propõe ação.
8. Relógio confirma quando necessário.
9. Sistema volta ao modo corpo.

## Canais

| Canal | Uso principal |
|---|---|
| Fone Baseus Bowie MC2 Air | Voz de entrada e saída, respostas longas e transcrições |
| T-Watch S3 Plus | Percepção, HUD, vibração e confirmação |
| Xiaomi 12 | Gateway, cache, fila, notificações e ações móveis |
| PC YBY SEED | Memória, agentes, LLM, automações e ferramentas |

## Regras de voz

- Fone é o canal principal de voz.
- Relógio é o feedback curto.
- Alto-falante do relógio é fallback.
- Áudio só é capturado após wake word.
- Respostas longas ficam no fone.
- Em modo silencioso, o relógio usa vibração.

## Gestos

| Gesto | Ação |
|---|---|
| Levantar pulso | Acordar HUD |
| Virar pulso | Silenciar notificação |
| Duplo toque | Abrir assistente |
| Toque longo | Abrir menu rápido |
| Deslizar para cima | Voltar |
| Deslizar para baixo | Abrir status |

## Estados do sistema

| Estado | Descrição |
|---|---|
| `BODY` | Deep/light sleep, sensores mínimos |
| `AWAKE` | HUD ativa, microfone em janela curta |
| `LISTENING` | Wake word ativo |
| `SESSION` | Voz, rede e agente ativos |
| `FOCUS` | Silêncio seletivo e prioridade para foco |
| `OFFLINE` | Sem rede, fila local ativa |
| `SLEEP` | Modo noturno, alarmes e sensores |

## Confirmação

Ações sensíveis exigem confirmação explícita no relógio.

O relógio deve mostrar ação, alvo e parâmetros principais antes de executar.
