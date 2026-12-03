# Design: risky-tool-hold

**Ideia (não cópia):** pausar ferramentas de alto risco até confirmação.

**Escopo YBY:** `write_yby_file`, `publish_mqtt`, shell, migrations, force-push.

**Onde implementar de verdade:** SEED `src/safety` + HITL core — o harness
só documenta o contrato para agentes de IDE.
