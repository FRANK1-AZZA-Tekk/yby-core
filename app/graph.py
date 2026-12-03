from __future__ import annotations

from typing import Any, Literal

from langchain_core.messages import AIMessage, SystemMessage, ToolMessage
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.prebuilt import ToolNode
from langgraph.types import interrupt

from app.policy.approval import partition_tool_calls
from app.policy.audit import append_audit
from app.router import get_model, llm_route
from app.state import YBYState
from app.tools import TOOLS


tool_node = ToolNode(TOOLS)

SYSTEM_PROMPT = """
Você é o YBY Core, orquestrador técnico do ecossistema YBY.

Regras:
1. Responda sempre em português do Brasil.
2. Use ferramentas apenas quando necessário.
3. Ações de escrita, calendário, build PlatformIO, MQTT e n8n passam por aprovação humana no código.
4. Memória pessoal = search_yby_memory (Mem0). Conhecimento/docs = search_yby_knowledge.
5. Busca web = web_search (SearXNG). Em modo privado ela pode estar vazia.
6. Voz: create_reminder, create_calendar_event (HITL), vibrate_watch.
7. Para dados sensíveis, o roteador força modelo local.
8. Se faltar informação essencial, pergunte ao usuário.
9. Nunca invente pinos, bibliotecas, comandos ou caminhos.
"""


def route_task(state: YBYState) -> dict[str, Any]:
    last = state["messages"][-1]
    content = getattr(last, "content", "")
    if isinstance(content, list):
        content = "".join(
            part.get("text", "") for part in content if isinstance(part, dict)
        )
    decision = llm_route(str(content))
    allow_cloud = bool(decision.allow_cloud and state.get("allow_cloud", False))
    return {
        "task_type": decision.route,
        "sensitive": decision.sensitive,
        "route_reason": decision.reason,
        "allow_cloud": allow_cloud,
        "needs_approval": False,
        "pending_actions": [],
    }


def call_model(state: YBYState) -> dict[str, Any]:
    model = get_model(
        state.get("task_type", "chat"),
        sensitive=bool(state.get("sensitive", False)),
        allow_cloud=bool(state.get("allow_cloud", False)),
    )
    messages = [SystemMessage(content=SYSTEM_PROMPT)] + list(state["messages"])
    response = model.bind_tools(TOOLS).invoke(messages)
    return {"messages": [response]}


def _last_tool_calls(state: YBYState) -> list[dict[str, Any]]:
    last = state["messages"][-1]
    raw = getattr(last, "tool_calls", None) or []
    calls: list[dict[str, Any]] = []
    for item in raw:
        if isinstance(item, dict):
            calls.append(item)
        else:
            calls.append(
                {
                    "name": getattr(item, "name", ""),
                    "args": getattr(item, "args", {}) or {},
                    "id": getattr(item, "id", None),
                }
            )
    return calls


def should_continue(state: YBYState) -> Literal["gate_tools", "finalize"]:
    if _last_tool_calls(state):
        return "gate_tools"
    return "finalize"


def gate_tools(state: YBYState) -> dict[str, Any]:
    """Separa tools seguros de ações que exigem HITL."""
    calls = _last_tool_calls(state)
    approved = set(state.get("approved_action_ids") or [])
    _auto, pending = partition_tool_calls(calls, approved_ids=approved)

    if not pending:
        return {
            "needs_approval": False,
            "pending_actions": [],
        }

    payload = {
        "pending_actions": [p.to_dict() for p in pending],
        "message": "Ações sensíveis aguardam aprovação humana.",
    }
    append_audit(
        "approval_required",
        thread_id=state.get("thread_id"),
        pending_actions=[p.to_dict() for p in pending],
    )
    decision = interrupt(payload)
    approved_ids = list(state.get("approved_action_ids") or [])
    decisions = list(state.get("approval_decisions") or [])
    denied: set[str] = set()
    if isinstance(decision, dict):
        decisions.append(decision)
        append_audit(
            "approval_decision",
            thread_id=state.get("thread_id"),
            decision=decision,
        )
        for call_id in decision.get("approve") or []:
            if call_id not in approved_ids:
                approved_ids.append(str(call_id))
        denied = {str(x) for x in (decision.get("deny") or [])}

    last = state["messages"][-1]
    kept: list[dict[str, Any]] = []
    deny_messages: list[ToolMessage] = []
    pending_ids = {p.tool_call_id for p in pending}
    for call in calls:
        cid = call.get("id")
        cid_s = str(cid) if cid is not None else ""
        if cid in pending_ids or cid_s in pending_ids:
            if cid_s in denied or cid_s not in set(map(str, approved_ids)):
                deny_messages.append(
                    ToolMessage(
                        content="Ação negada ou não aprovada pelo usuário.",
                        tool_call_id=cid_s,
                    )
                )
                continue
        kept.append(call)

    new_ai = AIMessage(
        content=getattr(last, "content", "") or "",
        tool_calls=kept,
        id=getattr(last, "id", None),
    )
    return {
        "messages": [new_ai, *deny_messages],
        "needs_approval": False,
        "pending_actions": [],
        "approved_action_ids": approved_ids,
        "approval_decisions": decisions,
    }


def after_gate(state: YBYState) -> Literal["tools", "agent"]:
    if _last_tool_calls(state):
        return "tools"
    return "agent"


def finalize(state: YBYState) -> dict[str, Any]:
    last = state["messages"][-1]
    content = getattr(last, "content", "")
    if isinstance(content, list):
        content = "".join(
            part.get("text", "") for part in content if isinstance(part, dict)
        )
    return {"result": str(content or ""), "needs_approval": bool(state.get("needs_approval", False))}


def build_graph(*, checkpointer: MemorySaver | None = None):
    builder = StateGraph(YBYState)

    builder.add_node("route", route_task)
    builder.add_node("agent", call_model)
    builder.add_node("gate_tools", gate_tools)
    builder.add_node("tools", tool_node)
    builder.add_node("finalize", finalize)

    builder.add_edge(START, "route")
    builder.add_edge("route", "agent")
    builder.add_conditional_edges(
        "agent",
        should_continue,
        {"gate_tools": "gate_tools", "finalize": "finalize"},
    )
    builder.add_conditional_edges(
        "gate_tools",
        after_gate,
        {"tools": "tools", "agent": "agent"},
    )
    builder.add_edge("tools", "agent")
    builder.add_edge("finalize", END)

    return builder.compile(checkpointer=checkpointer or MemorySaver())


yby_graph = build_graph()
