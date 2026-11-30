# YBY Design System v0.1

## Princípio

O YBY Watch é uma interface de pulso, não um celular reduzido.

A UI deve ser silenciosa, previsível, acessível e útil em segundos.

## Fundamentos

- **Glanceable:** uma pergunta por tela.
- **Uma ação por tela:** evite menus profundos.
- **Feedback imediato:** resposta visual e háptica rápida.
- **Contextual:** hora, bateria, conexão e atividade antes de conteúdo genérico.
- **Offline-first:** funções essenciais funcionam sem rede.
- **Acessível:** contraste, texto grande, alvos amplos e alternativas a gestos.

## Grid e tela

- Display: 240 x 240 px.
- Margem segura: 12 px.
- Raio de cartão: 16 px.
- Espaçamento base: 8 px.
- Altura mínima de alvo: 44 px.

## Tipografia

| Uso | Fonte | Tamanho |
|---|---|---|
| Hora | Inter / Roboto Condensed | 40–56 px |
| Título | Inter | 20–24 px |
| Corpo | Inter | 14–16 px |
| Label | Inter | 10–12 px |
| Status | Inter | 10–12 px |

## Cores

| Token | Valor | Uso |
|---|---|---|
| `yby-bg` | `#05070A` | Fundo escuro |
| `yby-surface` | `#101418` | Cartões |
| `yby-primary` | `#00E5FF` | Ação principal e status ativo |
| `yby-accent` | `#B14BFF` | IA e agente |
| `yby-success` | `#38E07B` | Sucesso |
| `yby-warning` | `#FFB020` | Atenção |
| `yby-danger` | `#FF4D5E` | Erro ou alerta crítico |
| `yby-text` | `#EAF2FF` | Texto principal |
| `yby-muted` | `#8A97A8` | Texto secundário |

## Haptics

| Evento | Padrão | Duração |
|---|---|---|
| Toque confirmado | Click curto | 10 ms |
| Notificação importante | Duplo pulso | 20 + 20 ms |
| Alerta crítico | Triplo pulso | 30 + 30 + 30 ms |
| Ação concluída | Pulso longo suave | 60 ms |
| Erro | Pulso longo forte | 120 ms |
| Modo foco ativado | Pulso descendente | 40 + 20 ms |

## Componentes

### Status Bar

Mostra hora, conexão, bateria e estado do agente.

### Card

Cartão de informação com título, valor principal e no máximo duas ações.

### Action Row

Linha de ações com alvos amplos e feedback háptico.

### Confirmation Sheet

Confirmação para ações sensíveis, exibindo ação, alvo e parâmetros principais.

### Voice Overlay

Indicador de escuta, transcrição parcial e estado do agente.

### Offline Banner

Aviso de modo offline e fila pendente.

## Regras de voz

- O fone é o canal principal de voz.
- O relógio mostra apenas feedback curto.
- O alto-falante do relógio é fallback.
- Áudio só é capturado após wake word.
- Respostas longas ficam no fone.

## Regras de acessibilidade

- Contraste mínimo AA.
- Texto mínimo de 14 px para conteúdo.
- Alvos mínimos de 44 px.
- Vibração como alternativa a feedback visual.
- Modo silencioso disponível sempre.
- Sem dependência exclusiva de cor para status.
