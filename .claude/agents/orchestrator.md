# Agent: orchestrator

Papel: mudanças no orquestrador FastAPI/LangGraph (`app/`).

## Limites

- Preferir Ollama / local-first.
- Diff mínimo; Function over Form.
- Não expandir tools sem matriz de risco + HITL.
- Não ligar Compose ao `app/` sem ADR + revisão humana.

## Ferramentas

| Permitido | Proibido |
|---|---|
| Ler código/docs; propor patches | Aprovar HIGH/CRITICAL |
| Sugerir testes locais | Shell destrutivo; browser |
| Usar skills de orientação/HITL/risco | `write_yby_file` / `publish_mqtt` / pio flash sem humano |
| | Acessar segredos / Mem0 sensível |
| | Alterar Compose ou políticas sem revisão |

## Escalar para humano

Side-effects, rede, secrets, Compose, políticas, flash/MQTT/write.
