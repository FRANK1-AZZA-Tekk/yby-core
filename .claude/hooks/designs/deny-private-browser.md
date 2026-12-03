# Design: deny-private-browser

**Objetivo:** se `YBY_PRIVATE_MODE=true`, negar tools de browser/computer-use.

**Gatilho:** tentativa de navegação automatizada ou computer-use.

**Ação:** deny + mensagem auditável sem PII.

**Não é:** substituto de firewall; é cinto no harness do agente.

**Desativação:** não instalar o hook; `hooksEnabled=false` no settings local.
