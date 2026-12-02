from pathlib import Path

from app.policy.approval import ActionRisk, classify_tool_risk
from app.policy.audit import append_audit, audit_log_path
from app.tools import TOOLS


def test_voice_tools_registered():
    names = {t.name for t in TOOLS}
    assert {"create_reminder", "create_calendar_event", "vibrate_watch"} <= names


def test_voice_tool_risks():
    assert classify_tool_risk("create_reminder") == ActionRisk.LOW
    assert classify_tool_risk("vibrate_watch") == ActionRisk.LOW
    assert classify_tool_risk("create_calendar_event") == ActionRisk.HIGH


def test_audit_append(tmp_path, monkeypatch):
    log = tmp_path / "audit.jsonl"
    monkeypatch.setenv("YBY_AUDIT_LOG_PATH", str(log))
    from app.settings import get_settings

    get_settings.cache_clear()
    append_audit("unit_test", foo=1)
    assert log.exists()
    line = log.read_text(encoding="utf-8").strip()
    assert "unit_test" in line
    assert audit_log_path() == log.resolve()
    get_settings.cache_clear()


def test_create_reminder_persists(tmp_path, monkeypatch):
    root = tmp_path / "yby"
    root.mkdir()
    monkeypatch.setattr("app.tools.voice_tools.allowed_root", lambda: root.resolve())
    monkeypatch.setattr(
        "app.tools.voice_tools.httpx.post",
        lambda *a, **k: (_ for _ in ()).throw(Exception("skip")),
    )
    # httpx.HTTPError path — use RequestError
    import httpx

    def boom(*a, **k):
        raise httpx.ConnectError("down")

    monkeypatch.setattr("app.tools.voice_tools.httpx.post", boom)
    from app.tools.voice_tools import create_reminder

    result = create_reminder.invoke({"text": "comprar café", "when": "amanhã 9h"})
    assert "Lembrete salvo" in result
    files = list((root / "voice" / "actions").glob("reminder-*.json"))
    assert len(files) == 1
