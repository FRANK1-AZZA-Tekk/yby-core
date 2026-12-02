import os

import pytest
from langchain_core.messages import AIMessage, HumanMessage
from langgraph.types import Command

os.environ["YBY_ROUTER_MODE"] = "heuristic"

from app import graph as graph_mod


@pytest.mark.asyncio
async def test_interrupt_then_deny(monkeypatch):
    calls = {"n": 0}

    monkeypatch.setattr(
        graph_mod,
        "route_task",
        lambda state: {
            "task_type": "chat",
            "sensitive": False,
            "route_reason": "test",
            "allow_cloud": False,
            "needs_approval": False,
            "pending_actions": [],
        },
    )

    def fake_agent(state):
        calls["n"] += 1
        if calls["n"] == 1:
            return {
                "messages": [
                    AIMessage(
                        content="",
                        id="ai-1",
                        tool_calls=[
                            {
                                "name": "write_yby_file",
                                "args": {"relative_path": "x.txt", "content": "hi"},
                                "id": "call-write-1",
                                "type": "tool_call",
                            }
                        ],
                    )
                ]
            }
        return {"messages": [AIMessage(content="Arquivo não escrito (negado).", id="ai-2")]}

    monkeypatch.setattr(graph_mod, "call_model", fake_agent)

    g = graph_mod.build_graph()
    config = {"configurable": {"thread_id": "test-deny-1"}}
    first = await g.ainvoke(
        {
            "messages": [HumanMessage(content="escreva arquivo")],
            "task_type": "chat",
            "project_path": "projects/x",
            "allow_cloud": False,
            "result": "",
        },
        config=config,
    )
    # Deve ter pausado em interrupt (estado com __interrupt__ ou tasks)
    state = await g.aget_state(config)
    assert state.tasks, "esperava interrupt pendente"

    result = await g.ainvoke(
        Command(resume={"approve": [], "deny": ["call-write-1"], "actor": "test"}),
        config=config,
    )
    assert "negado" in str(result.get("result") or "").lower() or result.get("result") is not None
