from app.policy.approval import (
    ActionRisk,
    classify_tool_risk,
    mqtt_topic_allowed,
    partition_tool_calls,
)


def test_risk_table():
    assert classify_tool_risk("read_yby_file") == ActionRisk.LOW
    assert classify_tool_risk("write_yby_file") == ActionRisk.HIGH
    assert classify_tool_risk("publish_mqtt") == ActionRisk.CRITICAL
    assert classify_tool_risk("unknown_tool") == ActionRisk.HIGH


def test_mqtt_allowlist():
    assert mqtt_topic_allowed("yby/desk/cmd", ["yby/#"])
    assert not mqtt_topic_allowed("home/desk/cmd", ["yby/#"])
    assert not mqtt_topic_allowed("yby/x", [])


def test_partition_tool_calls():
    calls = [
        {"id": "1", "name": "read_yby_file", "args": {"relative_path": "a.md"}},
        {"id": "2", "name": "write_yby_file", "args": {"relative_path": "a.md", "content": "x"}},
        {"id": "3", "name": "publish_mqtt", "args": {"topic": "yby/x", "payload": {}}},
    ]
    auto, pending = partition_tool_calls(calls)
    assert [c["id"] for c in auto] == ["1"]
    assert {p.tool_call_id for p in pending} == {"2", "3"}

    auto2, pending2 = partition_tool_calls(calls, approved_ids={"2"})
    assert {c["id"] for c in auto2} == {"1", "2"}
    assert {p.tool_call_id for p in pending2} == {"3"}
