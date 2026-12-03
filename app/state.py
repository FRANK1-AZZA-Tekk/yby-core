from __future__ import annotations

from typing import Annotated, Any, Literal

from langgraph.graph.message import add_messages
from typing_extensions import TypedDict


RouteName = Literal[
    "chat",
    "memory",
    "research",
    "knowledge",
    "firmware",
    "automation",
]


class YBYState(TypedDict, total=False):
    messages: Annotated[list, add_messages]
    task_type: RouteName
    project_path: str
    project_root: str
    needs_approval: bool
    pending_actions: list[dict[str, Any]]
    approved_action_ids: list[str]
    approval_decisions: list[dict[str, Any]]
    route_reason: str
    sensitive: bool
    allow_cloud: bool
    result: str
    thread_id: str
