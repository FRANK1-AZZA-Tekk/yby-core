# YBY Design System v0.1

> **SoT visual (decisão 1A + 2):** monócromo U0 — mesma paleta que
> [yby-seed `docs/ui/DESIGN.md`](https://github.com/FRANK1-AZZA-Tekk/yby-seed/blob/main/docs/ui/DESIGN.md)
> e `YBY_HEX_*` em yby-watch.  
> **Contratos MQTT Watch:** [yby-seed WATCH_CONTRACTS](https://github.com/FRANK1-AZZA-Tekk/yby-seed/blob/main/docs/WATCH_CONTRACTS.md) (este doc não é SoT de tópicos).  
> **Rejeitado:** Atmospheric Glass / glassmorphism, roxo, glow, Zero green `#00FF66`,
> ciano/magenta de rascunhos anteriores.  
> Este documento cobre glanceability do wearable e superfícies hub; não autoriza
> tokens de produto fora da tabela abaixo.

## Princípio

**Function over Form.** O YBY Watch é uma interface de pulso, não um celular
reduzido. A UI deve ser silenciosa, previsível, acessível e útil em segundos.

## Fundamentos

- **Glanceable:** uma pergunta por tela.
- **Uma ação por tela:** evite menus profundos.
- **Feedback imediato:** resposta visual e háptica rápida.
- **Contextual:** hora, bateria, conexão e atividade antes de conteúdo genérico.
- **Offline-first:** funções essenciais funcionam sem rede (D12).
- **Acessível:** contraste AA, tipografia legível, alvos amplos, alternativas a gestos.

## Grid e tela (watch)

- Display: 240 × 240 px.
- Margem segura: 8–12 px.
- Raio máximo: 2 px (flat industrial).
- Espaçamento base: 8 px.
- Altura mínima de alvo: **44 px** no device; Action Row tipicamente 48–52 px.
- Cockpit web: `--yby-touch-min: 48px` (DPI diferente).

## Tipografia

| Uso | Família (orientação) | Tamanho |
|---|---|---|
| Hora / display | Dot-matrix / mono técnico | grande, glanceable |
| Título | Sans geométrica (ex. Montserrat LVGL) | 16–20 px |
| Corpo | Sans geométrica | 14–16 px |
| Label / status | Mono técnico (UNSCII / ui-monospace) | 8–12 px |

Sem Inter/Roboto obrigatórios como identidade de marca. Sem tipografia “glass demo”.

## Cores (U0 — 6 tokens + crítico)

| Token | Hex | Uso |
|---|---|---|
| `YBY_HEX_BG` / `--yby-color-bg` | `#000000` | Fundo |
| `YBY_HEX_FG` / `--yby-color-fg` | `#FFFFFF` | Texto e ação primária |
| `YBY_HEX_MUTED` / `--yby-color-muted` | `#8A8F98` | Texto secundário |
| `YBY_HEX_DIM` / `--yby-color-dim` | `#3A3F46` | Inativo / borda secundária |
| `YBY_HEX_LINE` / `--yby-color-line` | `#1A1D21` | Divisores / superfícies flat |
| `YBY_HEX_CRITICAL` / `--yby-color-critical` | `#FF3B30` | Erro, SOS, bateria crítica |

Estados de IA (`LISTENING` / `PROCESSING` / `RESPONDING`): tipografia + háptica —
sem gradiente de “energia” de marca.

## Haptics

| Evento | Padrão | Duração (orientação) |
|---|---|---|
| Toque confirmado | Click curto | ~10 ms |
| Notificação importante | Duplo pulso | 20 + 20 ms |
| Alerta crítico | Triplo pulso | 30 + 30 + 30 ms |
| Ação concluída | Pulso longo suave | ~60 ms |
| Erro | Pulso longo forte | ~120 ms |

## Componentes

### Status Bar

Hora, conexão, bateria e estado do agente.

### Card / Notification

Informação com título, valor principal e no máximo duas ações. Sem sombra.

### Action Row

Alvos amplos (≥ 44 px device) e feedback háptico.

### Confirmation Sheet

HITL: ação, alvo e parâmetros principais antes de confirmar.

### Voice Overlay

Indicador de escuta / processamento / resposta — canal de voz no hub/fone;
watch só feedback curto.

### Offline Banner

Modo offline e fila pendente.

## Regras de voz

- O fone / hub é o canal principal de voz.
- O relógio mostra apenas feedback curto.
- Áudio sensível: privacy gate / OFFGRID conforme política do hub.
- Respostas longas ficam no fone ou cockpit.

## Regras de acessibilidade

- Contraste mínimo AA (fg/bg ≈ 21:1; muted ≥ 4.5:1 em bg).
- Texto mínimo de 14 px para conteúdo no watch quando possível.
- Alvos mínimos de 44 px (watch) / 48 px (web).
- Vibração como alternativa a feedback visual.
- Modo silencioso disponível.
- Sem dependência exclusiva de cor para status.
- Honrar `prefers-reduced-motion` no web; sem `transition: all`.

## Fora de escopo deste DS

- Glassmorphism, blur, glow, neon Zero `#00FF66`.
- Paletas cyan/roxo de rascunhos pré-1A.
- React / A2UI no device (watch permanece LVGL cliente fino).
